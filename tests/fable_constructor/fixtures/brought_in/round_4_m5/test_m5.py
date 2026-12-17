"""M5 'Done when', asserted. Hand-made tables first (answers written with them, before retention() was run), then
M1's cells. Run: cd /home/user/Computational-Semantics && PYTHONPATH=src .venv/bin/python .superpowers/bridge/round_4/build/m5/test_m5.py"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
M1 = os.path.join(HERE, "..", "m1")
sys.path.insert(0, HERE)
from retention import retention, all_subsets, side_by_side  # noqa: E402

results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))


fs = frozenset
C = lambda s, same=False: {"status": s, "same_relation": same}

# ---------------------------------------------------------------- hand-made tables with known answers
# H1: A certified in j1, j2; B certified j1, refuted j2; Pres({j1}) = {A, B}, Pres({j1,j2}) = {A}, separating j2.
h1 = {("A", "j1"): C("certified", True), ("A", "j2"): C("certified"), ("B", "j1"): C("certified"), ("B", "j2"): C("refuted")}
r = retention(["A", "B"], h1, {}, all_subsets(["j1", "j2"]), [])
check("H1 Pres({j1})", r["checker"][fs({"j1"})]["Pres"] == ["A", "B"])
check("H1 Pres({j1,j2})", r["checker"][fs({"j1", "j2"})]["Pres"] == ["A"])
check("H1 separating", r["separating"][("A", "B")]["checker"] == ["j2"])
check("H1 content count 2 (A j2, B j1)", r["content_count"] == 2)
check("H1 same relation only: none (A's j2 not marked)", r["checker"][fs({"j1", "j2"})]["same_relation_only"] == [])
# H2: a timeout is neither in Pres nor out; it separates nothing.
h2 = {("A", "j1"): C("timeout"), ("B", "j1"): C("refuted")}
r = retention(["A", "B"], h2, {}, [fs({"j1"})], [])
check("H2 timeout undecided", r["checker"][fs({"j1"})]["undecided"] == ["A"] and r["checker"][fs({"j1"})]["Pres"] == [])
check("H2 timeout separates nothing", r["separating"][("A", "B")]["checker"] == [])
# H3: runner: conjunction of claims; not applicable makes a subset not comparable; n/a separates nothing.
h3 = {("A", "c1", "w1", 10): "holds", ("A", "c2", "w1", 10): "fails", ("A", "c1", "w2", 10): "holds",
      ("A", "c2", "w2", 10): "holds", ("B", "c1", "w1", 10): "holds", ("B", "c1", "w2", 10): "not applicable",
      ("A", "c1", "w3", 10): "holds", ("A", "c2", "w3", 10): "not applicable", ("B", "c1", "w3", 10): "fails"}
r = retention(["A", "B"], {}, h3, [], all_subsets(["w1", "w2", "w3"]))
check("H3 A out at w1 (one claim fails)", r["runner"][fs({"w1"})]["out"] == ["A"] and r["runner"][fs({"w1"})]["kept"] == ["B"])
check("H3 {w1,w2}: A out, B not comparable", r["runner"][fs({"w1", "w2"})]["out"] == ["A"] and r["runner"][fs({"w1", "w2"})]["not_comparable"] == ["B"])
check("H3 w3: A not comparable (one claim n/a), B out", r["runner"][fs({"w3"})]["not_comparable"] == ["A"] and r["runner"][fs({"w3"})]["out"] == ["B"])
check("H3 separating: w1 only", r["separating"][("A", "B")]["runner"] == ["w1"])
# H4: a later subset goes to a new index.
r = retention(["A", "B"], h1, {}, [fs({"j1"})], [], later=[fs({"j2"})])
check("H4 later subset at index 1, not in index 0", fs({"j2"}) not in r["checker"] and r["later"][fs({"j2"})]["index"] == 1)

# ---------------------------------------------------------------- M1's cells
A = json.load(open(os.path.join(M1, "out_m1a.json")))
RB = A["runner_B"]
WORLDS_B = {"W0": 40, "W1": 40, "W2": 40, "W3": 40, "W4": 40, "W5": 40, "W6": 40, "B1": 20}
runner_b = {(k.split("/")[0], "follows change <own quantity>", k.split("/")[1], WORLDS_B[k.split("/")[1]]): v["verdict"] for k, v in RB.items()}
runner_a = {(k.split("/")[0], "follows change " + ("copies" if k[0] == "G" else "carriers"), k.split("/")[1], WORLDS_B[k.split("/")[1]]): v["verdict"]
            for k, v in A["runner_A"].items()}
CK = ["W1", "W2", "W3", "W4", "W5"]
F1 = ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]
ck_subsets, rn_subsets = all_subsets(CK), all_subsets(F1)
out = {}
for mode in ("strengthened_v1", "strengthened_v2"):
    B = json.load(open(os.path.join(M1, f"out_m1b_{mode}_f1.json")))
    cells = {(c["variant"], c["world"]): {"status": c["status"], "same_relation": c["same_relation"]}
             for c in B["cells"] if c["map_name"] in ("glossary(G)", "filed")}
    rep = retention(["G", "O", "Gb", "Ob", "Cb"], cells, runner_b, ck_subsets, rn_subsets)
    out[mode] = rep
    check(f"{mode} E1 Pres({{W1,W5}}) = {{G,O}}", rep["checker"][fs({"W1", "W5"})]["Pres"] == ["G", "O"])
    hold = [F for F in ck_subsets if F & {"W2", "W3", "W4"}]
    check(f"{mode} E2 Pres(F) = {{G}} on the {len(hold)} subsets holding W2..W4 (filed count 24 was the builder's arithmetic slip; 31 - 3 = 28)", len(hold) == 28 and all(rep["checker"][F]["Pres"] == ["G"] for F in hold))
    check(f"{mode} E3 same relation: G x5, O W1, W5; content count 0",
          rep["same_relation_cells"] == sorted([("G", w) for w in CK] + [("O", "W1"), ("O", "W5")]) and rep["content_count"] == 0,
          (rep["same_relation_cells"], rep["content_count"]))
    sing = {w: rep["runner"][fs({w})] for w in F1}
    check(f"{mode} E4 Ob out at W2, W3, W4, W6", sorted(w for w in F1 if "Ob" in sing[w]["out"]) == ["W2", "W3", "W4", "W6"])
    check(f"{mode} E4 Cb out at W2..W6", sorted(w for w in F1 if "Cb" in sing[w]["out"]) == ["W2", "W3", "W4", "W5", "W6"])
    check(f"{mode} E4 Gb kept in W0..W6", all("Gb" in sing[w]["kept"] for w in F1 if w != "B1"))
    check(f"{mode} E5 W5 the only world separating Ob from Cb", rep["separating"][("Ob", "Cb")]["runner"] == ["W5"],
          rep["separating"][("Ob", "Cb")])
    withB1 = [F for F in rn_subsets if "B1" in F]
    check(f"{mode} E6 B1 not comparable for Gb, Ob, Cb on all {len(withB1)} subsets holding it",
          all(rep["runner"][F]["not_comparable"] == ["Cb", "Gb", "Ob"] and not rep["runner"][F]["kept"] and not rep["runner"][F]["out"] for F in withB1))
    merged_same = all(
        sorted(v for v in ("G", "O") if all(cells[(v, w)]["status"] == "certified" for w in F)) == rep["checker"][F]["Pres"]
        for F in ck_subsets)
    check(f"{mode} E9 (check only) merged relation would equal Pres on all 31 subsets", merged_same)

# E8: the disagreement case: M1(a) strengthened_v2 cells (per-world targets), beside part A runner cells.
v2a = A["compile"]["strengthened_v2"]
cells_a = {(k.split("/")[0], k.split("/")[1]): {"status": c["status"], "same_relation": c.get("same_relation") == "same"}
           for k, c in v2a.items() if not k.startswith("_") and isinstance(c, dict) and c.get("status") in ("certified", "refuted")}
rep = retention(["G", "O"], cells_a, runner_a, ck_subsets, rn_subsets)
out["disagreement"] = rep
check("E8 G out of the checker column on all 31 subsets", all("G" not in rep["checker"][F]["Pres"] for F in ck_subsets))
check("E8 every G cell refuted with NonCircular false",
      all(v2a[f"G/{w}"]["status"] == "refuted" and v2a[f"G/{w}"]["conjunct_status"]["NonCircular"] == "false" for w in CK))
noB1 = [F for F in rn_subsets if "B1" not in F]
check("E8 G kept in the runner column on every subset without B1", all("G" in rep["runner"][F]["kept"] for F in noB1))
check("E8 G not comparable on subsets with B1", all("G" in rep["runner"][F]["not_comparable"] for F in rn_subsets if "B1" in F))
check("E8 no merged row: report keys are checker, runner, separating only",
      not any("merge" in k for k in rep) and all(set(row) <= {"Pres", "same_relation_only", "undecided", "missing_job"} for row in rep["checker"].values()))
print(side_by_side(rep, fs(CK), fs([w for w in F1 if w != "B1"])))

fails = [x for x in results if not x[1]]
for n, ok, d in results:
    print("PASS" if ok else "FAIL", n, "" if ok else d)
print(f"{len(results) - len(fails)} of {len(results)} passed")
json.dump({m: {"checker": {",".join(sorted(F)): v for F, v in r["checker"].items()},
               "runner_singletons_and_F1": {",".join(sorted(F)): v for F, v in r["runner"].items() if len(F) in (1, 7, 8)},
               "separating": {"/".join(k): v for k, v in r["separating"].items()},
               "content_count": r["content_count"]} for m, r in out.items()},
          open(os.path.join(HERE, "out_m5.json"), "w"), indent=1)
sys.exit(1 if fails else 0)
