"""M10's driver (14 specification, sections 2, 12 and 13).

    m10_driver.py inputs                 write inputs_m10.json: every value of section 13 with its role and writer
    m10_driver.py digests                print the sha256 of every file of the `code` row (section 13)
    m10_driver.py round2 <arm><n>        write messages/round2_p<arm><n>.txt (5.4) from requests/p<arm><n>.json and
                                         the drawn R2 sets
    m10_driver.py sheets                 write readers/sheets/ and readers/units/ for every reply on file (6.1, 6.3)
    m10_driver.py phase-a-statements     step 11a: the phase-A record through every account, fill output, operator
                                         output, the subsets and the code digests (12.1 items 1 to 8);
                                         record/phase_a.log, report/phase_a_statements.json and .txt
    m10_driver.py phase-a-cells          step 11c: the whole phase-A record (items 1 to 13): the held-out draws, the
                                         K3 refits, the cells, M5's relation, the replay, the survivors, and the
                                         second agent's re-run where rerun/report.json is on file; report/phase_a.*
    m10_driver.py phase-c                step 14: the phase-C record (12.2) from opened/try<k>/; report/phase_c.*
                                         (`--runs N`, `--rate-sets N`: smaller controls, for the test only)
    m10_driver.py digests-before-replies write code_digests_before_replies.json (parts_m10.py, this file; 22.3)

Every command takes `--files <dir>` (default: this folder) for the run's files (replies, readers, requests, draws,
records, messages, seal, opened, rerun, and the record and report written); a test hands a scratch folder.

The phase commands were written before any reply was read, and this file's digest filed then (section 22).

It never reads the sealed folder: it takes no path to one, names no environment variable for one, and reads no file
outside this repository and the test's scratch directory.

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
for _p in (HERE, os.path.join(HERE, "..", "m9"), os.path.join(HERE, "..", "m8"), os.path.join(REPO, "src")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import draws_m10 as D  # noqa: E402
import requests_m10 as RQ  # noqa: E402

DRIVER_VERSION = "m10_driver 1"
BUILD_AGENT = {"name": "the M10 build agent (LLM-assisted)", "as": "model"}

CODE_FILES_STEP0 = [
    "tests/fable_constructor/fixtures/m10/draws_m10.py",
    "tests/fable_constructor/fixtures/m10/claim_m10.py",
    "tests/fable_constructor/fixtures/m10/fill_m10.py",
    "tests/fable_constructor/fixtures/m10/operators_m10.py",
    "tests/fable_constructor/fixtures/m10/units_m10.py",
    "tests/fable_constructor/fixtures/m10/requests_m10.py",
    "tests/fable_constructor/fixtures/m10/lang_m10.py",
    "tests/fable_constructor/fixtures/m10/seal_m10.py",
    "tests/fable_constructor/fixtures/m10/calibrate_m10.py",
    "src/fable_constructor/fit.py",
    "src/fable_constructor/seal.py",
    "tests/fable_constructor/fixtures/m9/runner_m9.py",
    "tests/fable_constructor/fixtures/m9/lang_m9.py",
    "tests/fable_constructor/fixtures/m8/quotes_m8.py",
]
CODE_FILES_BEFORE_REPLIES = [
    "tests/fable_constructor/fixtures/m10/parts_m10.py",
    "tests/fable_constructor/fixtures/m10/m10_driver.py",
]
SHEETS = ["sealing.txt", "round1.txt", "round2.txt", "reader_r1.txt", "reader_r2.txt"]
SHEET_WORDS = ["test", "grade", "score", "correct", "expected", "answer", "verdict", "check", "checker", "parser",
               "script", "hidden", "puzzle", "solve", "true", "truth", "model", "generator", "milestone", "M10",
               "fixtures", ".py", ".md", ".json"]


def sha(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def rel(path: str) -> str:
    return os.path.relpath(path, REPO)


def code_digests(files: list[str]) -> dict:
    return {f: sha(os.path.join(REPO, f)) for f in files}


def calibration_value() -> dict:
    out = {}
    for name in ("rates.json", "table.json", "named.json"):
        p = os.path.join(HERE, "calibration", name)
        if os.path.exists(p):
            out[name] = {"file": rel(p), "sha256": sha(p)}
    named = os.path.join(HERE, "calibration", "named.json")
    if os.path.exists(named):
        out["named"] = json.load(open(named))
    return out


def inputs() -> dict:
    """Section 13, every value with its role (12.1 item 2) and writer."""
    base = D.BASE_DESIGN
    seeds = {"world": [1001] + [3001, 3002, 3003] + [0]
             + [2000 + 10 * n + i for n in range(1, 5) for i in range(1, 10)]
             + [2500 + 10 * n + i for n in range(1, 5) for i in range(1, 10)]}
    vals = [
        ("draw_design", {"name": "base", "design": base}),
        ("seeds", {**seeds, "rule": {"R1": 1001, "T": [3001, 3002, 3003], "check": 0,
                                     "R2": "2000 + 10n + i (main arm), 2500 + 10n + i (outside arm)",
                                     "refits": "500001 to 500020", "calibration_rates": "100001 to 102000",
                                     "criterion_table": "600000 + 4j + 0..3, j = 0..199"}}),
        ("kind_names", {"names": D.KIND_NAMES, "order": "by share of the young hatched in year 1, largest first; "
                        "ties by the order of the shows lines", "creature": list(D.CREATURE)}),
        ("seal_conditions", {"codes_first_four": ["no_reply", "not_one_world", "not_sexed", "not_parsed"],
                             "codes_other_six": ["years_not_17", "kinds_out_of_range", "kind_too_rare", "cannot_draw",
                                                 "no_change", "same_as_on_file"],
                             "worlds_on_file": ["G1", "G2", "N1", "N2", "H1", "C1", "C2", "C3", "C4", "Z"],
                             "same_as_on_file_eps": "1e-12", "check_seed": 0, "tries": 3}),
        ("participants", {"main_arm": {"proposers": 4, "readers_per_reply": 2, "started": "no tools, empty system "
                                       "prompt, one message, one turn (M8 ruling 1)"},
                          "outside_arm": {"proposers": 4, "readers_per_reply": 2, "started": "the orchestrating "
                                          "session's script on an outside model service; the readers of its replies "
                                          "as the main arm's"}}),
        ("units_rule", {"module": "units_m10.py", "markdown_layer": "**, __ and backticks removed; a single * or _ "
                        "removed where a letter or digit is on one side and not the other; # and the next space at the "
                        "start of a line removed", "readings": ["any", "single"]}),
        ("sheet_words", {"words": SHEET_WORDS, "sheets": {s: sha(os.path.join(HERE, "sheets", s)) for s in SHEETS}}),
        ("request_rule", {"module": "requests_m10.py", "summary": RQ.__doc__.split("The rule, in its order:")[1].strip()}),
        ("summaries", {"B": "per cross and kind, the count of that kind over the cross's broods",
                       "S": "per kind, the marked young that lived to breed", "Y": "per counted year and kind",
                       "V": "per cross and kind, the sample variance of per-brood counts; reported, not tested"}),
        ("tolerance", {"alpha": "1/10000", "rule": "exact two-sided tails: holds when P(X<=o) > alpha/2 and "
                       "P(X>=o) > alpha/2; a count of probability 0 fails, decisive", "normal_under_K3":
                       {"z": 4, "variance_floor": 1}}),
        ("fill_rule", {"module": "fill_m10.py", "from": "R1"}),
        ("retention_criterion", {"criteria": {"K1": "as written; B, S, Y; exact laws",
                                              "K2": "filled; B and S; exact laws",
                                              "K3": "filled; B, S, Y; normal rule on refits (20) of the fill"},
                                 "kept": "holds on each of T1, T2, T3 (M5's runner relation, both readings, both orders)",
                                 "readings_of_found": ["any", "single"],
                                 "rule": "the largest s(c) = min over right mechanisms of (r - f) above 0.2; ties K2, "
                                         "K3, K1; none: no criterion names survivors"}),
        ("criterion_table", calibration_value()),
        ("series_treatment", {"form": "census", "counted": 1000, "each_year_and_kind_a_statistic": True,
                              "summed": False, "left_out_under": "K2"}),
        ("rounds", {"rounds": 2, "round2": "the second message of the proposer's conversation (5.4)"}),
        ("operator_family", {"name": "M10-ops", "steps": [
            {"step": 0, "kind": "blind", "operator": "mirror_sex", "sources": "S", "args": []},
            {"step": 1, "kind": "blind", "operator": "drop", "sources": "S", "args": []},
            {"step": 2, "kind": "blind", "operator": "shift", "sources": "S", "args": []}],
            "sources_rule": {"S": "every prefixed reader world that parses as a sexed world, and every fill output, in "
                                  "filing order"}, "small_edits": ["mirror_sex", "drop", "shift"],
            "module": "operators_m10.py"}),
        ("subsets", {"rule": ["each record set alone", ["T1", "T2", "T3"], ["R1", "T1", "T2", "T3"], "all"]}),
    ]
    return {"what": "M10's inputs (14 specification, section 13), each filed under its role by the M10 build agent",
            "writer": BUILD_AGENT,
            "sets": {"R1": {"design": base, "seed": 1001}, "T1": {"design": base, "seed": 3001},
                     "T2": {"design": base, "seed": 3002}, "T3": {"design": base, "seed": 3003}},
            "inputs": [{"role": r, "value": v} for r, v in vals],
            "code_digests": {"step_0": code_digests(CODE_FILES_STEP0),
                             "before_replies": "filed before the first reply is read (section 22)"}}


def cmd_inputs() -> int:
    with open(os.path.join(HERE, "inputs_m10.json"), "w", encoding="utf-8") as f:
        json.dump(inputs(), f, indent=1, ensure_ascii=False)
    print("wrote", rel(os.path.join(HERE, "inputs_m10.json")))
    return 0


def round2_text(req: dict, drawn: dict[str, bool], records: str) -> str:
    """5.4: {met}{not_met}, the records, the question."""
    t = open(os.path.join(HERE, "sheets", "round2.txt"), encoding="utf-8").read()
    met_sets = [s for s in req["sets"] if s["passage"] is not None and drawn.get(s["set"])]
    if met_sets:
        met = "Of the records you asked for, these were kept: " + "; ".join(RQ.describe(s["design"]) for s in met_sets) + "."
    else:
        met = ("More records of the same sorts as before were kept, on other broods, other marked young, and other "
               "young counted in the same years.")
    unmet = [r["passage"] for r in req["passages"] if not r["drawn"]]
    unmet += [s["passage"] for s in req["sets"] if s["passage"] is not None and not drawn.get(s["set"])]
    not_met = ("\nThese could not be kept: " + "; ".join(f"\"{q.strip()}\"" for q in unmet) + ".") if unmet else ""
    r = records[:-1] if records.endswith("\n") else records
    return t.replace("{met}", met).replace("{not_met}", not_met).replace("{records}", r)


def cmd_round2(tag: str) -> int:
    req = json.load(open(fpath("requests", f"p{tag}.json"), encoding="utf-8"))
    drawn = {}
    for s in req["sets"]:
        p = fpath("draws", f"{s['set']}.json")
        drawn[s["set"]] = os.path.exists(p) and "record" in json.load(open(p))
    arm, n = ("o", tag[1:]) if tag.startswith("o") else ("", tag)
    records = open(fpath("records", f"R2_{arm}{n}.txt"), encoding="utf-8").read()
    os.makedirs(fpath("messages"), exist_ok=True)
    with open(fpath("messages", f"round2_p{tag}.txt"), "w", encoding="utf-8") as f:
        f.write(round2_text(req, drawn, records))
    print("wrote", f"messages/round2_p{tag}.txt")
    return 0


def reader_sheet(tag: str, r: int) -> str:
    """6.1: the reader sheet of proposer <tag>'s round-r reply; for round 2 the round-1 reply is the earlier message."""
    kinds = json.load(open(fpath("records", "kinds.json")))["kinds"]
    reply = open(fpath("replies", f"p{tag}_r{r}.txt"), encoding="utf-8").read()
    name = "reader_r1.txt" if r == 1 else "reader_r2.txt"
    t = open(os.path.join(HERE, "sheets", name), encoding="utf-8").read()
    t = t.replace("{kinds}", ", ".join(kinds))
    if r == 2:
        earlier = open(fpath("replies", f"p{tag}_r1.txt"), encoding="utf-8").read()
        t = t.replace("{earlier}", earlier)
    return t.replace("{text}", reply)


