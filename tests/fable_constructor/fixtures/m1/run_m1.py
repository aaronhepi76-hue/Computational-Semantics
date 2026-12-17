"""M1: run both compiles, compare every cell and count with the expectations filed first, and write the cell
report (decisions 17 and 18 of 04_m1_fixture_specification.md).

Run from the repository root:
  FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python tests/fable_constructor/fixtures/m1/run_m1.py OUTDIR
"""
from __future__ import annotations

import itertools
import json
import os
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m1_common as C  # noqa: E402
import compile_a  # noqa: E402
import compile_b  # noqa: E402

EXPECTED = C.load_json("expected_m1.json")


def subset_lists(f1: list[str]) -> dict:
    ch = ["W1", "W2", "W3", "W4", "W5"]
    sub = lambda xs: [list(c) for n in range(1, len(xs) + 1) for c in itertools.combinations(xs, n)]  # noqa: E731
    return {"checker": sub(ch), "runner": sub(f1)}


def run_all() -> dict:
    t0 = time.time()
    checker = C.checker_record()
    a = compile_a.run(checker)
    ta = time.time()
    b = compile_b.run(checker)
    tb = time.time()
    f1 = ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]
    return {"checker": checker, "inputs": C.load_json("inputs.json"), "a": a, "b": b,
            "subset_lists": subset_lists(f1),
            "seconds": {"a": round(ta - t0, 1), "b": round(tb - ta, 1), "total": round(tb - t0, 1)}}


# ------------------------------------------------------------------------------------------- comparison

def eqf(x, y) -> bool:
    try:
        return Fraction(str(x)) == Fraction(str(y))
    except (ValueError, ZeroDivisionError):
        return str(x) == str(y)


