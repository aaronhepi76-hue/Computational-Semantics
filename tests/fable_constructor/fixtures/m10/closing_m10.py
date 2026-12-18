"""M10's closing report (14 specification, 11.5, 11.6, 14.3, 15; 22.14 and 22.15), generated from the filed files.

    closing_m10.py [--files D]     write report/closing.json and report/closing.txt from report/phase_a.json,
                                   report/phase_c.json, record/phase_a.log (the survivors' statements, by the event
                                   digest the driver files in each survivor row), opened/try<k>/world.l5, the sealing
                                   sheet's example world Z, requests/*.json and the outside proposers' round-2 replies

Every figure in closing.txt is in closing.json, and both are a function of those files only; test_m10.py regenerates
them and compares, and recomputes the findings they rest on. Section 11.5's comparison with Z, listed as not built in
22.14, is built here (fix round C, ruling 1).

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
for _p in (HERE, os.path.join(HERE, "..", "m9"), os.path.join(HERE, "..", "m8"), os.path.join(REPO, "src")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

CLOSING_VERSION = "closing_m10 1"
ARMS = ("main", "outside")
READINGS = ("any", "single")
ROUND_WORDS = {"po1_r2.txt": "The natural round-value model", "po2_r2.txt": "q_1=0.5\\) and taking \\(s\\approx0.5"}


def _load(path: str):
    return json.load(open(path, encoding="utf-8"))


def _f(x) -> str:
    return str(Fraction(x))


def statement_texts(log: str, digests: set[str]) -> dict[str, str]:
    """The text of each statement event named by its digest (the key the driver files in a survivor row)."""
    out = {}
    with open(log, encoding="utf-8") as f:
        for line in f:
            if '"statement"' not in line:
                continue
            e = json.loads(line)
            if e.get("kind") == "statement" and e["digest"] in digests:
                out[e["digest"]] = e["payload"]["text"]
    return out


def z_text() -> str:
    lines = open(os.path.join(HERE, "sheets", "sealing.txt"), encoding="utf-8").read().split("\n")
    a = next(i for i, ln in enumerate(lines) if ln.strip() == "world Z")
    b = next(i for i in range(a, len(lines)) if lines[i].strip() == "end")
    return "\n".join(ln.strip() if i in (a, b) else "  " + ln.strip() for i, ln in enumerate(lines[a:b + 1], a))


def _body(text: str) -> list[str]:
    return [" ".join(ln.split("#", 1)[0].split()) for ln in text.split("\n")
            if ln.split("#", 1)[0].strip() and not ln.strip().startswith(("world ", "end"))]


def h_against_z(h_text: str, zt: str) -> dict:
    """For each line of H: `Z's line` (the same line is in Z), `Z's by content` (Z leaves the share as the rest and it
    is the same), or `not Z's`, with Z's line beside; and H's mechanism parts against Z's."""
    import fill_m10 as Fm
    import lang_m9 as L5
    import parts_m10 as P
    h, z = Fm.parse_one(h_text), Fm.parse_one(zt)
    zl = _body(zt)
    zx = {s: v for s, v in L5.start_shares(z).items()}
    rows = []
    for ln in _body(h_text):
        w = ln.split()
        if ln in zl:
            rows.append({"line": ln, "z": "Z's line"})
            continue
        same_head = [x for x in zl if x.split()[:2] == w[:2]] if w[0] in ("survive", "start", "shows") else \
            [x for x in zl if x.split()[0] == w[0]]
        if w[0] == "start" and not same_head and zx.get(w[1]) == Fraction(w[2]):
            rows.append({"line": ln, "z": "Z's by content", "z_line": "(the rest: " + _f(zx[w[1]]) + ")"})
            continue
        rows.append({"line": ln, "z": "not Z's", "z_line": same_head[0] if same_head else None})
    return {"lines": rows, "parts": P.compare(h, z)["parts"],
            "z_lines_not_in_h": [x for x in zl if x not in _body(h_text) and x.split()[0] in ("shows", "survive", "years")]}