def replies_on_file() -> list[tuple[str, int]]:
    out = []
    d = fpath("replies")
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.startswith("p") and f.endswith(".txt") and "_r" in f:
            tag, r = f[1:-4].split("_r")
            out.append((tag, int(r)))
    return out


def cmd_sheets() -> int:
    import units_m10 as U
    os.makedirs(fpath("readers", "sheets"), exist_ok=True)
    os.makedirs(fpath("readers", "units"), exist_ok=True)
    for tag, r in replies_on_file():
        with open(fpath("readers", "sheets", f"p{tag}_r{r}.txt"), "w", encoding="utf-8") as f:
            f.write(reader_sheet(tag, r))
        reply = open(fpath("replies", f"p{tag}_r{r}.txt"), encoding="utf-8").read()
        us = {"reply": U.units(reply, "U")}
        if r == 2:
            us["earlier"] = U.units(open(fpath("replies", f"p{tag}_r1.txt"), encoding="utf-8").read(), "E")
        with open(fpath("readers", "units", f"p{tag}_r{r}.json"), "w", encoding="utf-8") as f:
            json.dump(us, f, indent=1, ensure_ascii=False)
        print("wrote", f"readers/sheets/p{tag}_r{r}.txt")
    return 0


# ================================================================================================ phase A (12.1)
#
# Everything below reads only files under FILES (by default this folder; a test hands a scratch copy with
# `--files <dir>`) and the code of this repository. No function takes a path to the sealed folder.

import subprocess  # noqa: E402
from fractions import Fraction  # noqa: E402

from fable_constructor import retention as RET  # noqa: E402
from fable_constructor import variation as VAR  # noqa: E402
from fable_constructor.record import Record, content_digest, file_sha256, input_payload, sha256  # noqa: E402
from fable_constructor.replay import replay as REPLAY  # noqa: E402

FILES = HERE
FIXDIR = os.path.dirname(HERE)
LANG_FILES = [os.path.join(FIXDIR, "m9", "lang_m9.py"), os.path.join(FIXDIR, "m6", "lang_m6.py"),
              os.path.join(FIXDIR, "m4", "lang_m4.py"), os.path.join(FIXDIR, "m2", "lang_m2.py")]
TAG = "inside_beta"
W_SCRIPT = {"name": "m10_driver", "as": "script"}
W_ACCOUNTS = {"name": "m10 accounts by rule", "as": "script"}
W_FILL = {"name": "fill_m10", "as": "script"}
W_REQ = {"name": "requests_m10", "as": "script"}
W_SEAL = {"name": "seal_m10 check", "as": "script"}
W_DRAW = {"name": "seal_m10 draw", "as": "runner"}
W_REFIT = {"name": "draws_m10 (K3 refits)", "as": "runner"}
W_CLAIM = {"name": "claim_m10", "as": "runner"}
W_RET = {"name": "m10 retention", "as": "script"}
W_OPEN = {"name": "seal_m10 open", "as": "script"}
READINGS_FOUND = ("any", "single")
CRITERIA = ("K1", "K2", "K3")
FAMILIES = {"K1": ("B", "S", "Y"), "K2": ("B", "S"), "K3": ("B", "S", "Y")}
ARMS = ("main", "outside")
STOPPED_EXIT = 97


def ref(name: str, path: str, data=(), **extra) -> dict:
    out = {"name": name, "file": rel(path), "sha256": file_sha256(path), **extra}
    if data:
        out["data_files"] = [{"file": rel(q), "sha256": file_sha256(q)} for q in data]
    return out


def refs() -> dict:
    m9r = os.path.join(FIXDIR, "m9", "runner_m9.py")
    return {
        "parser": ref("lang_m10", os.path.join(HERE, "lang_m10.py"), LANG_FILES),
        "draws": ref("draws_m10", os.path.join(HERE, "draws_m10.py"), [m9r] + LANG_FILES),
        "claim": ref("claim_m10", os.path.join(HERE, "claim_m10.py"),
                     [os.path.join(REPO, "src", "fable_constructor", "fit.py"), m9r, os.path.join(HERE, "fill_m10.py"),
                      os.path.join(HERE, "operators_m10.py"), os.path.join(HERE, "m10_driver.py")] + LANG_FILES),
        "fill": ref("fill_m10", os.path.join(HERE, "fill_m10.py")),
        "operators": ref("operators_m10", os.path.join(HERE, "operators_m10.py")),
    }


def fpath(*parts: str) -> str:
    return os.path.join(FILES, *parts)


def _load(path: str):
    return json.load(open(path, encoding="utf-8"))


def _text(path: str) -> str:
    return open(path, encoding="utf-8").read()