def compare(R: dict) -> list[dict]:
    E = EXPECTED
    out: list[dict] = []

    def chk(clause, name, ok, got=None, want=None):
        out.append({"clause": clause, "name": name, "ok": bool(ok), "got": got, "want": want})

    # checker record
    ck, ek = R["checker"], E["checker"]
    chk("checker", "commit of src/fable_harness", ck["commit"] == ek["commit"], ck["commit"], ek["commit"])
    chk("checker", "tree clean for src/fable_harness", ck["tree_clean"] is True, ck["tree_clean"], True)
    for k, v in ek["versions"].items():
        chk("checker", f"version {k}", ck["versions"].get(k) == v, ck["versions"].get(k), v)

    # (a)
    A, EA = R["a"], E["a"]
    for mode in ("strengthened_v1", "strengthened_v2"):
        compiled = sorted({c["world"] for k, c in A["compile"].items() if k.startswith(mode + "/")})
        chk("a", f"{mode}: compiled worlds", compiled == EA["compiled"], compiled, EA["compiled"])
    for w, why in EA["not_compiled"].items():
        chk("a", f"not compiled: {w}", w in A["not_compiled"], A["not_compiled"].get(w), why)
    for key, want in EA["strengthened_v1"].items():
        c = A["compile"].get(f"strengthened_v1/{key}") or {}
        chk("a", f"v1 {key} status", c.get("status") == want["status"], c.get("status"), want["status"])
        if "pair" in want:
            ce = c.get("counterexample") or {}
            p0 = (ce.get("y") or {}).get(key.split("/")[0] + "_p0")
            chk("a", f"v1 {key} decided at {want['pair']}, witness frequency {want['witness_frequency']}",
                ce.get("pair") == want["pair"] and p0 is not None and eqf(p0, want["witness_frequency"]),
                (ce.get("pair"), p0), (want["pair"], want["witness_frequency"]))
    v2 = {k: c for k, c in A["compile"].items() if k.startswith("strengthened_v2/")}
    w2 = EA["strengthened_v2"]
    chk("a", "v2: number of cells", len(v2) == w2["cells"], len(v2), w2["cells"])
    for k, c in sorted(v2.items()):
        got = (c.get("status"), (c.get("conjunct_status") or {}).get("NonCircular"), c.get("nc_failed_clause"))
        chk("a", f"{k}: refuted, NonCircular false, NC-1 (from the details)",
            got == (w2["status"], w2["NonCircular"], w2["nc_failed_clause"]), got,
            (w2["status"], w2["NonCircular"], w2["nc_failed_clause"]))
    for mode in ("strengthened_v1", "strengthened_v2"):
        n = sum(1 for k, c in A["compile"].items() if k.startswith(mode + "/") and (c.get("r1") or {}).get("value") is True)
        chk("a", f"{mode}: r1 count", n == EA["r1_count"][mode], n, EA["r1_count"][mode])
    # runner part A
    RA = A["runner_A"]
    for claim in ("G/follows", "O/follows", "G/fades-without-copying"):
        for w, want in EA["runner_A"][claim].items():
            c = RA.get(f"{claim}/{w}") or {}
            if isinstance(want, list):
                got = (c.get("verdict"), c.get("failures"), c.get("checks"))
                chk("a", f"runner A {claim} {w}", got == ("fails", want[0], want[1]), got, ("fails", *want))
            else:
                chk("a", f"runner A {claim} {w}", c.get("verdict") == want, c.get("verdict"), want)
    ko = sorted({c["verdict"] for k, c in RA.items() if k.startswith("G/knowledge-of/")})
    chk("a", "runner A G/knowledge-of verdicts", set(ko) <= set(EA["runner_A"]["G/knowledge-of"]["verdicts_in"]) and "read" in ko,
        ko, EA["runner_A"]["G/knowledge-of"]["verdicts_in"])
    w3, ew3 = A["W3_run"], EA["W3_run"]
    lo, hi = ew3["last_mean_survival_within"]
    ok = (abs(w3["first_mean_survival"] - ew3["first_mean_survival"]) < 1e-9 and lo <= w3["last_mean_survival"] <= hi
          and w3["end"]["D"] >= ew3["end_D_at_least"])
    chk("a", "W3: D fixes while mean survival falls from 0.995 to 0.5", ok,
        (w3["first_mean_survival"], w3["last_mean_survival"], w3["end"]["D"]), ew3)
    RB = A["runner_B"]
    for acc, ws in EA["runner_B"].items():
        if acc.startswith("_"):
            continue
        for w, want in ws.items():
            c = RB.get(f"{acc}/{w}") or {}
            if isinstance(want, list):
                got = (c.get("verdict"), c.get("failures"), c.get("checks"))
                chk("a", f"runner B {acc} {w}", got == ("fails", want[0], want[1]), got, ("fails", *want))
            else:
                chk("a", f"runner B {acc} {w}", c.get("verdict") == want, c.get("verdict"), want)
    rf, er = A["refused"], EA["refusals"]
    chk("a", "refused blocks", sorted(rf) == er["refused_blocks"], sorted(rf), er["refused_blocks"])
    for blk in ("T1", "Xb"):
        got = [r["line_no"] for r in rf.get(blk, [])]
        chk("a", f"refusal lines {blk}", got == er[blk], got, er[blk])
    for blk in ("W7", "M"):
        chk("a", f"refusals of {blk}", len(rf.get(blk, [])) == er[blk], len(rf.get(blk, [])), er[blk])

    # (b)
    B, EB = R["b"], E["b"]
    cells = B["cells"]
    idx = {(c["run"], c["bound"], c["variant"], c["world"]): c for c in cells}
    configs = [f"{r}/{b}" for r in compile_b.RUNS for b in compile_b.BOUNDS]
    chk("b", "configurations", configs == EB["configurations"], configs, EB["configurations"])
    others = [v for v in EB["variants"] if v not in ("G", "O_anch")]
    for conf in configs:
        run, bound = conf.split("/")
        cs_ = [c for c in cells if c["run"] == run and c["bound"] == bound]
        chk("b", f"{conf}: cells", len(cs_) == EB["cells_per_configuration"], len(cs_), EB["cells_per_configuration"])
        tos = [c for c in cs_ if c.get("status") == "timeout"]
        chk("b", f"{conf}: timeouts", len(tos) == EB["timeouts"], len(tos), EB["timeouts"])
        chk("b", f"{conf}: every timeout re-run once", all("rerun" in c for c in tos), len(tos), "all re-run")
        errs = [(c["variant"], c["world"], c.get("error")) for c in cs_ if c.get("status") == "error"]
        chk("b", f"{conf}: no error", not errs, errs, [])
        g = lambda v, w: idx.get((run, bound, v, w)) or {}  # noqa: E731
        if run in EB["with_assignment_or_v1"]["_applies_to"]:
            ew = EB["with_assignment_or_v1"]
            for w in ew["G"]["certified"]:
                chk("b", f"{conf}: G certified {w}", g("G", w).get("status") == "certified", g("G", w).get("status"), "certified")
            for w in ew["O_anch"]["certified"]:
                chk("b", f"{conf}: O_anch certified {w}", g("O_anch", w).get("status") == "certified", g("O_anch", w).get("status"), "certified")
            for w in ew["O_anch"]["refuted_at_own_edit"]:
                c = g("O_anch", w)
                ce = c.get("counterexample") or {}
                chk("b", f"{conf}: O_anch refuted {w} at its own edit", c.get("status") == "refuted" and ce.get("pair") == "e" + w,
                    (c.get("status"), ce.get("pair")), ("refuted", "e" + w))
                y = ce.get("y") or {}
                want = ew["O_anch"]["witness_model_side"]
                chk("b", f"{conf}: O_anch {w} model-side witness", all(k in y and eqf(y[k], v) for k, v in want.items()),
                    {k: y.get(k) for k in want}, want)
            for v in others:
                for w in ew["other_seven"]["refuted_at_identity_pair"]:
                    c = g(v, w)
                    ce = c.get("counterexample") or {}
                    chk("b", f"{conf}: {v} refuted {w} at the identity pair", c.get("status") == "refuted" and ce.get("pair") == "id",
                        (c.get("status"), ce.get("pair")), ("refuted", "id"))
            for v in ["O_anch"] + others:
                cs = g(v, "W2").get("conjunct_status") or {}
                want = ew["every_O_variant_in_W2"]
                chk("b", f"{conf}: {v} W2 NonVacuous and NonCircular false",
                    (cs.get("NonVacuous"), cs.get("NonCircular")) == (want["NonVacuous"], want["NonCircular"]),
                    (cs.get("NonVacuous"), cs.get("NonCircular")), (want["NonVacuous"], want["NonCircular"]))
            n_c = sum(1 for c in cs_ if c.get("status") == "certified")
            n_r = sum(1 for c in cs_ if c.get("status") == "refuted")
            chk("b", f"{conf}: counts", (n_c, n_r) == (ew["counts"]["certified"], ew["counts"]["refuted"]), (n_c, n_r),
                (ew["counts"]["certified"], ew["counts"]["refuted"]))
            bad = [(c["variant"], c["world"]) for c in cs_
                   if ((c.get("conjunct_status") or {}).get("F1") == "false") != (c.get("status") == "refuted")]
            chk("b", f"{conf}: F1 false exactly where refuted", not bad, bad, [])
        else:
            eu = EB["unassigned"]
            for c in cs_:
                got = (c.get("status"), (c.get("conjunct_status") or {}).get("NonCircular"), c.get("nc_failed_clause"))
                chk("b", f"{conf}: {c['variant']} {c['world']} refuted, NonCircular false, NC-1", got ==
                    (eu["status"], eu["NonCircular"], eu["nc_failed_clause"]), got, (eu["status"], eu["NonCircular"], eu["nc_failed_clause"]))
                ref = idx.get((eu["F1_conjunct_as_in"], bound, c["variant"], c["world"])) or {}
                f_got = (c.get("conjunct_status") or {}).get("F1")
                f_want = (ref.get("conjunct_status") or {}).get("F1")
                chk("b", f"{conf}: {c['variant']} {c['world']} F1 as in v1", f_got == f_want, f_got, f_want)
        # readings
        er = EB["readings"]
        asked = [c for c in cs_ if (c.get("r1") or {}).get("value") is not None]
        chk("b", f"{conf}: readings asked", len(asked) == er["asked"], len(asked), er["asked"])
        for r in ("r1", "r2", "r3"):
            n = sum(1 for c in cs_ if (c.get(r) or {}).get("value") is True)
            chk("b", f"{conf}: {r} count", n == er[r], n, er[r])
        und = [(c["variant"], c["world"], r) for c in cs_ for r in ("r2", "r3")
               if (c.get("r1") or {}).get("value") is not None and (c.get(r) or {}).get("value") is None]
        chk("b", f"{conf}: no reading undecided", not und, und, [])
        r2c = sorted(f"{c['variant']}/{c['world']}" for c in cs_ if (c.get("r2") or {}).get("value") is True)
        chk("b", f"{conf}: r2 cells", r2c == sorted(er["r2_cells"]), r2c, er["r2_cells"])
        r3w = sorted({c["world"] for c in cs_ if (c.get("r3") or {}).get("value") is True})
        chk("b", f"{conf}: r3 worlds", r3w == sorted(er["r3_worlds"]), r3w, er["r3_worlds"])
        # at-state
        ea = EB["at_state"]
        ats = [a for a in B["at_state"] if a["run"] == run and a["bound"] == bound]
        chk("b", f"{conf}: at-state status refuted everywhere", all(a.get("status") == "refuted" for a in ats),
            sorted({a.get("status") for a in ats}), ea["status"])
        for a in ats:
            f1 = (a.get("conjunct_status") or {}).get("F1")
            if a["variant"] == "G":
                chk("b", f"{conf}: at-state G {a['world']} F1 true", f1 == "true", f1, "true")
            else:
                want = "false" if a["world"] in ea["every_O_variant"]["F1_false_in"] else "true"
                chk("b", f"{conf}: at-state {a['variant']} {a['world']} F1 {want}", f1 == want, f1, want)
                if want == "false":
                    ce = a.get("counterexample") or {}
                    p1 = (ce.get("z") or {}).get("p1")
                    wp1 = ea["every_O_variant"]["target_side_p1"][a["world"]]
                    chk("b", f"{conf}: at-state {a['variant']} {a['world']} forward, target-side p1 {wp1}",
                        ce.get("direction") == "forward" and p1 is not None and eqf(p1, wp1), (ce.get("direction"), p1),
                        ("forward", wp1))
        # agreement with the runner's one-generation verdicts for O on part A
        RA = A["runner_A"]
        for w in ea["agrees_with_runner_part_A_on"]:
            runner_out = (RA.get(f"O/follows/{w}") or {}).get("verdict") == "fails"
            o_false = [(a.get("conjunct_status") or {}).get("F1") == "false" for a in ats if a["variant"] != "G" and a["world"] == w]
            chk("b", f"{conf}: at-state agrees with the runner on {w}", all(x == runner_out for x in o_false) and o_false,
                (runner_out, o_false), "all O variants' F1 false iff O fails on the runner")
    # positivity changes nothing
    for run in compile_b.RUNS:
        diff_v, diff_w = [], []
        for v in EB["variants"]:
            for w in EB["jobs"]:
                p, n = idx.get((run, "pos", v, w)) or {}, idx.get((run, "nopos", v, w)) or {}
                if p.get("status") != n.get("status"):
                    diff_v.append((v, w, p.get("status"), n.get("status")))
                cp, cn = p.get("counterexample") or {}, n.get("counterexample") or {}
                if (cp.get("pair"), cp.get("y"), cp.get("z")) != (cn.get("pair"), cn.get("y"), cn.get("z")):
                    diff_w.append((v, w))
        chk("b", f"{run}: positivity changes no verdict", not diff_v, diff_v, [])
        want_w = sorted((v, w) for v in EB["positivity_changes_nothing"]["witnesses_differ_for"] for w in EB["jobs"])
        chk("b", f"{run}: positivity changes the witness of exactly the filed variants, in every job",
            sorted(diff_w) == want_w, sorted(diff_w), want_w)
    # subset lists
    sl = R["subset_lists"]
    chk("lists", "subset lists", (len(sl["checker"]), len(sl["runner"])) == (E["subset_lists"]["checker"], E["subset_lists"]["runner"]),
        (len(sl["checker"]), len(sl["runner"])), (E["subset_lists"]["checker"], E["subset_lists"]["runner"]))
    return out


