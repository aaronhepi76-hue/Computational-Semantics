"""The case of M5 of the constructor bridge (semantics/spec/06_constructor_bridge/08_m5_retention_specification.md,
"the M5 specification"): obtains the records (decision 2), files the pair families (decision 4), names the
configurations, the runner sources, the subset lists and the pairing of section 6, and calls
src/fable_constructor/retention.py. Everything here is read from the records, never from a driver's context, so a
log named by M5_M1_RECORD or M5_M4_RECORD is read the same way as one built here.

Writer: the M5 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(FIX, "..", "..", ".."))
for p in (os.path.join(FIX, "m4"), os.path.join(FIX, "m3"), os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

from fable_constructor import derive, retention as R  # noqa: E402
from fable_constructor.cells import checker_provenance  # noqa: E402
from fable_constructor.record import Record, RecordError, input_payload  # noqa: E402

F1 = ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]
X9 = ["E0", "L0", "L001", "L01", "L05", "H0", "H001", "H01", "H05", "N"]
J = ["W1", "W2", "W3", "W4", "W5"]
PROBES = ["Wc", "Wt"]
BASE = "W0"
PAIR_WRITER = {"name": "the M5 driver (milestones, M5, Families)", "as": "script"}
SOURCES = {          # decision 4's table: accounts in the order of their source, worlds, record, filed list
    "part A": {"accounts": ["G", "O"], "worlds": F1, "record": "m1", "list": "M1 runner_lists", "part": "A"},
    "part B": {"accounts": ["Gb", "Ob", "Cb"], "worlds": F1, "record": "m1", "list": "M1 runner_lists", "part": "B"},
    "M4 two loci": {"accounts": ["Gm", "Gl", "Gh", "Gr"], "worlds": X9, "record": "m4", "list": "X9 subsets"},
    "M4 span": {"accounts": ["Gl5", "Gh5", "Gl20", "Gh20"], "worlds": X9, "record": "m4", "list": "X9 subsets"},
    "M4 one locus": {"accounts": ["Gc", "Gcm"], "worlds": F1, "record": "m4", "list": "M1 runner_lists"},
}
EXPECTED_M1 = os.path.join(FIX, "m1", "expected_m1.json")
EXPECTED_M5 = os.path.join(HERE, "expected_m5.json")
STATED = os.path.join(HERE, "stated_marks.json")


def lists() -> dict:
    """Decision 6: the filed subset lists."""
    m1 = json.load(open(EXPECTED_M1))["subset_lists"]
    x9 = json.load(open(EXPECTED_M5))["x9_subsets"]
    assert x9 == [list(c) for r in range(1, len(X9) + 1) for c in combinations(X9, r)], "the filed X9 list is not 6's"
    return {"checker": m1["checker_lists"], "M1 runner_lists": m1["runner_lists"], "X9 subsets": x9}


# ------------------------------------------------------------------------------------------------ records (decision 2)

def head(rec: Record) -> dict:
    e = rec.events[-1]
    return {"seq": e["seq"], "digest": e["digest"]}


def obtain(env: str, tmpdir: str, name: str, build) -> dict:
    """A log named by `env` is copied (log and head) into `tmpdir` and the copy loaded; else one is built there."""
    named = os.environ.get(env)
    path = os.path.join(tmpdir, name + ".jsonl")
    if named and os.path.exists(named):
        shutil.copyfile(named, path)
        shutil.copyfile(named + ".head", path + ".head")
        rec = Record.load(path)
        return {"rec": rec, "path": path, "copied_from": named, "as_read": head(rec)}
    rec = build(path)
    return {"rec": rec, "path": path, "copied_from": None, "as_read": head(rec)}


def build_m1(path: str) -> Record:
    import m3_driver
    return m3_driver.build_m1_record(path)["rec"]


def build_m4(path: str) -> Record:
    import m4_driver
    return m4_driver.build_record(path)["rec"]


def checker_differences(rec: Record) -> list[str]:
    """Decision 2: the running checker's provenance against the cells'."""
    now = checker_provenance(REPO)
    seen = {json.dumps(c["payload"]["checker"], sort_keys=True) for c in rec.of_kind("check")}
    out = []
    for s in seen:
        c = json.loads(s)
        for k in ("commit", "tree_clean", "versions"):
            if c.get(k) != now.get(k):
                out.append(f"{k}: cells {c.get(k)}, running {now.get(k)}")
    return sorted(set(out))


# ------------------------------------------------------------------------------------------------ families (decision 4)

def file_pair_families(rec: Record) -> dict:
    """V9 as M3 filed it, and the eight pair families filed here, each listing G's and O_x's variant inputs."""
    v9 = rec.inputs("family")[0]
    members = [m["name"] for m in v9["payload"]["value"]["members"]]
    var = {m["name"]: m["event"] for m in v9["payload"]["value"]["members"]}
    fams = {"V9": {"input": v9["digest"], "seq": v9["seq"], "members": members}}
    for o in members[1:]:
        e = rec.append("input", PAIR_WRITER,
                       input_payload("family", {"members": [{"name": "G", "event": var["G"]}, {"name": o, "event": var[o]}]}),
                       reads=[var["G"], var[o]])
        fams["G+" + o] = {"input": e["digest"], "seq": e["seq"]}
    for name, f in fams.items():          # the members the relation is computed for, read back from the event
        ev = rec.get(f["input"])
        assert ev["kind"] == "input" and ev["payload"]["role"] == "family", name
        f["members"] = [m["name"] for m in ev["payload"]["value"]["members"]]
    return fams


# ------------------------------------------------------------------------------------------------ worlds

class Worlds:
    """Admission and conjecture marks per world id, read once (derive.world_status) from the statements given."""

    def __init__(self, rec: Record, statements: dict[str, str]):
        self.st = {w: derive.world_status(rec, cd) for w, cd in statements.items()}

    def of(self, ws: list[str]) -> dict:
        return {"unadmitted": [w for w in ws if not self.st[w]["admitted"]],
                "conjecture": [w for w in ws if self.st[w]["conjecture"]]}


def job_family_statements(rec: Record) -> dict[str, str]:
    fam = R.first_job_family(rec)["payload"]["value"]
    out = {BASE: rec.get(fam["base"])["payload"]["content_digest"]}
    for w in fam["worlds"]:
        out[w["id"]] = rec.get(w["statement"])["payload"]["content_digest"]
    return out


def runner_world_statements(rec: Record, cells: list[dict]) -> dict[str, str]:
    out: dict[str, str] = {}
    for c in cells:
        w = c["payload"]["world"]
        st = [e for e in derive.reads_of(rec, c, "statement") if e["payload"].get("id") == w]
        assert len(st) == 1, f"runner cell {c['seq']} reads {len(st)} statements of {w}"
        cd = st[0]["payload"]["content_digest"]
        assert out.setdefault(w, cd) == cd, f"two statements of {w} among the runner cells"
    return out


# ------------------------------------------------------------------------------------------------ stated marks (19)

def stated() -> list[dict]:
    return json.load(open(STATED))["marks"]


def mark_checker(cells: list[dict], configuration: str) -> None:
    for m in stated():
        if m["side"] != "checker" or (m["configurations"] != "all" and configuration not in m["configurations"]):
            continue
        for c in cells:
            if c["variant"] in m["variants"] and c["job"] in m["jobs"]:
                c["marks"] = list(c["marks"]) + ["stated:" + m["id"]]


def mark_runner(source: str, cells: list[dict]) -> None:
    for m in stated():
        if m["side"] != "runner" or m["source"] != source:
            continue
        for c in cells:
            if c["account"] == m["account"] and c["world"] in m["worlds"]:
                c["marks"] = {t: list(v) + ["stated:" + m["id"]] for t, v in c["marks"].items()}


# ------------------------------------------------------------------------------------------------ the run

def run(tmpdir: str) -> dict:
    L = lists()
    m1 = obtain("M5_M1_RECORD", tmpdir, "m1_record", build_m1)
    m4 = obtain("M5_M4_RECORD", tmpdir, "m4_record", build_m4)
    rec1, rec4 = m1["rec"], m4["rec"]
    diffs = checker_differences(rec1) if m1["copied_from"] else []

    families = file_pair_families(rec1)
    v9 = families["V9"]
    jsets = R.one_target_job_sets(rec1)
    worlds1 = Worlds(rec1, job_family_statements(rec1))
    checker: dict = {}
    first_check_seq = None
    for js in jsets:
        cells, meta = R.checker_cells_of_job_set(rec1, js["digest"], v9["input"])
        seqs = [rec1.get(c["event"])["seq"] for c in cells]
        first_check_seq = min(seqs) if first_check_seq is None else min(first_check_seq, min(seqs))
        conf = meta.pop("configuration")
        mark_checker(cells, conf)
        fams = {}
        for name, f in families.items():
            if name == "V9":
                tab = cells
            else:
                R.checker_table(cells, v9["members"], J, PROBES)          # V9's table complete before restricting
                tab = R.restrict(cells, f["members"])
            fams[name] = R.checker_relation(tab, f["members"], J, L["checker"], PROBES,
                                            lambda F: worlds1.of([BASE] + list(F)))
        checker[conf] = {**meta, "families": fams}
    for f in families.values():
        f["fixed_before_checks"] = f["seq"] < first_check_seq

    refused = []
    a_checks = [c for c in rec1.of_kind("check") if derive.job_set_of(rec1, c)["payload"]["form"] == "compile_down"]
    try:
        R.checker_cells_of(rec1, a_checks)
        refused.append({"what": "compile (a)", "code": None, "checks": len(a_checks)})
    except RecordError as e:
        refused.append({"what": "compile (a)", "code": e.code, "checks": len(a_checks)})

    runner = {}
    for src, s in SOURCES.items():
        rec = rec1 if s["record"] == "m1" else rec4
        evs = [e for e in rec.of_kind("runner_cell") if e["payload"]["account"] in s["accounts"]
               and ("part" not in s or e["payload"].get("part") == s["part"])]
        cells = R.runner_cells_of(rec, evs)
        mark_runner(src, cells)
        w = Worlds(rec, runner_world_statements(rec, evs))
        rel = R.runner_relation(cells, s["accounts"], s["worlds"], L[s["list"]], w.of)
        runner[src] = {"accounts": rel.pop("accounts"), "worlds": rel.pop("worlds"), "list": s["list"], **rel}

    sbs = []
    for conf in checker:
        for fam in families:
            sbs += R.side_by_side(conf, fam, L["checker"], {"part A": L["M1 runner_lists"], "part B": L["M1 runner_lists"]},
                                  BASE, F1)
    derived_from = {"m1_record": {"as_read": m1["as_read"], "after_m5": head(rec1), "copied_from": m1["copied_from"]},
                    "m4_record": {"as_read": m4["as_read"], "after_m5": head(rec4), "copied_from": m4["copied_from"]}}
    rep = R.report(derived_from, families, checker, runner, sbs, refused)
    return {"report": rep, "checker_differences": diffs, "m1": m1, "m4": m4, "lists": L,
            "target_digests": sorted({c["target_content_digest"] for c in checker.values()})}


__all__ = ["run", "lists", "SOURCES", "F1", "X9", "J", "PROBES", "BASE"]