def plain(x):
    """JSON-ready: fractions and decimals as strings, tuples as lists."""
    if isinstance(x, dict):
        return {str(k): plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [plain(v) for v in x]
    if isinstance(x, (set, frozenset)):
        return sorted((plain(v) for v in x), key=lambda v: json.dumps(v, sort_keys=True))
    if isinstance(x, (Fraction,)) or type(x).__name__ == "Decimal":
        return str(x)
    return x


def arm_of(tag: str) -> str:
    return "outside" if tag.startswith("o") else "main"


def proposers_on_file() -> list[str]:
    """Tags (1..4, o1..o4) with a round-1 reply on file, main arm first."""
    tags = {t for t, r in _replies() if r == 1}
    return sorted(tags, key=lambda t: (t.startswith("o"), int(t.lstrip("o"))))


def _replies() -> list[tuple[str, int]]:
    out = []
    d = fpath("replies")
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.startswith("p") and f.endswith(".txt") and "_r" in f:
            tag, r = f[1:-4].split("_r")
            out.append((tag, int(r)))
    return out


# ------------------------------------------------------------------------------------------------ the guarded process

def guarded(steps: list[dict], sources: dict[str, str]) -> dict:
    """M6's guarded process (M6 9.2, B2), with operators_m10 as the module: a fresh `python -I -B` whose audit hook
    is installed before the module is imported."""
    req = {"paths": [HERE], "module": "operators_m10", "module_path": os.path.join(HERE, "operators_m10.py"),
           "applier_path": os.path.join(REPO, "src", "fable_constructor", "applier.py"), "steps": steps,
           "sources": sources}
    res = subprocess.run([sys.executable, "-I", "-B", os.path.join(FIXDIR, "m6", "guarded_apply.py")],
                         input=json.dumps(req), capture_output=True, text=True, timeout=1200)
    stopped = [ln for ln in res.stderr.splitlines() if ln.startswith("STOPPED ")]
    out = {"stopped": res.returncode == STOPPED_EXIT, "stopped_at": stopped[0] if stopped else None,
           "returncode": res.returncode, "outputs": None, "error": None}
    if res.returncode == 0:
        out["outputs"] = json.loads(res.stdout)["outputs"]
    elif not out["stopped"]:
        out["error"] = res.stderr[-2000:]
    return out


# ------------------------------------------------------------------------------------------------ cells

_LAWS: dict = {}
_REFILLS: dict = {}
_NORMAL: dict = {}


def laws_of(p: dict, cd: str, design: dict, exact: bool):
    import claim_m10 as C
    k = (cd, json.dumps(design, sort_keys=True), exact)
    if k not in _LAWS:
        _LAWS[k] = C.Laws(p, design, exact=exact)
    return _LAWS[k]


def refills(reader_text: str, from_words: list[int], refit_records: list[dict], op: list | None) -> list[dict]:
    """K3 (10.2): the reader world refilled from each refit record set (and, for an operator output, the same
    operator applied to the refilled world, its output chosen by tag)."""
    import calibrate_m10 as K
    import fill_m10 as Fm
    import operators_m10 as O
    key = sha256([reader_text, sorted(from_words), refit_records, op])
    if key in _REFILLS:
        return _REFILLS[key]
    out = []
    for rec in refit_records:
        if rec is None:
            continue
        f = Fm.fill(reader_text, set(from_words), rec, K.REFIT_DESIGN)
        if f is None:
            continue
        t = f["text"]
        if op is not None:
            outs = [o for o in O.OPERATORS[op[0]]("X", t, []) if o["tag"] == op[1] and o.get("text")]
            if not outs:
                continue
            t = outs[0]["text"]
        q = Fm.parse_one(t)
        if q is not None:
            out.append(q)
    _REFILLS[key] = out
    return out


def k3_normal(qs: list[dict], key: str, design: dict) -> dict | None:
    """Mean of the refills' means; mean of their variances plus the variance of their means (10.2), in binary64
    per refill, converted exactly (22.2)."""
    import claim_m10 as C
    k = (key, json.dumps(design, sort_keys=True))
    if k in _NORMAL:
        return _NORMAL[k]
    acc: dict = {}
    n = 0
    for q in qs:
        lw = C.Laws(q, design, exact=False)
        if lw.na:
            continue
        n += 1
        for fam, mom in (("B", lw.Bmoments), ("S", lw.Smoments), ("Y", lw.Ymoments)):
            for kk, (mu, v) in mom.items():
                a = acc.setdefault((fam, *(kk if isinstance(kk, tuple) else (kk,))), [0.0, 0.0, 0.0])
                a[0] += float(mu)
                a[1] += float(mu) ** 2
                a[2] += float(v)
    out = None
    if n:
        out = {kk: (Fraction(s1 / n), Fraction(sv / n + max(0.0, s2 / n - (s1 / n) ** 2))) for kk, (s1, s2, sv) in acc.items()}
    _NORMAL[k] = out
    return out


def compute_cell(rec: Record, args: dict) -> dict:
    """One cell (7.1), from the record alone: the account's world statement, the draw, and for K3 the reader world,
    its words and the refits' draws. Returns the runner's result (verdict, reason, counts, statistics, spread)."""
    import claim_m10 as C
    import fill_m10 as Fm
    world = rec.get(args["world_statement"])["payload"]
    draw = rec.get(args["draw"])["payload"]
    dz = next(rec.get(d) for d in rec.get(args["draw"])["reads"] if rec.get(d)["payload"].get("role") == "draw_design")
    design = _design_of(dz["payload"]["value"])
    if "record" not in draw:
        return {"verdict": "not applicable", "reason": "set_refused", "statistics": []}
    p = Fm.parse_one(world["text"])
    if p is None:
        return {"verdict": "not applicable", "reason": "not_parsed", "statistics": []}
    crit = args["criterion"]
    if crit == "K3":
        reader = rec.get(args["reader_world"])["payload"]["text"]
        recs = [rec.get(d)["payload"].get("record") for d in args["refits"]]
        qs = refills(reader, args["from_words"], recs, args.get("op"))
        normal = k3_normal(qs, sha256([reader, args["from_words"], args["refits"], args.get("op")]), design)
        if normal is None:
            return {"verdict": "not applicable", "reason": "no_refill", "statistics": []}
        laws = laws_of(p, world["content_digest"], design, exact=False)
        res = C.cell(laws, draw["record"], FAMILIES[crit], normal)
    else:
        laws = laws_of(p, world["content_digest"], design, exact=True)
        res = C.cell(laws, draw["record"], FAMILIES[crit])
    return plain({k: v for k, v in res.items()})


def _design_of(value: dict) -> dict:
    return value["design"] if isinstance(value, dict) and "design" in value else value


def cell_runner(args: dict, rec: Record, e: dict) -> dict:
    """Replay of a runner cell (12.1 item 11): computed again from the record."""
    return {**{k: v for k, v in e["payload"].items() if k in ("criterion", "reading", "arm")}, **compute_cell(rec, args)}


def refit_runner(args: dict, rec: Record, e: dict) -> dict:
    """Replay of a refit draw: drawn again from the filled world's statement."""
    import draws_m10 as Dm
    import fill_m10 as Fm
    st = rec.get(args["source"])
    dz = next(rec.get(d) for d in e["reads"] if rec.get(d)["payload"].get("role") == "draw_design")
    got = Dm.draw(Fm.parse_one(st["payload"]["text"]), _design_of(dz["payload"]["value"]), args["seed"])
    out = {k: v for k, v in e["payload"].items() if k not in ("record", "refused")}
    out.update({"record": got["record"]} if "record" in got else {"refused": got["refused"]})
    return out


# ------------------------------------------------------------------------------------------------ the build

class PhaseA:
    """The phase-A record (12.1), rebuilt from the files under FILES by each run."""

    def __init__(self, path: str, say=None):
        for q in (path, path + ".head"):
            if os.path.exists(q):
                os.remove(q)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.rec = Record(path)
        self.say = say or (lambda *_: None)
        self.R = refs()
        self.ev: dict = {"sheet": {}, "input": {}, "draw": {}, "reply": {}, "msg": {}, "world": {}, "account": {},
                         "fill": {}, "out": {}, "design": {}}
        self.pool: list = []
        self.nodes: dict = {}
        self.sets: list[str] = []
        self.notes: list[str] = []

    # -------------------------------------------------------------- helpers
    def inp(self, role, value, writer=BUILD_AGENT, reads=()):
        return self.rec.append("input", writer, input_payload(role, value), reads=list(reads),
                               boundary=TAG if writer.get("as") in ("model", "person") else None)

    def source(self, text, writer, language, reads=(), **extra):
        return self.rec.append("source", writer, {"text": text, "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                                                  "language": language, **extra}, reads=list(reads),
                               boundary=TAG if writer.get("as") in ("model", "person") else None)

    def statement(self, b, writer, reads=(), **extra):
        import lang_m10 as L6
        payload = {"text": b.text, "language": getattr(b, "reader", None) or "L5", "parser": self.R["parser"],
                   "id": b.id, "name": b.name, "block_kind": b.kind, "content": L6.L5._plain(L6.L5._content(b)),
                   "content_digest": L6.identity(b), **extra}
        return self.rec.append("statement", writer, payload, reads=list(reads),
                               boundary=TAG if writer.get("as") in ("model", "person") else None)

    def refusal(self, b, writer, reads=(), **extra):
        import lang_m10 as L6
        return self.rec.append("refusal", writer, {"block": b.id, "parser": self.R["parser"],
                                                   "refusals": L6.L5._plain([r.as_dict() for r in b.refusals]), **extra},
                               reads=list(reads), boundary=TAG if writer.get("as") in ("model", "person") else None)

    def parse_resolved(self, text: str, name: str):
        import lang_m10 as L6
        bs = L6.parse(text)
        L6.resolve(self.pool + [(name, bs)])
        self.pool.append((name, bs))
        return bs

    # -------------------------------------------------------------- items 1 to 4
    def inputs_and_seal(self):
        I = _load(os.path.join(HERE, "inputs_m10.json"))
        for s in SHEETS:
            self.ev["sheet"][s] = self.source(_text(os.path.join(HERE, "sheets", s)), BUILD_AGENT, "sheet",
                                              file=f"sheets/{s}")
        for i in I["inputs"]:
            self.ev["input"][i["role"]] = self.inp(i["role"], i["value"])
        self.ev["input"]["code_digests"] = self.inp("code_digests", I["code_digests"])
        for k in ("draws", "claim", "fill"):
            self.ev["input"]["runner_" + k] = self.inp("runner", self.R[k], W_SCRIPT)
        self.ev["input"]["runner_m9"] = self.inp("runner", ref("runner_m9", os.path.join(FIXDIR, "m9", "runner_m9.py"),
                                                               LANG_FILES), W_SCRIPT)
        com = _load(fpath("seal", "commitment.json"))
        self.sealed = None
        self.ev["sealed"] = {}
        for t in sorted(com["tries"], key=lambda t: t["try"]):
            sw = self.inp("sealed_world", {"commitment": t["commitment"], "sheet_sha256": t["sheet_sha256"],
                                           "try": t["try"]}, W_SEAL)
            self.inp("seal_check", {"codes": t["codes"], "try": t["try"], "accepted": t["accepted"]}, W_SEAL, [sw["digest"]])
            self.ev["sealed"][t["try"]] = sw
            if t["accepted"]:
                self.sealed = sw
        if self.sealed is None:
            raise SystemExit("no accepted try in seal/commitment.json")
        self.draw_file("R1", self.ev["input"]["draw_design"])

    def draw_file(self, set_name: str, design_ev: dict):
        d = _load(fpath("draws", f"{set_name}.json"))
        if d["sealed"] != self.sealed["payload"]["value"]["commitment"]:
            raise SystemExit(f"{set_name} names another commitment")
        payload = {"side": "world", "seed": d["seed"], "sealed": d["sealed"], "design": design_ev["digest"],
                   "runner": self.R["draws"], "runner_part": "draw", "args": {"set": set_name, "seed": d["seed"]}}
        payload.update({"record": d["record"]} if "record" in d else {"refused": d["refused"]})
        e = self.rec.append("draw", W_DRAW, payload, reads=[self.ev["input"]["runner_draws"]["digest"], design_ev["digest"],
                                                             self.ev["input"]["seeds"]["digest"], self.sealed["digest"]])
        self.ev["draw"][set_name] = {"event": e, "design": _design_of(design_ev["payload"]["value"]),
                                     "record": d.get("record")}
        return e

    # -------------------------------------------------------------- item 5
    def rounds(self):
        m1 = self.source(_text(fpath("messages", "round1.txt")), BUILD_AGENT, "message",
                         [self.ev["sheet"]["round1.txt"]["digest"], self.ev["draw"]["R1"]["event"]["digest"]],
                         file="messages/round1.txt")
        self.ev["msg"]["r1"] = m1
        self.r2_sets: dict[str, list[str]] = {}
        self.requests: dict[str, dict] = {}
        for tag in proposers_on_file():
            who = proposer_writer(tag)
            r1 = self.source(_text(fpath("replies", f"p{tag}_r1.txt")), who, "reply", [m1["digest"]],
                             file=f"replies/p{tag}_r1.txt")
            self.ev["reply"][(tag, 1)] = r1
            rq_path = fpath("requests", f"p{tag}.json")
            if not os.path.exists(rq_path):
                continue
            rq = _load(rq_path)
            self.requests[tag] = rq
            draws = []
            for st in rq["sets"]:
                de = self.inp("draw_design", {"set": st["set"], "design": st["design"], "passage": st["passage"],
                                              "marked_by": "the M10 build agent (LLM-assisted)",
                                              "passages": rq["passages"]},
                              W_REQ, [r1["digest"], self.ev["input"]["request_rule"]["digest"]])
                self.ev["design"][st["set"]] = de
                if os.path.exists(fpath("draws", f"{st['set']}.json")):
                    de_ = self.draw_file(st["set"], de)
                    draws.append(de_)
                    if "record" in de_["payload"]:
                        self.r2_sets.setdefault(tag, []).append(st["set"])
                    else:
                        self.notes.append(f"{st['set']}: refused by the draw ({de_['payload']['refused']}); "
                                          f"listed as not met, not a world of the tables")
            m2p = fpath("messages", f"round2_p{tag}.txt")
            if os.path.exists(m2p):
                m2 = self.source(_text(m2p), BUILD_AGENT, "message",
                                 [self.ev["sheet"]["round2.txt"]["digest"], r1["digest"]] + [d["digest"] for d in draws],
                                 file=f"messages/round2_p{tag}.txt")
                self.ev["msg"][("r2", tag)] = m2
                r2p = fpath("replies", f"p{tag}_r2.txt")
                if os.path.exists(r2p):
                    self.ev["reply"][(tag, 2)] = self.source(_text(r2p), who, "reply",
                                                             [m1["digest"], r1["digest"], m2["digest"]],
                                                             file=f"replies/p{tag}_r2.txt")

    # -------------------------------------------------------------- item 6
    def readers(self):
        import lang_m10 as L6
        import units_m10 as U
        self.world_ids: list[str] = []
        for (tag, r), rep in sorted(self.ev["reply"].items(), key=lambda kv: kv[1]["seq"]):
            sheet_p = fpath("readers", "sheets", f"p{tag}_r{r}.txt")
            if not os.path.exists(sheet_p):
                continue
            reads = [rep["digest"]] + ([self.ev["reply"][(tag, 1)]["digest"]] if r == 2 else [])
            sh = self.source(_text(sheet_p), BUILD_AGENT, "sheet",
                             reads + [self.ev["sheet"]["reader_r%d.txt" % r]["digest"]], file=f"readers/sheets/p{tag}_r{r}.txt")
            reply_text = _text(fpath("replies", f"p{tag}_r{r}.txt"))
            earlier = _text(fpath("replies", f"p{tag}_r1.txt")) if r == 2 else None
            texts = U.reply_texts(reply_text, earlier)
            for a in ("a", "b"):
                rp = fpath("readers", f"p{tag}_r{r}_{a}.txt")
                if not os.path.exists(rp):
                    continue
                who = {"name": f"M10 reader p{tag}r{r}{a}, a fresh agent started by the orchestrating session with one "
                               f"reader sheet", "as": "model"}
                raw = _text(rp)
                src = self.source(raw, who, "reply", [sh["digest"]], file=f"readers/p{tag}_r{r}_{a}.txt")
                st_text = U.Q.statements_text(raw)[0]
                bs = L6.parse(st_text)
                L6.resolve([(f"reader p{tag}r{r}{a}", bs)])
                rows = U.match_reply(st_text, texts)
                prefix = f"P{tag.upper()}R{r}{a}"
                by_id = {}
                for b in bs:
                    if b.refusals:
                        self.refusal(b, who, [src["digest"]], source=src["digest"],
                                     follows=sorted({x.id for x in bs if x.refusals and x is not b
                                                     and x.id in " ".join(s for _n, s in b.lines).split()}))
                        continue
                    se = self.statement(b, who, [src["digest"]], source=src["digest"])
                    by_id[b.id] = se
                    if b.kind != "world" or not L6.is_sexed(b):
                        continue
                    wid = f"{prefix}.{b.id}"
                    lines = b.text.split("\n")
                    lines[0] = lines[0].replace(b.id, wid, 1)
                    ptext = "\n".join(lines)
                    pb = self.parse_resolved(ptext, f"prefixed {wid}")
                    if pb[0].refusals:
                        self.refusal(pb[0], W_SCRIPT, [se["digest"]], refiles=se["digest"])
                        continue
                    pe = self.statement(pb[0], W_SCRIPT, [se["digest"]], refiles=se["digest"], source=src["digest"])
                    fw = {rd: sorted(U.lines_from_words(rows, b.header_line, rd)) for rd in U.READINGS}
                    eo = {rd: sorted(rw["line"] - b.header_line + 1 for rw in rows
                                     if r == 2 and rw["header"] == b.header_line and rw["from_words"][rd]
                                     and all(q["messages"] == ["earlier"] for q in rw["quotations"]
                                             if (q["places"] == 1 if rd == "single" else q["places"] >= 1)))
                          for rd in U.READINGS}
                    self.ev["world"][wid] = pe
                    self.world_ids.append(wid)
                    self.nodes[wid] = {"kind": "reader", "p": pb[0].parsed, "text": ptext, "proposer": f"p{tag}",
                                       "round": r, "arm": arm_of(tag), "reader": f"p{tag}r{r}{a}",
                                       "from_words": {k: set(v) for k, v in fw.items()},
                                       "earlier_only": {k: set(v) for k, v in eo.items()},
                                       "number_not_in_words": [rw["line"] - b.header_line + 1 for rw in rows
                                                               if rw["header"] == b.header_line and rw["number_not_in_words"]]}
        for wid, nd in self.nodes.items():
            if nd["kind"] == "reader" and nd["round"] == 2:
                nd["round1_worlds"] = [w for w, m in self.nodes.items() if m["kind"] == "reader" and m["round"] == 1
                                       and m["proposer"] == nd["proposer"]]

    def account(self, wid: str, world_ev: dict):
        import lang_m10 as L6
        bs = self.parse_resolved(L6.account_text(wid), f"account A.{wid}")
        if bs[0].refusals:
            return self.refusal(bs[0], W_ACCOUNTS, [world_ev["digest"]])
        e = self.statement(bs[0], W_ACCOUNTS, [world_ev["digest"]])
        self.ev["account"][wid] = e
        return e

    # -------------------------------------------------------------- item 7
    def fills_and_operators(self):
        import fill_m10 as Fm
        import lang_m10 as L6
        R1 = self.ev["draw"]["R1"]
        for wid in list(self.world_ids):
            self.account(wid, self.ev["world"][wid])
        self.fill_ids: list[str] = []
        for wid in list(self.world_ids):
            nd = self.nodes[wid]
            for rd in READINGS_FOUND:
                fid = f"{wid}.fill.{rd}"
                out = Fm.fill(nd["text"], nd["from_words"][rd], R1["record"], R1["design"], new_id=fid)
                reads = [self.ev["world"][wid]["digest"], self.ev["input"]["fill_rule"]["digest"], R1["event"]["digest"]]
                if out is None:
                    self.notes.append(f"{wid}: no fill under `{rd}` (every survive and start line from words, or "
                                      f"the world's kinds are not the records')")
                    continue
                bs = self.parse_resolved(out["text"], f"fill {fid}")
                extra = {"reading": rd, "from_words": sorted(nd["from_words"][rd]), "filled": plain(out["replaced"]),
                         "not_kept": plain(out["not_kept"]), "not_met": plain(out["not_met"]), "fills": wid}
                if len(bs) != 1 or bs[0].refusals:
                    self.refusal(bs[0], W_FILL, reads, **extra)
                    continue
                fe = self.statement(bs[0], W_FILL, reads, **extra)
                self.ev["fill"][fid] = fe
                self.fill_ids.append(fid)
                self.nodes[fid] = {"kind": "fill", "source": wid, "p": bs[0].parsed, "text": out["text"], "reading": rd,
                                   "arm": nd["arm"], "not_kept": out["not_kept"], "not_met": out["not_met"]}
                self.account(fid, fe)
        fam0 = self.ev["input"]["operator_family"]
        srcs = self.world_ids + self.fill_ids
        stmt_of = {w: (self.ev["world"].get(w) or self.ev["fill"][w])["digest"] for w in srcs}
        fam_v = json.loads(json.dumps(fam0["payload"]["value"]))
        for st in fam_v["steps"]:
            st["sources"] = list(srcs)
        fam = self.inp("operator_family", fam_v, W_SCRIPT, [fam0["digest"]] + [stmt_of[w] for w in srcs])
        self.ev["family"] = fam
        self.op_ids: list[str] = []
        if not srcs:
            return
        g = guarded(fam_v["steps"], {w: self.nodes[w]["text"] for w in srcs})
        if g["outputs"] is None:
            raise SystemExit(f"the guarded process did not apply the family: {g}")
        earlier = {e["payload"]["content_digest"]: e["digest"] for e in self.rec.of_kind("statement")}
        for o in g["outputs"]:
            meta = {"name": o["operator"], "kind": "blind", "sources": [stmt_of[o["source"]]], "args": o["args"],
                    "tag": o["tag"], "step": o["step"]}
            w = {"name": o["operator"], "as": "operator"}
            reads = [stmt_of[o["source"]], fam["digest"]]
            if o["text"] is None:
                self.rec.append("refusal", w, {"operator": meta, "kind": "blind", "text": None, "parser": None,
                                               "refusals": [{"block": o["id"], "code": o["code"], "reason": o["reason"]}]},
                                reads=reads)
                continue
            bs = self.parse_resolved(o["text"], f"out {o['id']}")
            if len(bs) != 1 or bs[0].refusals or bs[0].id != o["id"]:
                self.rec.append("refusal", w, {"operator": meta, "kind": "blind", "text": o["text"], "parser": self.R["parser"],
                                               "refusals": L6.L5._plain([r.as_dict() for x in bs for r in x.refusals])},
                                reads=reads)
                continue
            cd = L6.identity(bs[0])
            extra = {"operator": meta}
            dup = cd in earlier
            if dup:
                extra["same_content_as"] = cd
            e = self.statement(bs[0], w, reads, **extra)
            earlier.setdefault(cd, e["digest"])
            stmt_of[o["id"]] = e["digest"]
            src_nd = self.nodes[o["source"]]
            self.nodes[o["id"]] = {"kind": "operator", "source": o["source"], "operator": o["operator"], "p": bs[0].parsed,
                                   "text": o["text"], "arm": src_nd["arm"], "duplicate": dup, "tag": o["tag"],
                                   "of_fill": src_nd["kind"] == "fill", "reading": src_nd.get("reading")}
            self.ev["out"][o["id"]] = e
            if not dup:
                self.op_ids.append(o["id"])
                self.account(o["id"], e)

    # -------------------------------------------------------------- the tables (10.1)
    def table_accounts(self) -> dict:
        """Per arm, criterion and reading of found, the accounts (world ids) in filing order. K1 is the same under
        both readings (it fills nothing); it is listed under each so that every table has both."""
        out = {}
        for arm in ARMS:
            for c in CRITERIA:
                for rd in READINGS_FOUND:
                    ws = []
                    for wid in self.ev["account"]:
                        nd = self.nodes[wid]
                        if nd["arm"] != arm:
                            continue
                        if c == "K1":
                            ok = nd["kind"] == "reader" or (nd["kind"] == "operator" and not nd["of_fill"])
                        else:
                            ok = (nd["kind"] == "fill" and nd["reading"] == rd) or (
                                nd["kind"] == "operator" and nd["of_fill"] and nd["reading"] == rd)
                        if ok:
                            ws.append(wid)
                    out[(arm, c, rd)] = ws
        return out

    def statements_part(self):
        self.say("inputs, seal, R1")
        self.inputs_and_seal()
        self.say("rounds")
        self.rounds()
        self.say("readers")
        self.readers()
        self.say("accounts, fills, operators")
        self.fills_and_operators()
        # each arm's tables have the record sets of its own requests (22.5): R1, its R2 sets in order, T1 to T3
        self.sets_of = {arm: ["R1"] + [s for tag in proposers_on_file() if arm_of(tag) == arm
                                       for s in self.r2_sets.get(tag, [])] + ["T1", "T2", "T3"] for arm in ARMS}
        self.subsets_of = {arm: [[x] for x in ss] + [["T1", "T2", "T3"], ["R1", "T1", "T2", "T3"], list(ss)]
                           for arm, ss in self.sets_of.items()}
        self.sets = list(dict.fromkeys(x for arm in ARMS for x in self.sets_of[arm]))
        self.ev["subsets"] = self.inp("subsets", {"sets": self.sets_of, "subsets": self.subsets_of}, W_SCRIPT,
                                      [self.ev["input"]["subsets"]["digest"]])
        self.tabs = self.table_accounts()
        self.ev["tables"] = {}
        for (arm, c, rd), ws in self.tabs.items():
            if ws:
                self.ev["tables"][(arm, c, rd)] = self.inp("family", {"name": f"{arm} {c} {rd}", "members": [
                    {"event": self.ev["account"][w]["digest"], "world": w} for w in ws]}, W_SCRIPT,
                    [self.ev["account"][w]["digest"] for w in ws])
        now = code_digests(CODE_FILES_STEP0)
        filed = _load(os.path.join(HERE, "inputs_m10.json"))["code_digests"]["step_0"]
        changed = sorted(f for f in filed if filed[f] != now.get(f))
        before = os.path.join(HERE, "code_digests_before_replies.json")
        changed2 = []
        if os.path.exists(before):
            b2 = _load(before)["files"]
            now2 = code_digests(list(b2))
            changed2 = sorted(f for f in b2 if b2[f] != now2[f])
        self.code_changes = {"changed_since_step_0": changed, "changed_since_before_replies": changed2,
                             "why": _load(os.path.join(HERE, "code_changes.json")) if os.path.exists(
                                 os.path.join(HERE, "code_changes.json")) else {}}
        self.ev["digests"] = self.source(json.dumps({"step_0": now, **self.code_changes}, indent=1, sort_keys=True),
                                         W_SCRIPT, "json", [self.ev["input"]["code_digests"]["digest"]])
        bad = VAR.record_check(self.rec, self.ev["family"]["digest"])
        if bad:
            raise SystemExit(f"variation.record_check: {bad}")

    # -------------------------------------------------------------- items 9 to 12
    def held_out(self):
        for t in ("T1", "T2", "T3"):
            if not os.path.exists(fpath("draws", f"{t}.json")):
                raise SystemExit(f"draws/{t}.json is not on file: step 11b first")
            self.draw_file(t, self.ev["input"]["draw_design"])

    def refits(self):
        """12.1 item 10: the K3 refits' draws from each fill output, at the seeds and design of 22.2, filed under a
        seeds input and a draw_design input of their own (a draw reads one of each)."""
        import calibrate_m10 as K
        import draws_m10 as Dm
        seeds = list(range(K.REFIT_SEED, K.REFIT_SEED + K.REFITS))
        self.ev["refit_seeds"] = self.inp("seeds", {"world": seeds, "of": "K3 refits (10.2, 22.2)"}, W_SCRIPT,
                                          [self.ev["input"]["seeds"]["digest"]])
        self.ev["refit_design"] = self.inp("draw_design", {"name": "refit", "design": K.REFIT_DESIGN}, W_SCRIPT,
                                           [self.ev["input"]["retention_criterion"]["digest"]])
        self.refit_draws: dict[str, list[str]] = {}
        for fid in self.fill_ids:
            fe = self.ev["fill"][fid]
            p = self.nodes[fid]["p"]
            ds = []
            for s in seeds:
                got = Dm.draw(p, K.REFIT_DESIGN, s)
                pl = {"side": "world", "world": fe["payload"]["content_digest"], "seed": s,
                      "design": self.ev["refit_design"]["digest"], "runner": self.R["draws"], "runner_part": "refit",
                      "args": {"source": fe["digest"], "seed": s}}
                pl.update({"record": got["record"]} if "record" in got else {"refused": got["refused"]})
                e = self.rec.append("draw", W_REFIT, pl, reads=[self.ev["input"]["runner_draws"]["digest"],
                                                                 self.ev["refit_design"]["digest"],
                                                                 self.ev["refit_seeds"]["digest"], fe["digest"]])
                ds.append(e["digest"])
            self.refit_draws[fid] = ds

    def cells(self):
        self.cells_of: dict = {}
        n = 0
        for (arm, c, rd), ws in self.tabs.items():
            if not ws or (c == "K1" and rd == "single"):
                continue
            for wid in ws:
                nd = self.nodes[wid]
                acc = self.ev["account"][wid]
                wst = (self.ev["world"].get(wid) or self.ev["fill"].get(wid) or self.ev["out"].get(wid))
                for s in self.sets_of[arm]:
                    d = self.ev["draw"][s]["event"]
                    args = {"criterion": c, "account": acc["digest"], "world_statement": wst["digest"], "draw": d["digest"]}
                    reads = [acc["digest"], wst["digest"], d["digest"], self.ev["input"]["summaries"]["digest"],
                             self.ev["input"]["tolerance"]["digest"]]
                    if c == "K3":
                        fid = wid if nd["kind"] == "fill" else nd["source"]
                        fnd = self.nodes[fid]
                        args.update(reader_world=self.ev["world"][fnd["source"]]["digest"],
                                    from_words=sorted(self.nodes[fnd["source"]]["from_words"][rd]),
                                    refits=self.refit_draws[fid],
                                    op=[nd["operator"], nd["tag"]] if nd["kind"] == "operator" else None)
                        reads += self.refit_draws[fid] + [args["reader_world"]]
                    res = compute_cell(self.rec, args)
                    payload = {"account": f"A.{wid}", "claim": f"drawn from {wid}", "world": s, "criterion": c,
                               "reading": rd if c != "K1" else "any and single", "arm": arm,
                               "runner": self.R["claim"], "runner_part": "cell", "args": args, **res}
                    e = self.rec.append("runner_cell", W_CLAIM, payload, reads=list(dict.fromkeys(reads)))
                    self.cells_of.setdefault((arm, c, rd if c != "K1" else "any"), []).append(
                        {"account": wid, "world": s, "claim": f"drawn from {wid}", "verdict": res["verdict"],
                         "marks": {}, "event": e["digest"], "counts": res.get("counts"), "reason": res.get("reason")})
                    n += 1
            self.say(f"cells {arm} {c} {rd}: {n} so far")

    def relations(self) -> dict:
        out = {}
        for (arm, c, rd), cs in self.cells_of.items():
            accs = list(dict.fromkeys(x["account"] for x in cs))
            rel_ = RET.runner_relation(cs, accs, self.sets_of[arm], self.subsets_of[arm])
            kept_T = {}
            for reading in ("i", "ii"):
                for order in ("failure_first", "nc_first"):
                    row = next(r for r in rel_["readings"][reading]["orders"][order]["rows"] if r["S"] == ["T1", "T2", "T3"])
                    kept_T[(reading, order)] = row["kept"]
            same = len({tuple(v) for v in kept_T.values()}) == 1
            if not same:
                self.notes.append(f"FAULT: {arm} {c} {rd}: the readings or orders give different kept sets on T1-T3")
            out[(arm, c, rd)] = {"relation": rel_, "kept": kept_T[("i", "failure_first")], "readings_orders_agree": same}
        return out

    def survivors(self, rels: dict) -> dict:
        named = _load(os.path.join(HERE, "calibration", "named.json"))["named"]
        z = _z_parsed()
        out = {"criterion_named": named, "arms": {}}
        for arm in ARMS:
            per = {}
            for (a, c, rd), v in rels.items():
                if a != arm:
                    continue
                rows = []
                for wid in v["kept"]:
                    rows.append(self.survivor_row(wid, rd, z))
                per[f"{c} {rd}"] = {"kept": v["kept"], "rows": rows, "named": c == named,
                                    "readings_orders_agree": v["readings_orders_agree"]}
            out["arms"][arm] = per
        return out

    def lineage(self, wid: str) -> list[str]:
        nd = self.nodes[wid]
        return [wid] + (self.lineage(nd["source"]) if nd["kind"] in ("fill", "operator") else [])

    def survivor_row(self, wid: str, rd: str, z: dict) -> dict:
        import parts_m10 as P
        nd = self.nodes[wid]
        parts = P.parts(nd["p"])
        rows = {}
        for part in P.MECHANISM:
            if part not in parts:
                continue
            fs = P.first_stater(wid, part, self.nodes, rd)
            shown_to = self.shown_to(fs, part, nd["p"], rd, z)
            appears = self.appears(part, nd["p"], rd, z)
            rows[part] = {"value": plain(parts[part]), "first_stater": fs, "shown": shown_to, "appears": appears}
        return {"account": f"A.{wid}", "world": wid, "lineage": self.lineage(wid), "statement": (
            self.ev["world"].get(wid) or self.ev["fill"].get(wid) or self.ev["out"].get(wid))["digest"],
            "account_statement": self.ev["account"][wid]["digest"], "parts": rows,
            "values": {k: plain(parts[k]) for k in P.VALUES if k in parts}}

    def shown_to(self, fs: dict, part: str, p: dict, rd: str, z: dict) -> dict:
        """11.3: what the first stater was shown, and whether the part is in it."""
        import parts_m10 as P
        st = fs["stater"]
        if st == "operator":
            src = self.nodes[self.nodes[fs["world"]]["source"]]["p"]
            return {"to": "operator", "result": P.shown(part, p, [src]) or "shown to no source before its first stater"}
        res = {}
        if st in ("reader", "mixed"):
            res["reader"] = P.shown(part, p, [z]) or "shown to no source before its first stater"
        if st in ("proposer", "mixed"):
            rnd = fs.get("round", 1)
            if rnd == 1:
                res["proposer"] = "shown to no source before its first stater"
            else:
                w1 = [self.nodes[w]["p"] for w in self.nodes[fs["world"]].get("round1_worlds", [])
                      if _part_from_words(self.nodes[w], part, rd)]
                res["proposer"] = P.shown(part, p, w1) or "shown to no source before its first stater"
        return {"to": st, "result": res}

    def appears(self, part: str, p: dict, rd: str, z: dict) -> str | None:
        """11.4, as M10's words say: in Z, in any world shown to an operator, or in any reader world whose lines
        making the part come from words."""
        import parts_m10 as P
        ws = [z]
        ws += [self.nodes[w]["p"] for w in self.nodes if self.nodes[w]["kind"] in ("reader", "fill")]
        ws += [self.nodes[w]["p"] for w in self.nodes if self.nodes[w]["kind"] == "reader"
               and _part_from_words(self.nodes[w], part, rd)]
        return P.shown(part, p, ws)

    def file_survivors(self, surv: dict, rels: dict):
        reads = [e for cs in self.cells_of.values() for e in (x["event"] for x in cs)]
        self.ev["survivors"] = self.inp("survivors", surv, W_RET, reads)

    def run_replay(self):
        import lang_m10 as L6
        rev, _ = REPLAY(self.rec, REPO, parsers={"lang_m10": L6.parse_identity},
                        runners={"claim_m10": cell_runner, "draws_m10": refit_runner}, checker_now={})
        return rev

    def rerun(self, rels: dict):
        """12.1 item 13: the second agent's report, filed as a source and compared field by field."""
        p = fpath("rerun", "report.json")
        if not os.path.exists(p):
            return None
        text = _text(p)
        src = self.source(text, {"name": "M10 second agent (LLM-assisted), started by the orchestrating session",
                                 "as": "model"}, "json", file="rerun/report.json")
        theirs = json.loads(text)
        diffs = []
        mine = {}
        for (arm, c, rd), cs in self.cells_of.items():
            for x in cs:
                mine[f"{arm}|{c}|{rd}|{x['account']}|{x['world']}"] = x["verdict"]
        for k, v in mine.items():
            t = (theirs.get("cells") or {}).get(k)
            if t != v:
                diffs.append({"cell": k, "phase_a": v, "rerun": t})
        for k in (theirs.get("cells") or {}):
            if k not in mine:
                diffs.append({"cell": k, "phase_a": None, "rerun": theirs["cells"][k]})
        for (arm, c, rd), v in rels.items():
            k = f"{arm}|{c}|{rd}"
            t = (theirs.get("kept") or {}).get(k)
            if t != v["kept"]:
                diffs.append({"kept": k, "phase_a": v["kept"], "rerun": t})
        cmp_ = {"cells_compared": len(mine), "differences": diffs}
        self.source(json.dumps(cmp_, indent=1, sort_keys=True), W_SCRIPT, "json", [src["digest"]] +
                    [x["event"] for cs in self.cells_of.values() for x in cs])
        return cmp_

    def beside(self, rels: dict) -> dict:
        """10.3 and 10.4, reported: ties among the kept accounts (their states over every record set); for each
        world that fails on a held-out set, its operator neighbours (by statement, mapped to accounts) holding
        there; and the two readers of each reply compared by content digest and by mechanism parts."""
        import parts_m10 as P
        out: dict = {"ties": {}, "neighbours": {}, "readers": {}}
        stmt_world = {}
        for w in self.ev["account"]:
            e = self.ev["world"].get(w) or self.ev["fill"].get(w) or self.ev["out"].get(w)
            stmt_world[e["digest"]] = w
        for (arm, c, rd), v in rels.items():
            per = v["relation"]["readings"]["i"]["per_world"]
            kept = v["kept"]
            out["ties"][f"{arm} {c} {rd}"] = VAR.tie_groups({a: per[a] for a in kept})
            rows = []
            for a in per:
                bad = [t for t in ("T1", "T2", "T3") if per[a][t] == "fails"]
                if not bad or self.nodes[a]["kind"] == "operator":
                    continue
                st = (self.ev["world"].get(a) or self.ev["fill"].get(a))["digest"]
                ns = [stmt_world.get(d) for d in VAR.neighbourhood(self.rec, st, ("mirror_sex", "drop", "shift"))]
                ns = [n for n in ns if n in per]
                rows.append({"account": a, "fails_on": bad,
                             "neighbours_holding": {t: [n for n in ns if per[n][t] == "holds"] for t in bad}})
            out["neighbours"][f"{arm} {c} {rd}"] = rows
        by_reply: dict = {}
        for w, nd in self.nodes.items():
            if nd["kind"] == "reader":
                by_reply.setdefault(nd["reader"][:-1], {}).setdefault(nd["reader"][-1], []).append(w)
        for reply, rs in sorted(by_reply.items()):
            a_, b_ = rs.get("a", []), rs.get("b", [])
            cd = lambda w: self.ev["world"][w]["payload"]["content_digest"]  # noqa: E731
            out["readers"][reply] = {
                "worlds": {"a": a_, "b": b_},
                "same_content": [[x, y] for x in a_ for y in b_ if cd(x) == cd(y)],
                "parts": {f"{x}|{y}": P.compare(self.nodes[x]["p"], self.nodes[y]["p"])["parts"] for x in a_ for y in b_}}
        return out

    def cells_part(self) -> dict:
        self.statements_part()
        self.say("held-out sets")
        self.held_out()
        self.say("refits")
        self.refits()
        self.say("cells")
        self.cells()
        rels = self.relations()
        surv = self.survivors(rels)
        self.say("replay")
        rev = self.run_replay()
        self.file_survivors(surv, rels)
        cmp_ = self.rerun(rels)
        return {"rels": rels, "survivors": surv, "replay": rev["payload"]["summary"], "rerun": cmp_,
                "beside": self.beside(rels)}


def _part_from_words(nd: dict, part: str, rd: str) -> bool:
    import parts_m10 as P
    ls = P.part_lines(nd["text"]).get(part, [])
    return bool(ls) and all(n in nd["from_words"][rd] for n in ls)


def _z_parsed() -> dict:
    import fill_m10 as Fm
    lines = open(os.path.join(HERE, "sheets", "sealing.txt"), encoding="utf-8").read().split("\n")
    a = next(i for i, ln in enumerate(lines) if ln.strip() == "world Z")
    b = next(i for i in range(a, len(lines)) if lines[i].strip() == "end")
    text = "\n".join(ln.strip() if i == a or i == b else "  " + ln.strip() for i, ln in enumerate(lines[a:b + 1], a))
    return Fm.parse_one(text)


def design_in_world_names(design: dict, inv: dict[str, str], kinds: list[str]) -> dict:
    """seal_m10's rule (22.3), copied so that this file imports nothing that reads the sealed folder: the design's
    crosses in the world's kind names, a broods section with no crosses list given one in the records' kind order."""
    d = json.loads(json.dumps(design))
    if "broods" in d:
        cs = d["broods"].get("crosses") or [[a, b, d["broods"]["per_cross"]] for a in kinds for b in kinds]
        d["broods"]["crosses"] = [[inv[a], inv[b], n] for a, b, n in cs]
    return d


def proposer_writer(tag: str) -> dict:
    if tag.startswith("o"):
        return {"name": f"M10 proposer p{tag}, on an outside model service, run by the orchestrating session's script",
                "as": "model"}
    return {"name": f"M10 proposer p{tag}, a fresh agent started by the orchestrating session", "as": "model"}


# ------------------------------------------------------------------------------------------------ the reports

def summary_statements(ph: PhaseA) -> dict:
    by_reader: dict = {}
    for wid, nd in ph.nodes.items():
        if nd["kind"] == "reader":
            by_reader.setdefault(nd["reader"], []).append(wid)
    refusals = [e for e in ph.rec.of_kind("refusal")]
    return {"log": rel(ph.rec.path), "head": {"seq": ph.rec.events[-1]["seq"], "digest": ph.rec.events[-1]["digest"]},
            "sets": ph.sets_of, "proposers": proposers_on_file(),
            "requests": {t: {"sets": [s["set"] for s in rq["sets"]],
                             "not_drawn": [r["passage"] for r in rq["passages"] if not r["drawn"]]}
                         for t, rq in ph.requests.items()},
            "readers": {k: v for k, v in sorted(by_reader.items())},
            "refusals": {"by_readers": sum(1 for e in refusals if e["writer"]["as"] == "model"),
                         "by_operators": sum(1 for e in refusals if e["writer"]["as"] == "operator"),
                         "other": sum(1 for e in refusals if e["writer"]["as"] not in ("model", "operator"))},
            "worlds": len(ph.world_ids), "fills": len(ph.fill_ids), "operator_outputs": len(ph.op_ids),
            "duplicates": sum(1 for n in ph.nodes.values() if n.get("duplicate")),
            "accounts": len(ph.ev["account"]),
            "tables": {f"{a} {c} {r}": len(ws) for (a, c, r), ws in ph.tabs.items()},
            "number_not_in_words": {w: n["number_not_in_words"] for w, n in ph.nodes.items()
                                    if n["kind"] == "reader" and n["number_not_in_words"]},
            "code": ph.code_changes, "notes": ph.notes}


def report_text(rep: dict) -> str:
    out = ["M10 phase A (14 specification, 12.1). Written by m10_driver.py.", ""]
    st = rep["statements"]
    for arm, ss in st["sets"].items():
        out.append(f"Record sets of the {arm} arm's tables: {', '.join(ss)}")
    out.append(f"Proposers: {', '.join('p' + t for t in st['proposers'])}")
    out.append(f"Reader worlds {st['worlds']}, fills {st['fills']}, operator outputs {st['operator_outputs']} "
               f"({st['duplicates']} duplicates), accounts {st['accounts']}")
    if "survivors" in rep:
        s = rep["survivors"]
        out.append("")
        out.append(f"The criterion named before any reply: {s['criterion_named']}.")
        for arm, per in s["arms"].items():
            for key, v in per.items():
                mark = " (named)" if v["named"] else ""
                out.append(f"{arm} arm, {key}{mark}: kept on T1-T3: {len(v['kept'])}"
                           + (": " + ", ".join(v["kept"]) if v["kept"] else ""))
        out.append("")
        out.append(f"Replay: {rep['replay']}")
        if rep.get("rerun") is not None:
            out.append(f"Second agent's re-run: {rep['rerun']['cells_compared']} cells compared, "
                       f"{len(rep['rerun']['differences'])} differences")
    if st["notes"]:
        out.append("")
        out += ["Notes:"] + ["- " + n for n in st["notes"]]
    return "\n".join(out) + "\n"


def cmd_phase_a(part: str) -> int:
    t0 = __import__("time").time()
    ph = PhaseA(fpath("record", "phase_a.log"), say=lambda m: print(m, file=sys.stderr))
    rep: dict = {"what": "M10 phase A (14 specification, 12.1)", "part": part}
    if part == "statements":
        ph.statements_part()
    else:
        res = ph.cells_part()
        rep["survivors"] = res["survivors"]
        rep["relations"] = {f"{a} {c} {r}": {"kept": v["kept"], "readings_orders_agree": v["readings_orders_agree"],
                                              "rows": v["relation"]["readings"]["i"]["orders"]["failure_first"]["rows"]}
                            for (a, c, r), v in res["rels"].items()}
        rep["cells"] = {f"{a} {c} {r}": [{k: x[k] for k in ("account", "world", "verdict", "reason", "counts")} for x in cs]
                        for (a, c, r), cs in ph.cells_of.items()}
        rep["replay"] = res["replay"]
        rep["rerun"] = res["rerun"]
        rep["beside"] = res["beside"]
    rep["statements"] = summary_statements(ph)
    rep["seconds"] = round(__import__("time").time() - t0)
    os.makedirs(fpath("report"), exist_ok=True)
    name = "phase_a_statements" if part == "statements" else "phase_a"
    with open(fpath("report", name + ".json"), "w", encoding="utf-8") as f:
        json.dump(plain(rep), f, indent=1, ensure_ascii=False, sort_keys=True)
    with open(fpath("report", name + ".txt"), "w", encoding="utf-8") as f:
        f.write(report_text(rep))
    print(f"phase A {part}: {len(ph.rec.events)} events; head seq {ph.rec.events[-1]['seq']}")
    return 0


# ================================================================================================ phase C (12.2)

def cmd_phase_c(workers: int = 3, runs: int | None = None, rate_sets: int = 2000) -> int:
    """12.2: a second log naming phase A's head; the openings; the opened world; every phase-A draw re-drawn from it
    and compared field by field; the controls of 11.6 (filed as sources holding their results); a replay."""
    import calibrate_m10 as K
    import claim_m10 as C
    import draws_m10 as Dm
    import lang_m10 as L6
    import parts_m10 as P
    from fable_constructor import seal as SEAL
    t0 = __import__("time").time()
    A = Record.load(fpath("record", "phase_a.log"))
    path = fpath("record", "phase_c.log")
    for q in (path, path + ".head"):
        if os.path.exists(q):
            os.remove(q)
    rec = Record(path)
    R_ = refs()
    head = A.events[-1]
    pr = rec.append("input", W_SCRIPT, input_payload("prior_record", {
        "seq": head["seq"], "event_digest": head["digest"], "file": rel(A.path), "sha256": file_sha256(A.path)}))
    out: dict = {"what": "M10 phase C (14 specification, 12.2)", "prior_record": pr["payload"]["value"], "tries": {}}
    H = None
    for sw in A.inputs("sealed_world"):
        v = sw["payload"]["value"]
        cp = rec.append("input", W_SCRIPT, {**input_payload("sealed_world", v),
                                             "copied_from": {"seq": sw["seq"], "event_digest": sw["digest"],
                                                             "payload_digest": sha256(sw["payload"])}}, reads=[pr["digest"]])
        d = fpath("opened", f"try{v['try']}")
        wb = open(os.path.join(d, "world.l5"), "rb").read()
        salt = bytes.fromhex(_text(os.path.join(d, "salt.txt")).strip())
        ok = SEAL.matches(salt, wb, v["commitment"])
        op = rec.append("opening", W_OPEN, {"salt": salt.hex(), "file_sha256": hashlib.sha256(wb).hexdigest(),
                                            "commitment": v["commitment"], "matches": ok, "try": v["try"]},
                        reads=[cp["digest"]])
        bs = L6.parse(wb.decode("utf-8"))
        L6.resolve([("opened", bs)])
        who = {"name": f"M10 sealing session, try {v['try']}", "as": "model"}
        b = bs[0] if bs else None
        accepted = any(e["payload"]["value"]["try"] == v["try"] and e["payload"]["value"]["accepted"]
                       for e in A.inputs("seal_check"))
        if b is not None and not b.refusals:
            st = rec.append("statement", who, {"text": b.text, "language": getattr(b, "reader", "L5"), "parser": R_["parser"],
                                               "id": b.id, "name": b.name, "block_kind": b.kind,
                                               "content": L6.L5._plain(L6.L5._content(b)), "content_digest": L6.identity(b),
                                               "sealed_by": cp["payload"]["content_digest"]},
                            reads=[op["digest"]], boundary=TAG)
            if accepted:
                H = {"p": b.parsed, "text": b.text, "statement": st, "try": v["try"]}
        elif b is not None:
            rec.append("refusal", who, {"block": b.id, "parser": R_["parser"],
                                        "refusals": L6.L5._plain([r.as_dict() for r in b.refusals])},
                       reads=[op["digest"]], boundary=TAG)
        out["tries"][v["try"]] = {"matches": ok, "accepted": accepted}
    if H is None:
        raise SystemExit("no accepted opened world")
    p = H["p"]
    m = Dm.renaming(p)
    inv = {v: k for k, v in m.items()}
    kinds = [m[k] for k in Dm.kind_order(p)]
    # 5. every phase-A draw of the sealed world re-drawn from H and compared
    rows = []
    for e in A.of_kind("draw"):
        pl = e["payload"]
        if "sealed" not in pl:
            continue
        dz = next(A.get(d) for d in e["reads"] if A.get(d)["payload"].get("role") == "draw_design")
        design = _design_of(dz["payload"]["value"])
        got = Dm.draw(p, design_in_world_names(design, inv, kinds), pl["seed"])
        mine = {"record": Dm.rename_record(got["record"], m)} if "record" in got else {"refused": got["refused"]}
        theirs = {"record": pl["record"]} if "record" in pl else {"refused": pl["refused"]}
        rows.append({"set": pl["args"]["set"], "same": mine == theirs})
    out["draws_replayed"] = rows
    rec.append("source", W_SCRIPT, {"text": json.dumps(rows, indent=1), "sha256": hashlib.sha256(
        json.dumps(rows, indent=1).encode()).hexdigest(), "language": "json", "what": "phase-A draws re-drawn from H"},
        reads=[H["statement"]["digest"]])
    # 6. the controls of 11.6
    ht = Dm.rename_world_text(H["text"], m)
    hp = __import__("fill_m10").parse_one(ht)
    laws = C.Laws(hp, Dm.BASE_DESIGN)
    rate_n = 0
    for s in range(100001, 100001 + rate_sets):
        g = Dm.draw(hp, Dm.BASE_DESIGN, s)
        if "record" not in g or C.cell(laws, g["record"])["verdict"] != "holds":
            rate_n += 1
    rate = rate_n / rate_sets
    own = []
    for e in A.of_kind("draw"):
        if "sealed" in e["payload"] and "record" in e["payload"]:
            dz = next(A.get(d) for d in e["reads"] if A.get(d)["payload"].get("role") == "draw_design")
            lw = C.Laws(hp, _design_of(dz["payload"]["value"]))
            own.append({"set": e["payload"]["args"]["set"], "verdict": C.cell(lw, e["payload"]["record"])["verdict"],
                        "note": "drawn_by_this_rule"})
    refused = sum(1 for x in own if x["verdict"] != "holds")
    bound = K.upper_quantile(len(own), rate)
    out["H_own"] = {"rate_sets": rate_sets, "rate_refused": rate_n, "cells": own, "refused": refused, "bound_999": bound,
                    "within": refused <= bound}
    table = _h_table(ht, workers, runs)
    out["H_table"] = table
    surv = _load(fpath("report", "phase_a.json"))["survivors"]
    hparts = P.parts(hp)
    repl = []
    for arm, per in surv["arms"].items():
        for key, v in per.items():
            for row in v["rows"]:
                sp = __import__("fill_m10").parse_one(_world_text_of(A, row["statement"]))
                cmp_ = P.compare(hp, sp)
                row["H_parts"] = cmp_["parts"]
                for part in P.MECHANISM:
                    if part in P.parts(sp) and cmp_["parts"].get(part) not in ("itself", "renaming"):
                        repl.append({"survivor": row["world"], "part": part})
    out["survivor_parts_against_H"] = surv
    out["one_part_replacements"] = {"listed": repl, "run": "not run by this command; listed for the report"}
    rec.append("source", W_SCRIPT, {"text": json.dumps(plain(out), indent=1, sort_keys=True), "sha256": hashlib.sha256(
        json.dumps(plain(out), indent=1, sort_keys=True).encode()).hexdigest(), "language": "json",
        "what": "the controls of 11.6 and the comparison of 11.5"}, reads=[H["statement"]["digest"]])
    rev, _ = REPLAY(rec, REPO, parsers={"lang_m10": L6.parse_identity}, runners={}, checker_now={})
    out["replay"] = rev["payload"]["summary"]
    out["seconds"] = round(__import__("time").time() - t0)
    os.makedirs(fpath("report"), exist_ok=True)
    with open(fpath("report", "phase_c.json"), "w", encoding="utf-8") as f:
        json.dump(plain(out), f, indent=1, ensure_ascii=False, sort_keys=True)
    lines = ["M10 phase C (14 specification, 12.2). Written by m10_driver.py.", "",
             f"Openings: {out['tries']}", f"Phase-A draws re-drawn from H: {sum(r['same'] for r in rows)} of {len(rows)} the same",
             f"H's own claim: refused on {refused} of {len(own)} sets (bound {bound}; rate {rate_n}/{rate_sets})",
             f"Criterion table from H: {json.dumps(table['criteria'])}", f"Replay: {out['replay']}"]
    with open(fpath("report", "phase_c.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"phase C: {len(rec.events)} events; draws re-drawn the same: {sum(r['same'] for r in rows)}/{len(rows)}")
    return 0


def _world_text_of(rec: Record, digest: str) -> str:
    return rec.get(digest)["payload"]["text"]


def _h_table(h_text: str, workers: int, runs: int | None = None) -> dict:
    """11.6: the criterion table of 10.2 with H (kinds renamed) as the right mechanism and its neighbours by the
    same rules, at 22.2's size."""
    import calibrate_m10 as K
    from multiprocessing import Pool
    neigh = K.neighbours(h_text, "H")
    jobs = [("H", h_text, neigh, j) for j in range(runs or K.TABLE_N)]
    with Pool(workers) as pool:
        rows = [r for _w, _j, r in pool.imap_unordered(K._table_run, jobs, chunksize=2) if r is not None]
    m = len(rows)
    cand = ["H"] + [nid for nid, _r, _t in neigh]
    crit = {}
    for c in K.CRITERIA:
        kept = {cid: sum(1 for r in rows if r[cid][c]) for cid in cand}
        wrong = {cid: kept[cid] / m for cid in cand if cid != "H"} if m else {}
        worst = max(wrong, key=lambda k: wrong[k]) if wrong else None
        crit[c] = {"r": kept["H"] / m if m else None, "f": wrong.get(worst, 0.0), "f_neighbour": worst, "kept": kept}
    return {"runs_drawn": m, "neighbours": {nid: r for nid, r, _t in neigh}, "criteria": crit}


def cmd_digests_before_replies() -> int:
    """Section 22.3: the digests of the code written before the first reply is read."""
    out = {"what": "code digests filed before the first reply is read (14 specification, 22.3)",
           "files": code_digests(CODE_FILES_BEFORE_REPLIES)}
    with open(os.path.join(HERE, "code_digests_before_replies.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("wrote code_digests_before_replies.json")
    return 0


def main(argv: list[str]) -> int:
    global FILES
    if "--files" in argv:
        i = argv.index("--files")
        FILES = os.path.abspath(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "phase-a-statements":
        return cmd_phase_a("statements")
    if cmd == "phase-a-cells":
        return cmd_phase_a("cells")
    if cmd == "phase-c":
        return cmd_phase_c(int(argv[argv.index("--workers") + 1]) if "--workers" in argv else 3,
                           int(argv[argv.index("--runs") + 1]) if "--runs" in argv else None,
                           int(argv[argv.index("--rate-sets") + 1]) if "--rate-sets" in argv else 2000)
    if cmd == "digests-before-replies":
        return cmd_digests_before_replies()
    if cmd == "inputs":
        return cmd_inputs()
    if cmd == "digests":
        print(json.dumps(code_digests(CODE_FILES_STEP0), indent=1))
        return 0
    if cmd == "round2":
        return cmd_round2(argv[2])
    if cmd == "sheets":
        return cmd_sheets()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
