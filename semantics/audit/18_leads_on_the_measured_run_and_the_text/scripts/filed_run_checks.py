"""Audit 18: what the filed run of M10 holds, recomputed from its record and reports, for leads 3, 7, 8, 11, 14, 15,
20, 25, 47, 49, 53, 54, 55, 56, 57, 58, 62 to 66.

Run from the repository root:  PYTHONPATH=src python3 semantics/audit/18_leads_on_the_measured_run_and_the_text/scripts/filed_run_checks.py

It reads tests/fable_constructor/fixtures/m10/ (record/phase_a.log, report/*.json, readers/, replies/, rerun/) and
writes nothing. It takes about a minute (the record is 25 MB). LLM-assisted; 2026-12-18.
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter
from fractions import Fraction

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
FIX = os.path.join(REPO, "tests", "fable_constructor", "fixtures")
M10 = os.path.join(FIX, "m10")
for p in (M10, os.path.join(FIX, "m9"), os.path.join(FIX, "m8"), os.path.join(FIX, "m6"), os.path.join(FIX, "m2"),
          os.path.join(REPO, "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

import fill_m10 as Fm  # noqa: E402
import lang_m10 as L6  # noqa: E402
import parts_m10 as P  # noqa: E402
import units_m10 as U  # noqa: E402
from fable_constructor import retention as RET  # noqa: E402

events = [json.loads(line) for line in open(os.path.join(M10, "record", "phase_a.log"), encoding="utf-8")]
by_digest = {e["digest"]: e for e in events}
A = json.load(open(os.path.join(M10, "report", "phase_a.json"), encoding="utf-8"))
ST = json.load(open(os.path.join(M10, "report", "phase_a_statements.json"), encoding="utf-8"))

# ------------------------------------------------------------------------------------------------ lead 3
print("== lead 3: designs on file with none of the three sections")
designs = [e["payload"]["value"] for e in events if e["kind"] == "input" and e["payload"]["role"] == "draw_design"]
empty = [d for d in designs if not any(k in (d.get("design", d)) for k in ("broods", "survival", "years"))]
print(f"draw_design inputs: {len(designs)}; with no section: {len(empty)}")

# ------------------------------------------------------------------------------------------------ leads 7, 8
print("\n== leads 7 and 8: number_not_in_words over every filed reader reply")
NUMERAL_FRACTION_PERCENT = re.compile(
    r"\d|%|\b(one|two|three|four|five|six|seven|eight|nine|ten|half|halves|third|thirds|quarter|quarters|fifth|"
    r"fifths|tenth|tenths)\b", re.I)
flag_not_from_words = []
flag_total = 0
suppressed_by_extra_words = []
for name in sorted(os.listdir(os.path.join(M10, "readers"))):
    m = re.fullmatch(r"p(o?\d)_r(\d)_([ab])\.txt", name)
    if not m:
        continue
    tag, r = m.group(1), int(m.group(2))
    reply = open(os.path.join(M10, "replies", f"p{tag}_r{r}.txt"), encoding="utf-8").read()
    earlier = open(os.path.join(M10, "replies", f"p{tag}_r1.txt"), encoding="utf-8").read() if r == 2 else None
    raw = open(os.path.join(M10, "readers", name), encoding="utf-8").read()
    st = U.Q.statements_text(raw)[0]
    rows = U.match_reply(st, U.reply_texts(reply, earlier))
    for rw in rows:
        if rw["number_not_in_words"]:
            flag_total += 1
            for rd in ("any", "single"):
                if not rw["from_words"][rd]:
                    flag_not_from_words.append((name, rw["statement"], rd))
        has_number = bool(re.search(r"\d", rw["statement"].split(None, 1)[-1]))
        if has_number and rw["quotations"] and rw["from_words"]["any"] and not rw["number_not_in_words"] and \
                not any(NUMERAL_FRACTION_PERCENT.search(f["quotation"]) for f in rw["quotations"]):
            suppressed_by_extra_words.append((name, rw["statement"], [f["quotation"] for f in rw["quotations"]]))
print(f"rows flagged number_not_in_words: {flag_total}")
print(f"flagged rows that do not come from words (reading named): {len(flag_not_from_words)}")
for x in flag_not_from_words:
    print("   ", x)
print(f"rows from words with a number, not flagged only because a quotation holds none/all/every/no/twice/double: "
      f"{len(suppressed_by_extra_words)}")
for x in suppressed_by_extra_words:
    print("   ", x[0], "|", x[1], "|", x[2])
filed = ST["statements"]["number_not_in_words"]
print("filed number_not_in_words (phase_a_statements.json):", sum(len(v) for v in filed.values()), "lines in",
      len(filed), "worlds")

# ------------------------------------------------------------------------------------------------ lead 11
print("\n== lead 11: fills on file where free survival states carry no weight and the target is missed")
r1 = next(e for e in events if e["kind"] == "draw" and e["payload"].get("args", {}).get("set") == "R1")
r1_design = next(by_digest[d] for d in r1["reads"] if by_digest[d]["payload"].get("role") == "draw_design")
r1_design = r1_design["payload"]["value"].get("design", r1_design["payload"]["value"])
hits = []
orig_scale = Fm._scale


def watching(states, fixed, own, weights, target):
    vals, flag = orig_scale(states, fixed, own, weights, target)
    W_ = sum((weights[s] for s in states), Fraction(0))
    w = weights if W_ else {s: Fraction(1) for s in states}
    Wt = sum((w[s] for s in states), Fraction(0))
    got = sum((w[s] * {**fixed, **vals}[s] for s in states), Fraction(0)) / Wt
    if got != target and flag != "not_met":
        hits.append({"states": states, "target": str(target), "got": str(got), "flag": flag})
    return vals, flag


Fm._scale = watching
world_text = {e["payload"]["id"]: e["payload"]["text"] for e in events if e["kind"] == "statement"}
fills = [e for e in events if e["kind"] == "statement" and e["writer"]["name"] == "fill_m10"]
for e in fills:
    pl = e["payload"]
    Fm.fill(world_text[pl["fills"]], set(pl["from_words"]), r1["payload"]["record"], r1_design)
Fm._scale = orig_scale
print(f"fill outputs on file: {len(fills)}; survival scalings that missed their target without not_met: {len(hits)}")

# ------------------------------------------------------------------------------------------------ leads 14, 15, 47
print("\n== leads 14, 15 and 47: M5's relation recomputed from the filed cells, every reading, order and subset")
sub = [e for e in events if e["kind"] == "input" and e["payload"]["role"] == "subsets"
       and e["writer"]["as"] == "script"][-1]["payload"]["value"]
cells_by: dict = {}
for e in events:
    if e["kind"] != "runner_cell":
        continue
    pl = e["payload"]
    rd = "any" if pl["criterion"] == "K1" else pl["reading"]
    cells_by.setdefault(f"{pl['arm']} {pl['criterion']} {rd}", []).append(
        {"account": pl["account"][2:], "world": pl["world"], "claim": pl["claim"], "verdict": pl["verdict"],
         "counts": pl.get("counts"), "marks": {}})
for k, cs in sorted(cells_by.items()):
    arm = k.split()[0]
    accs = list(dict.fromkeys(c["account"] for c in cs))
    rel = RET.runner_relation(cs, accs, sub["sets"][arm], sub["subsets"][arm])
    per_same = rel["readings"]["i"]["per_world"] == rel["readings"]["ii"]["per_world"]
    kept_sets = {(rd, o): [tuple(r["kept"]) for r in rel["readings"][rd]["orders"][o]["rows"]]
                 for rd in ("i", "ii") for o in rel["readings"][rd]["orders"]}
    rows_same = len(set(map(tuple, kept_sets.values()))) == 1
    r1row = next(r for r in rel["readings"]["i"]["orders"]["failure_first"]["rows"] if r["S"] == ["R1"])
    filed_r1 = next(r for r in A["relations"][k]["rows"] if r["S"] == ["R1"])
    line = (f"{k}: states (i) = (ii) in every set: {per_same}; kept sets equal over readings, orders and all "
            f"{len(sub['subsets'][arm])} subsets: {rows_same}; kept on R1 alone {len(r1row['kept'])} "
            f"(filed row {len(filed_r1['kept'])})")
    if k.split()[1] in ("K1", "K3"):
        tset = ("T1", "T2", "T3")
        noY = [a for a in accs if all(
            next(c for c in cs if c["account"] == a and c["world"] == t)["counts"] is not None
            and all(next(c for c in cs if c["account"] == a and c["world"] == t)["counts"][f]["outside"] == 0
                    for f in ("B", "S"))
            and next(c for c in cs if c["account"] == a and c["world"] == t)["counts"]["Y"]["decisive"] == 0
            for t in tset)]
        line += f"; kept on T1-T3 with Y left out (from the cells' B and S counts): {len(noY)}"
        kept = A["relations"][k]["kept"]
        line += f" (kept as filed: {len(kept)})"
    print(line)

# ------------------------------------------------------------------------------------------------ leads 20, 25
print("\n== leads 20 and 25: the survivors' parts")
for arm, per in A["survivors"]["arms"].items():
    for key, v in per.items():
        names = Counter(tuple(sorted(r["parts"])) for r in v["rows"])
        ren = sum(1 for r in v["rows"] for x in r["parts"].values()
                  for res in ([x["shown"]["result"]] if isinstance(x["shown"]["result"], str)
                              else list(x["shown"]["result"].values())) if res == "renaming")
        print(f"{arm} {key}: rows {len(v['rows'])}; part-name sets {dict(names)}; shown 'renaming': {ren}")

# ------------------------------------------------------------------------------------------------ lead 49
print("\n== lead 49: the second agent's report against the filed cells, main arm")
rr = json.load(open(os.path.join(M10, "rerun", "report.json"), encoding="utf-8"))
mine = {f"{k.replace(' ', '|')}|{c['account']}|{c['world']}": c["verdict"] for k, cs in A["cells"].items() for c in cs
        if k.startswith("main")}
d = [k for k, v in mine.items() if rr["cells"].get(k) != v]
kd = [k for k in A["relations"] if k.startswith("main") and rr["kept"].get(k.replace(" ", "|")) != A["relations"][k]["kept"]]
print(f"main-arm cells {len(mine)}, differing {len(d)}; main-arm kept lists {sum(1 for k in A['relations'] if k.startswith('main'))}, "
      f"differing {len(kd)}")

# ------------------------------------------------------------------------------------------------ lead 53
print("\n== lead 53: p2's round-2 reply")
t = open(os.path.join(M10, "replies", "p2_r2.txt"), encoding="utf-8").read()
print("tool calls written as text:", t.count("<invoke "), "| the sentence quoted is in it:",
      "I worked them out by hand, because my quick script's output didn't display" in t)

# ------------------------------------------------------------------------------------------------ leads 54, 55
print("\n== lead 54: the two readers of each reply, mechanism parts (guess 5)")
differ = [(rep, pair) for rep, v in A["beside"]["readers"].items() for pair, parts in v["parts"].items()
          if any(x not in ("itself", "renaming") for x in parts.values())]
pairs = sum(len(v["parts"]) for v in A["beside"]["readers"].values())
with_two = sum(1 for v in A["beside"]["readers"].values() if v["worlds"]["a"] and v["worlds"]["b"])
print(f"replies with worlds from both readers: {with_two}; reader-world pairs: {pairs}; pairs differing in a part: "
      f"{len(differ)}")
print("   (the pairs compared one way: each part of a's world against b's)")
wp = {e["payload"]["id"]: L6.parse(e["payload"]["text"])[0].parsed for e in events if e["kind"] == "statement"
      and e["payload"].get("refiles") and e["payload"]["block_kind"] == "world"}
both_ways = 0
replies_differ_both_ways = 0
for rep, v in A["beside"]["readers"].items():
    a_, b_ = v["worlds"]["a"], v["worlds"]["b"]
    if not a_ or not b_:
        continue
    agree_any = False
    for x in a_:
        for y in b_:
            fwd = P.compare(wp[x], wp[y])["parts"]
            back = P.compare(wp[y], wp[x])["parts"]
            ok = all(z in ("itself", "renaming") for z in list(fwd.values()) + list(back.values()))
            both_ways += 0 if ok else 1
            agree_any = agree_any or ok
    replies_differ_both_ways += 0 if agree_any else 1
print(f"compared both ways: pairs differing in a part {both_ways}; replies whose readers differ by guess 5's rule "
      f"{replies_differ_both_ways}")
print("\n== lead 55: first staters of parts shown to no source (guess 7)")
fs = Counter()
for arm, per in A["survivors"]["arms"].items():
    for key, v in per.items():
        for r in v["rows"]:
            for part, x in r["parts"].items():
                res = x["shown"]["result"]
                vals = [res] if isinstance(res, str) else list(res.values())
                if any(str(y).startswith("shown to no source") for y in vals):
                    fs[x["first_stater"]["stater"]] += 1
print("first staters of rows with a part shown to no source:", dict(fs))

# ------------------------------------------------------------------------------------------------ leads 56 to 58
print("\n== leads 56 to 58: distinct contents, and kept accounts failing a set on file")
cd = {e["payload"]["id"]: e["payload"]["content_digest"] for e in events if e["kind"] == "statement"}
for k in ("main K1 any", "main K2 any", "main K2 single", "main K3 any", "main K3 single"):
    kept = A["relations"][k]["kept"]
    cells = A["cells"][k]
    fail = sorted({c["account"] for c in cells if c["account"] in kept and c["verdict"] != "holds"})
    print(f"{k}: kept {len(kept)}, distinct contents {len({cd[w] for w in kept})}, "
          f"holding on every set on file {len(kept) - len(fail)}; failing one: {fail}")

# ------------------------------------------------------------------------------------------------ leads 62 to 66
print("\n== lead 62: worlds with no fill")
readers = [e["payload"]["id"] for e in events if e["kind"] == "statement" and e["payload"].get("refiles")
           and e["payload"]["block_kind"] == "world"]
filled = {e["payload"]["fills"] for e in fills}
nofill = [w for w in readers if w not in filled]
print(f"prefixed reader worlds {len(readers)}; with no fill under either reading: "
      f"{sum(1 for w in nofill if not w.startswith('PO'))} main, {sum(1 for w in nofill if w.startswith('PO'))} outside")
print("\n== leads 63 to 66: what the operators made, main arm")
ops = Counter()
for e in events:
    pl = e["payload"]
    if e["kind"] == "statement" and pl.get("operator") and not pl["id"].startswith("PO"):
        ops[(pl["operator"]["name"], "duplicate" if pl.get("same_content_as") else "account")] += 1
    if e["kind"] == "refusal" and pl.get("operator") and not any(
            str(x.get("block", "")).startswith("PO") for x in pl.get("refusals", [])):
        ops[(pl["operator"]["name"], "refused")] += 1
print(dict(sorted(ops.items())))
for k in ("main K1 any", "main K2 any", "main K2 single", "main K3 any", "main K3 single"):
    cells = A["cells"][k]
    opsin = sorted({c["account"] for c in cells if any(c["account"].endswith(t) for t in (".shift_mother", ".shift_father", ".mirror_sex"))})
    failing = [a for a in opsin if any(c["account"] == a and c["world"] in ("T1", "T2", "T3") and c["verdict"] == "fails"
                                       for c in cells)]
    print(f"{k}: operator outputs in the table {len(opsin)}, failing a held-out set {len(failing)}")