def numbers_against(sp: dict, hp: dict, zp: dict) -> dict:
    """Each survive and start number of a survivor (states named as H's under the survivor's best renaming onto H)
    against H's and Z's: `H`, `Z`, `H and Z`, or `neither`."""
    import parts_m10 as P
    um = P.compare(sp, hp)["renaming"]["units"]
    s, h, z = P.parts(sp, um), P.parts(hp), P.parts(zp)
    out = {}
    for k in P.VALUES:
        hv, zv = dict(h[k]), dict(z[k])
        for st, v in sorted(s[k], key=str):
            name = "".join(u * n for u, n in st[0])
            eh, ez = hv.get(st) == v, zv.get(st) == v
            out[f"{k} {name}"] = {"value": _f(v), "equals": "H and Z" if eh and ez else "H" if eh else "Z" if ez
                                  else "neither"}
    return out


def compute(files: str = HERE) -> dict:
    import draws_m10 as Dm
    import fill_m10 as Fm
    import lang_m10 as L6
    import parts_m10 as P
    A = _load(os.path.join(files, "report", "phase_a.json"))
    Cr = _load(os.path.join(files, "report", "phase_c.json"))
    com = _load(os.path.join(files, "seal", "commitment.json"))
    used = [t["try"] for t in com["tries"] if t["accepted"]]
    h_raw = open(os.path.join(files, "opened", f"try{used[0]}", "world.l5"), encoding="utf-8").read()
    reply = open(os.path.join(files, "opened", f"try{used[0]}", "reply.txt"), encoding="utf-8").read()
    p = L6.parse(h_raw)[0].parsed
    m = Dm.renaming(p)
    hp = Fm.parse_one(Dm.rename_world_text(h_raw, m))
    zt = z_text()
    zp = Fm.parse_one(zt)
    out: dict = {"what": "M10's closing report as data (14 specification, 22.15)", "version": CLOSING_VERSION,
                 "try_used": used[0], "kinds_renamed": m}
    # ---- H against Z (11.5's Z column)
    hz = h_against_z(h_raw, zt)
    on_sheet = [k for k, v in hz["parts"].items() if v in ("itself", "renaming")]
    out["H_against_Z"] = {**hz, "parts_on_the_sheet": on_sheet,
                          "parts_not_on_the_sheet": [k for k in hz["parts"] if k not in on_sheet],
                          "reply_is_the_world_only": reply.strip().strip("`").strip() == h_raw.strip()}
    # ---- the survivors against H and Z, with the first staters
    rows_by = {(arm, key): v["rows"] for arm, per in A["survivors"]["arms"].items() for key, v in per.items()}
    texts = statement_texts(os.path.join(files, "record", "phase_a.log"),
                            {r["statement"] for rs in rows_by.values() for r in rs})
    surv: dict = {}
    for (arm, key), rs in rows_by.items():
        tab = []
        for r in rs:
            sp = Fm.parse_one(texts[r["statement"]])
            c_h, c_z = P.compare(sp, hp)["parts"], P.compare(sp, zp)["parts"]
            tab.append({"world": r["world"],
                        "parts": {k: {"H": c_h.get(k) in ("itself", "renaming"), "Z": c_z.get(k) in ("itself", "renaming"),
                                      "first_stater": r["parts"][k]["first_stater"]["stater"],
                                      "proposer": r["parts"][k]["first_stater"].get("proposer"),
                                      "round": r["parts"][k]["first_stater"].get("round")}
                                  for k in r["parts"]},
                        "numbers": numbers_against(sp, hp, zp)})
        surv[f"{arm} {key}"] = tab
    out["survivors"] = surv

    def summary(key: str) -> dict:
        tab = surv[key]
        s: dict = {"kept": len(tab), "every_part_of_H": sum(all(v["H"] for v in t["parts"].values()) for t in tab),
                   "first_staters": {}, "numbers_all_H": [], "survival_all_H": [], "numbers": {},
                   "parts_equal_Z": {}}
        for t in tab:
            for k, v in t["parts"].items():
                s["parts_equal_Z"][k] = s["parts_equal_Z"].get(k, 0) + int(v["Z"])
                d = s["first_staters"].setdefault(k, {})
                lab = v["first_stater"] + (f" {v['proposer']} round {v['round']}" if v["proposer"] else "")
                d[lab] = d.get(lab, 0) + 1
            if all(v["equals"] in ("H", "H and Z") for v in t["numbers"].values()):
                s["numbers_all_H"].append(t["world"])
            elif all(v["equals"] in ("H", "H and Z") for k, v in t["numbers"].items() if k.startswith("survive")):
                s["survival_all_H"].append(t["world"])
            for k, v in t["numbers"].items():
                d = s["numbers"].setdefault(k, {"min": v["value"], "max": v["value"], "equals": {}})
                if Fraction(v["value"]) < Fraction(d["min"]):
                    d["min"] = v["value"]
                if Fraction(v["value"]) > Fraction(d["max"]):
                    d["max"] = v["value"]
                d["equals"][v["equals"]] = d["equals"].get(v["equals"], 0) + 1
        s["first_staters"] = {k: dict(sorted(v.items())) for k, v in sorted(s["first_staters"].items())}
        s["numbers"] = dict(sorted(s["numbers"].items()))
        return s

    named = A["survivors"]["criterion_named"]
    out["criterion_named"] = named
    out["summaries"] = {k: summary(k) for k in surv}
    # ---- kept that fail a set on file, and which
    fails: dict = {}
    for key, tab in surv.items():
        arm, c, rd = key.split()
        cells = A["cells"][f"{arm} {c} {rd if c != 'K1' else 'any'}"]
        kept = {t["world"] for t in tab}
        f = {}
        for x in cells:
            if x["account"] in kept and x["verdict"] != "holds":
                f.setdefault(x["account"], []).append(x["world"])
        fails[key] = f
    out["kept_failing_a_set_on_file"] = fails
    # ---- second-round sets from a year after 1, by arm (22.9)
    late: dict = {a: [] for a in ARMS}
    for fn in sorted(os.listdir(os.path.join(files, "requests"))):
        if not (fn.startswith("p") and fn.endswith(".json")) or fn.startswith("pr"):
            continue
        rq = _load(os.path.join(files, "requests", fn))
        arm = "outside" if fn.startswith("po") else "main"
        for st in rq.get("sets", []):
            d = st["design"]
            if ("broods" in d and d["broods"]["parents_year"] > 1) or ("survival" in d and d["survival"]["year"] > 1):
                late[arm].append(st["set"])
    out["second_round_sets_from_a_year_after_1"] = late
    # ---- the outside proposers' own round values (fix round C, ruling 3)
    rv = {}
    for fn, words in ROUND_WORDS.items():
        t = open(os.path.join(files, "replies", fn), encoding="utf-8").read()
        rv[fn] = words in t
    out["outside_round_values_in_replies"] = rv
    # ---- phase C, as filed, and the comparisons with the re-run
    diffs = A["rerun"]["differences"] if A.get("rerun") else []
    both = [x for x in diffs if x.get("phase_a") is not None and x.get("rerun") is not None]
    only_here = [x for x in diffs if x.get("rerun") is None]
    only_there = [x for x in diffs if x.get("phase_a") is None]
    out["rerun"] = {"entries_here": A["rerun"]["cells_compared"], "differences_among_entries_both_have": len(both),
                    "entries_here_not_in_the_rerun": len(only_here), "entries_in_the_rerun_not_here": len(only_there),
                    "arms_of_entries_not_in_the_rerun": sorted({(x.get("cell") or x.get("kept")).split("|")[0]
                                                                 for x in only_here})}
    tab = Cr["H_table"]
    out["phase_c"] = {"tries": Cr["tries"], "draws_replayed": len(Cr["draws_replayed"]),
                      "draws_same": sum(1 for r in Cr["draws_replayed"] if r["same"]),
                      "H_own": {k: Cr["H_own"][k] for k in ("refused", "bound_999", "rate_refused", "rate_sets", "within")},
                      "H_own_sets": len(Cr["H_own"]["cells"]),
                      "table": {"runs": tab["runs_drawn"], "neighbours": tab["neighbours"],
                                "criteria": {c: {"r": v["r"], "f": v["f"], "f_neighbour": v["f_neighbour"], "kept": v["kept"]}
                                             for c, v in tab["criteria"].items()}},
                      "one_part_replacements": len(Cr["one_part_replacements"]["items"]),
                      "guess_8": {k: Cr["guess_8"][k] for k in ("first_half_held", "second_half_held", "mirror_sex_neighbour")},
                      "replay": Cr["replay"]}
    ex = A["first_lines"]["expectations"]
    out["guesses_phase_a"] = {k: v["held"] for k, v in ex["guesses"].items()}
    out["refills"] = A.get("refills", {}).get("refused")
    return out