# ------------------------------------------------------------------------------------------- report

def short(ce: dict | None) -> str:
    if not ce:
        return "-"
    if ce.get("kind") != "F1Counterexample":
        return ce.get("kind", "?")
    return f"{ce.get('pair')} {ce.get('direction')} y={ce.get('y')} z={ce.get('z')}"


def rv(c: dict, r: str) -> str:
    v = (c.get(r) or {}).get("value")
    return "-" if v is None else ("T" if v else "F")


def write_report(R: dict, checks: list[dict], outdir: str) -> None:
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "m1_cells.json"), "w") as f:
        json.dump({**R, "checks": checks}, f, indent=1, default=str)
    L = []
    ck = R["checker"]
    L.append(f"checker: src/fable_harness at {ck['commit']} (tree clean: {ck['tree_clean']}); versions {ck['versions']}")
    L.append(f"seconds: {R['seconds']}")
    L.append("")
    L.append("== (a) X008's compile, one target per world")
    for k, c in R["a"]["compile"].items():
        cs = c.get("conjunct_status") or {}
        L.append(f"  {k:24s} {c.get('status'):9s} F1={cs.get('F1')} NV={cs.get('NonVacuous')} NC={cs.get('NonCircular')} "
                 f"nc={c.get('nc_failed_clause')} ce={short(c.get('counterexample'))} r1={rv(c, 'r1')} "
                 f"no_receipt={c['origin']['no_receipt']}")
    L.append(f"  not compiled: {R['a']['not_compiled']}")
    L.append("== (a) runner, part A")
    for k, c in R["a"]["runner_A"].items():
        L.append(f"  {k:34s} {c['verdict']:15s} {c.get('failures', '')}/{c.get('checks', '')}  no_receipt={c['origin']['no_receipt']}")
    L.append(f"  W3 run: {R['a']['W3_run']}")
    L.append("== (a) runner, part B")
    for k, c in R["a"]["runner_B"].items():
        L.append(f"  {k:10s} {c['verdict']:15s} {c.get('failures')}/{c.get('checks')}")
    L.append("== (a) refusals")
    for k, v in R["a"]["refused"].items():
        L.append(f"  {k}: {[(x['line_no'], x['reason'][:70]) for x in v]}")
    L.append("")
    L.append("== (b) one target, one question per world; r1 r2 r3: T true, F false, - not asked")
    for c in R["b"]["cells"]:
        cs = c.get("conjunct_status") or {}
        rr = f" rerun={c['rerun'].get('status')}" if "rerun" in c else ""
        L.append(f"  {c['run']:27s} {c['bound']:5s} {c['variant']:6s} {c['world']:3s} {c.get('status'):9s}{rr} "
                 f"F1={cs.get('F1')} NV={cs.get('NonVacuous')} NC={cs.get('NonCircular')} nc={c.get('nc_failed_clause')} "
                 f"r1={rv(c, 'r1')} r2={rv(c, 'r2')} r3={rv(c, 'r3')} ce={short(c.get('counterexample'))}")
    L.append("== (b) at-state calls (rebased form): F1 and witness")
    for a in R["b"]["at_state"]:
        cs = a.get("conjunct_status") or {}
        L.append(f"  {a['run']:27s} {a['bound']:5s} {a['variant']:6s} {a['world']:3s} {a.get('status'):9s} F1={cs.get('F1')} "
                 f"witness_at_state={a['witness_at_state']} ce={short(a.get('counterexample'))}")
    L.append("")
    L.append("== world-state counts beside the evidence file's values (reported, not asserted against the evidence)")
    ev = EXPECTED["b"]["evidence_values"]
    for conf in EXPECTED["b"]["configurations"]:
        run, bound = conf.split("/")
        cs_ = [c for c in R["b"]["cells"] if c["run"] == run and c["bound"] == bound]
        counts = {r: sum(1 for c in cs_ if (c.get(r) or {}).get("value") is True) for r in ("r1", "r2", "r3")}
        marks = {"r1": "" if counts["r1"] <= 7 else "  DIFFERS", "r2": "" if counts["r2"] == 4 else "  DIFFERS",
                 "r3": "" if counts["r3"] == 32 else "  DIFFERS"}
        L.append(f"  {conf}: r1 {counts['r1']} (evidence: {ev['r1']}){marks['r1']}")
        L.append(f"  {' ' * len(conf)}  r2 {counts['r2']} (evidence: {ev['r2']}){marks['r2']}")
        L.append(f"  {' ' * len(conf)}  r3 {counts['r3']} (evidence: {ev['r3']}){marks['r3']}")
    L.append("")
    fails = [c for c in checks if not c["ok"]]
    L.append(f"== comparison with expected_m1.json: {len(checks) - len(fails)} of {len(checks)} as expected")
    for c in fails:
        L.append(f"  DIFFERS [{c['clause']}] {c['name']}: got {c['got']}, expected {c['want']}")
    with open(os.path.join(outdir, "m1_report.txt"), "w") as f:
        f.write("\n".join(L) + "\n")


def main(outdir: str) -> tuple[dict, list[dict]]:
    R = run_all()
    checks = compare(R)
    write_report(R, checks, outdir)
    return R, checks


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(C.HERE, "report")
    R, checks = main(out)
    fails = [c for c in checks if not c["ok"]]
    print(f"{len(checks) - len(fails)} of {len(checks)} as expected; {R['seconds']}")
    for c in fails:
        print(f"DIFFERS [{c['clause']}] {c['name']}: got {c['got']}, expected {c['want']}")
