"""M10's driver (14 specification, sections 2, 12 and 13).

    m10_driver.py inputs                 write inputs_m10.json: every value of section 13 with its role and writer
    m10_driver.py digests                print the sha256 of every file of the `code` row (section 13)
    m10_driver.py round2 <arm><n>        write messages/round2_p<arm><n>.txt (5.4) from requests/p<arm><n>.json and
                                         the drawn R2 sets
    m10_driver.py sheets                 write readers/sheets/ and readers/units/ for every reply on file (6.1, 6.3)

The phase commands (phase-a-statements, phase-a-cells, phase-c) are added before any reply is read (section 22 of
the specification), and their file's digest is filed then.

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
    req = json.load(open(os.path.join(HERE, "requests", f"p{tag}.json"), encoding="utf-8"))
    drawn = {}
    for s in req["sets"]:
        p = os.path.join(HERE, "draws", f"{s['set']}.json")
        drawn[s["set"]] = os.path.exists(p) and "record" in json.load(open(p))
    arm, n = ("o", tag[1:]) if tag.startswith("o") else ("", tag)
    records = open(os.path.join(HERE, "records", f"R2_{arm}{n}.txt"), encoding="utf-8").read()
    os.makedirs(os.path.join(HERE, "messages"), exist_ok=True)
    with open(os.path.join(HERE, "messages", f"round2_p{tag}.txt"), "w", encoding="utf-8") as f:
        f.write(round2_text(req, drawn, records))
    print("wrote", f"messages/round2_p{tag}.txt")
    return 0


def reader_sheet(tag: str, r: int) -> str:
    """6.1: the reader sheet of proposer <tag>'s round-r reply; for round 2 the round-1 reply is the earlier message."""
    kinds = json.load(open(os.path.join(HERE, "records", "kinds.json")))["kinds"]
    reply = open(os.path.join(HERE, "replies", f"p{tag}_r{r}.txt"), encoding="utf-8").read()
    name = "reader_r1.txt" if r == 1 else "reader_r2.txt"
    t = open(os.path.join(HERE, "sheets", name), encoding="utf-8").read()
    t = t.replace("{kinds}", ", ".join(kinds))
    if r == 2:
        earlier = open(os.path.join(HERE, "replies", f"p{tag}_r1.txt"), encoding="utf-8").read()
        t = t.replace("{earlier}", earlier)
    return t.replace("{text}", reply)


def replies_on_file() -> list[tuple[str, int]]:
    out = []
    d = os.path.join(HERE, "replies")
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.startswith("p") and f.endswith(".txt") and "_r" in f:
            tag, r = f[1:-4].split("_r")
            out.append((tag, int(r)))
    return out


def cmd_sheets() -> int:
    import units_m10 as U
    os.makedirs(os.path.join(HERE, "readers", "sheets"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "readers", "units"), exist_ok=True)
    for tag, r in replies_on_file():
        with open(os.path.join(HERE, "readers", "sheets", f"p{tag}_r{r}.txt"), "w", encoding="utf-8") as f:
            f.write(reader_sheet(tag, r))
        reply = open(os.path.join(HERE, "replies", f"p{tag}_r{r}.txt"), encoding="utf-8").read()
        us = {"reply": U.units(reply, "U")}
        if r == 2:
            us["earlier"] = U.units(open(os.path.join(HERE, "replies", f"p{tag}_r1.txt"), encoding="utf-8").read(), "E")
        with open(os.path.join(HERE, "readers", "units", f"p{tag}_r{r}.json"), "w", encoding="utf-8") as f:
            json.dump(us, f, indent=1, ensure_ascii=False)
        print("wrote", f"readers/sheets/p{tag}_r{r}.txt")
    return 0


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else ""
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