def _fs_line(d: dict) -> str:
    return "; ".join(f"{k} {n}" for k, n in d.items())


def text(c: dict) -> str:
    hz = c["H_against_Z"]
    named = c["criterion_named"]
    S = c["summaries"]
    mk = S[f"main {named} any"]
    ok = S[f"outside {named} any"]
    m1, o1 = S["main K1 any"], S["outside K1 any"]
    pc = c["phase_c"]
    zno = [r for r in hz["lines"] if r["z"] == "not Z's"]
    o = ["M10, the run's closing report (14 specification, 11.5, 11.6, 14.3, 15, 22.14 and 22.15).",
         "Generated by closing_m10.py from report/phase_a.json, report/phase_c.json, record/phase_a.log, the opened "
         "world, the sealing sheet, the requests and the outside proposers' round-2 replies; closing.json holds every "
         "figure. Fix round C, 2026-12-18.", ""]
    zyes = [r["line"] for r in hz["lines"] if r["z"] != "not Z's" and r["line"].split()[0] in ("survive", "start")]
    sh = mk["first_staters"].get("shows", {})
    sh_prop = sum(n for lab, n in sh.items() if lab.startswith("proposer"))
    sheet_readers = {k: sum(n for lab, n in mk["first_staters"].get(k, {}).items() if not lab.startswith("proposer"))
                     for k in hz["parts_on_the_sheet"]}
    o.append(
        "First, what the opened world is. The hidden world H is the sealing sheet's example world Z with a dominance "
        "and a viability cost added. Of H's mechanism parts, " + " and ".join(f"`{k}`" for k in hz["parts_on_the_sheet"])
        + " are Z's as written; " + " and ".join(f"`{k}`" for k in hz["parts_not_on_the_sheet"])
        + " is not. Of its numbers, these are Z's: " + ", ".join(f"`{x}`" for x in zyes) + "; these are not: "
        + "; ".join(f"`{r['line']}` (Z: `{r['z_line']}`)" for r in zno if not r["line"].startswith("shows"))
        + ". Z was on the sealing sheet and on every reader's sheet; no proposer was shown it. What follows, and no "
        "more. The part of H on no sheet (" + ", ".join(f"`{k}`" for k in hz["parts_not_on_the_sheet"]) + ") was "
        f"first stated by a proposer in {sh_prop} of the {mk['kept']} survivors of the main arm under the criterion "
        f"named ({_fs_line(sh)}). For the parts that were on the sheet ("
        + ", ".join(f"`{k}`" for k in hz["parts_on_the_sheet"]) + "), the run cannot tell a reader who found them "
        "in the records from one who kept the sheet's example: a reader alone or with a proposer is their first "
        "stater in " + " and ".join(f"{n} ({k})" for k, n in sheet_readers.items()) + " of those survivors, and "
        "where a proposer is, the same lines were in front of every reader. The files cannot tell whether H's "
        "closeness to Z is the sealing session's choice or the sheet's conditions (a world must have years 17, two "
        "to four kinds and a kind whose share moves, which Z does not meet): the sealing session's reply, "
        "opened/try1/reply.txt, " + ("is the world between two lines of backticks and nothing else, as the sheet "
                                     "asked, and says nothing on why it is so." if hz["reply_is_the_world_only"]
                                     else "holds more than the world; read it there."))
    o += ["", "H against Z, line by line (Z's lines as the sheet writes them):"]
    for r in hz["lines"]:
        o.append(f"- `{r['line']}`: {r['z']}" + (f" (Z: `{r['z_line']}`)" if r.get("z_line") else ""))
    o += ["", "What M10 does not show. Read the paragraph of that name at the head of report/phase_a.txt and "
          "report/phase_c.txt: every session is of one model family, so a proposer that states a part of H may share "
          "a prior with the session that wrote it; retention is a test at a stated level, and a kept account is one the "
          "records do not refute, not one they confirm; this is one run on one sealed problem.", ""]
    g8 = pc["guess_8"]
    missed = [k for k, v in c["guesses_phase_a"].items() if v is False]
    o += ["Expectations missed, first.",
          "- Guess 8, first half (\"no survivor has every mechanism part of H\"): "
          + ("held." if g8["first_half_held"] else "missed: " + (
              "every survivor in every table of both arms has every mechanism part of H"
              if all(v["every_part_of_H"] == v["kept"] for v in S.values()) else "some survivor has every mechanism "
              "part of H") + f"; {len(hz['parts_on_the_sheet'])} of those {len(hz['parts'])} parts were the sheet's "
             "example."),
          "- Guess 8, second half: " + ("not decided: H's sex mirror is H itself, so the table drawn from H has no "
                                        "mirror neighbour." if g8["mirror_sex_neighbour"] is None
                                        else str(g8["second_half_held"])),
          f"- Phase A: guesses {', '.join(missed)} missed; "
          + ", ".join(k for k, v in c["guesses_phase_a"].items() if v is True) + " held; 1 and 2 are read in the "
          "replies, not computed.",
          f"- No asserted expectation missed: H's own claim refused on {pc['H_own']['refused']} of {pc['H_own_sets']} "
          f"sets drawn from it, bound {pc['H_own']['bound_999']} (rate {pc['H_own']['rate_refused']} in "
          f"{pc['H_own']['rate_sets']}).", ""]
    tr = pc["tries"]
    o += ["The opening.",
          f"- Tries: {', '.join(f'try {k}: matches {v['matches']}, accepted {v['accepted']}' for k, v in tr.items())}.",
          f"- The phase-A draws of the sealed world drawn again from H: {pc['draws_same']} of {pc['draws_replayed']} "
          "equal to their filed payloads. This is a check made by the driver and by test_m10.py, not part of the replay.",
          f"- Kinds renamed by the year-1 rule of 4.1: {', '.join(f'{a} as {b}' for a, b in c['kinds_renamed'].items())}.",
          ""]
    fm = c["kept_failing_a_set_on_file"][f"main {named} any"]
    o += [f"The main arm, under the criterion named ({named}).",
          f"- Kept on T1 to T3: {mk['kept']} under `any` and {S[f'main {named} single']['kept']} under `single`. "
          + (f"{len(fm)} of them fail a set on file: " + "; ".join(f"{w} on {', '.join(s)}" for w, s in fm.items())
             + "." if fm else "None fails a set on file."),
          f"- Every part of H: {mk['every_part_of_H']} of {mk['kept']}. No one-part replacement was made "
          f"({pc['one_part_replacements']} listed).",
          "- Numbers against H and Z (each survivor's states named as H's): "
          + "; ".join(f"{k} {v['min']} to {v['max']} ({_fs_line(v['equals'])})" for k, v in mk["numbers"].items())
          + f". Every number H's: {len(mk['numbers_all_H'])} of {mk['kept']}; under K1, {len(m1['numbers_all_H'])} "
          f"of {m1['kept']}" + (f" ({', '.join(m1['numbers_all_H'])})" if m1["numbers_all_H"] else "") + ".",
          "- First staters of H's parts (11.3), with whether the part was on the sheet:"]
    for k, d in mk["first_staters"].items():
        o.append(f"  - `{k}` ({'on the sheet' if k in hz['parts_on_the_sheet'] else 'not on any sheet'}; Z's in "
                 f"{mk['parts_equal_Z'][k]} of {mk['kept']}): {_fs_line(d)}")
    t = pc["table"]
    o += [f"- The table drawn from H ({t['runs']} runs): "
          + "; ".join(f"{cr} r {v['r']} f {v['f']} ({v['f_neighbour']})" for cr, v in t["criteria"].items())
          + ". H's neighbours by 10.2's rules: " + "; ".join(f"{n} ({r})" for n, r in t["neighbours"].items())
          + ". The two shifts are worlds in which one parent passes both units, which the broods refute outright, and "
          "the third has a bias in transmission; there is no neighbour of H's mechanism with other numbers. So f = 0 "
          "says nothing about telling H's values from near values, which is the only competition among the survivors; "
          "K2's f against the biased world is the one informative entry.", ""]
    late = c["second_round_sets_from_a_year_after_1"]
    o += ["The outside arm, under the limits of 22.5 and 22.13.",
          "- What 22.5 says this arm can give: which parts of the opened world its proposers state, separated from its "
          "readers by the first-stater rule of 11.3. Under the criterion named (" + named + " any, "
          f"{ok['kept']} kept, every part of H in {ok['every_part_of_H']}):"]
    for k, d in ok["first_staters"].items():
        o.append(f"  - `{k}` ({'on the sheet' if k in hz['parts_on_the_sheet'] else 'not on any sheet'}; Z's in "
                 f"{ok['parts_equal_Z'][k]} of {ok['kept']}): {_fs_line(d)}")
    o.append(f"  Under K1 ({o1['kept']} kept):")
    for k, d in o1["first_staters"].items():
        o.append(f"  - `{k}`: {_fs_line(d)}")
    o += ["  The parts on the sheet carry the caveat of the first paragraph; a reader of this arm had Z's lines before "
          "it too.",
          "- The limits. Its statements were filed after T1 to T3 were in the repository; what protects them is that its "
          "proposers and readers had no access to the repository and that the marking and operators read no held-out "
          "set. Its proposers got less than a person reading their requests would have given (testcrosses, \"a late "
          "year\", further counts: report/phase_a_outside_arm.txt). The survivors M10 names are the main arm's.",
          f"- Reported, not asserted: exact numbers. Every number H's: {len(ok['numbers_all_H'])} of {ok['kept']} under "
          f"{named} any; {len(o1['numbers_all_H'])} of {o1['kept']} under K1, and {len(o1['survival_all_H'])} more with "
          f"the survival H's (main arm: {len(m1['numbers_all_H'])} of {m1['kept']}). These exact numbers are the outside "
          "proposers' own roundings, stated in their replies (\"the natural round-value model\", po1_r2; q_1 = 0.5 and "
          "s about 0.5, po2_r2), and they are Z's numbers as well as H's; the comparison is not asserted and is not "
          "the outside proposers' doing alone, since its readers are of the main family (22.5).", ""]
    rr = c["rerun"]
    o += ["The record beside.",
          f"- Second-round sets from a year after 1: main arm {', '.join(late['main']) or 'none'}; outside arm "
          f"{', '.join(late['outside']) or 'none'} (22.9).",
          f"- The second agent's re-run of phase A: {rr['differences_among_entries_both_have']} differences among the "
          f"entries both have; {rr['entries_here_not_in_the_rerun']} entries of this run without a counterpart in the "
          f"re-run (the {', '.join(rr['arms_of_entries_not_in_the_rerun'])} arm's, which it never had) and "
          f"{rr['entries_in_the_rerun_not_here']} the other way.",
          f"- Replay of the phase-C log: {pc['replay']} (the opened world's statement; the rest of the log is the prior "
          "record, the copied commitment, the opening and two result sources). The re-draws above are not in it.",
          "- Not built: 11.5's count of which readers' worlds that were not kept have each part of H. H's controls are "
          "filed as counts, and the table drawn from H uses 200 runs, not 11.6's 400."]
    return "\n".join(o) + "\n"


def main(argv: list[str]) -> int:
    files = HERE
    if "--files" in argv:
        files = os.path.abspath(argv[argv.index("--files") + 1])
    c = compute(files)
    with open(os.path.join(files, "report", "closing.json"), "w", encoding="utf-8") as f:
        json.dump(c, f, indent=1, ensure_ascii=False, sort_keys=True)
    with open(os.path.join(files, "report", "closing.txt"), "w", encoding="utf-8") as f:
        f.write(text(c))
    print("wrote report/closing.json and report/closing.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
