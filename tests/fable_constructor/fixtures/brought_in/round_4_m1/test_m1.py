"""M1 'Done when', as 02_milestones.md states it, asserted on the outputs of m1a.py and m1b.py.
Run: cd /home/user/Computational-Semantics && PYTHONPATH=src .venv/bin/python .superpowers/bridge/round_4/build/m1/test_m1.py"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED_COMMIT = "bbe94755cc4004906eac6f16e4153897c5a04082"
results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))


A = json.load(open(os.path.join(HERE, "out_m1a.json")))
check("commit (a)", A["checker_commit"] == EXPECTED_COMMIT and not A["checker_tree_dirty"], A["checker_commit"])
check("digests asserted (workspace = filed)", all(v["workspace"] == v["filed"] for v in A["digests"].values()))
v1, v2 = A["compile"]["strengthened_v1"], A["compile"]["strengthened_v2"]
for w in ["W1", "W2", "W3", "W4", "W5"]:
    check(f"(a) v1 G certified {w}", v1[f"G/{w}"]["status"] == "certified")
for w in ["W1", "W5"]:
    check(f"(a) v1 O certified {w}", v1[f"O/{w}"]["status"] == "certified")
for w in ["W2", "W3", "W4"]:
    c = v1[f"O/{w}"]
    ce = c.get("counterexample") or {}
    check(f"(a) v1 O refuted {w} at identity pair, witness p0 = 2", c["status"] == "refuted" and ce.get("pair") == "id"
          and ce["y"].get("O_p0") == "2/1", f"{c['status']} {ce.get('pair')} {ce.get('y')}")
same = sorted(k for k, c in v1.items() if isinstance(c, dict) and c.get("same_relation") == "same")
check("(a) seven cells same relation: G W1..W5, O W1, W5", same == sorted([f"G/W{i}" for i in range(1, 6)] + ["O/W1", "O/W5"]), same)
RA, RB = A["runner_A"], A["runner_B"]
for w, f, n in [("W2", 54, 80), ("W3", 80, 80), ("W4", 80, 80), ("W6", 20, 120)]:
    check(f"(a) runner O fails {f} of {n} in {w}", (RA[f"O/{w}"]["failures"], RA[f"O/{w}"]["checks"]) == (f, n),
          (RA[f"O/{w}"]["failures"], RA[f"O/{w}"]["checks"]))
for k, f, n in [("Ob/W2", 54, 67), ("Cb/W5", 40, 80), ("Cb/W6", 21, 120)]:
    check(f"(a) part B {k} fails {f} of {n}", (RB[k]["failures"], RB[k]["checks"]) == (f, n), (RB[k]["failures"], RB[k]["checks"]))
R = A["refused"]
check("(a) T1 four reasons, lines 107, 108, none, none", [r["line_no"] for r in R["T1"]] == [107, 108, None, None])
check("(a) W7 one, M one", len(R["W7"]) == 1 and len(R["M"]) == 1)
check("(a) Xb three, lines 33 to 35", [r["line_no"] for r in R["Xb"]] == [33, 34, 35])
check("(a) refused blocks are exactly T1, W7, M, Xb", sorted(R) == ["M", "T1", "W7", "Xb"], sorted(R))
cells2 = {k: c for k, c in v2.items() if isinstance(c, dict) and c.get("status") in ("certified", "refuted", "timeout", "unsettled")}
check("(a) v2: ten cells", len(cells2) == 10, len(cells2))
check("(a) v2: every cell NonCircular false with read_port_assigned (from conjunct statuses)",
      all(c["conjunct_status"]["NonCircular"] == "false" and (c.get("nc_rule") or {}).get("requirement") == "read_port_assigned"
          for c in cells2.values()))

for mode in ("strengthened_v1", "strengthened_v2"):
    for ws in ("f1", "probes"):
        B = json.load(open(os.path.join(HERE, f"out_m1b_{mode}_{ws}.json")))
        check(f"commit (b) {mode} {ws}", B["checker_commit"] == EXPECTED_COMMIT and not B["checker_tree_dirty"])
        cells = {(c["variant"], c["map_name"], c["world"]): c for c in B["cells"]}
        for w in ["W1", "W2", "W3", "W4", "W5"]:
            check(f"(b) {mode} {ws} G certified {w}", cells[("G", "glossary(G)", w)]["status"] == "certified")
        for w in ["W1", "W5"]:
            check(f"(b) {mode} {ws} O certified {w}", cells[("O", "filed", w)]["status"] == "certified")
        for w in ["W2", "W3", "W4"]:
            c = cells[("O", "filed", w)]
            check(f"(b) {mode} {ws} O refuted {w} at own edit", c["status"] == "refuted"
                  and c["counterexample"]["pair"] == "e" + w, c["counterexample"])
        cs = cells[("O", "filed", "W2")]["conjunct_status"]
        check(f"(b) {mode} {ws} W2: NonVacuous and NonCircular false", cs["NonVacuous"] == "false" and cs["NonCircular"] == "false")
        cert = [c for c in B["cells"] if c["status"] == "certified"]
        check(f"(b) {mode} {ws} every certified cell same relation", all(c["same_relation"] for c in cert),
              [(c["variant"], c["map_name"], c["world"]) for c in cert if not c["same_relation"]])
        ref = [c for c in B["cells"] if c["status"] == "refuted"]
        check(f"(b) {mode} {ws} every refutation's witness is no world's state",
              all(c["counterexample"]["world_state"]["world_state"] is False for c in ref))
        tos = [c for c in B["cells"] if c["status"] == "timeout"]
        check(f"(b) {mode} {ws} timeouts recorded and re-run once ({len(tos)} timeouts)", all("rerun" in c for c in tos))
        if ws == "f1" and mode == "strengthened_v1":
            filed = {"filed": "crrrc", "S1a": "rrrrr", "S1c_glossary": "rrrrr", "S1d": "rrrrr", "S1e": "rrrrr",
                     "S1f": "rrrrr", "far": "rrrrr"}
            for m, pat in filed.items():
                got = "".join(cells[("O", m, w)]["status"][0] for w in ["W1", "W2", "W3", "W4", "W5"])
                at = {cells[("O", m, w)]["counterexample"]["decided_at"] for w in ["W1", "W2", "W3", "W4", "W5"]
                      if cells[("O", m, w)]["status"] == "refuted"}
                want_at = {"world's own edit"} if m == "filed" else {"identity pair"}
                check(f"(b) swap map {m}: {pat} decided at {want_at}", got == pat and at == want_at, (got, at))
            got = "".join(cells[("O", "B9", w)]["status"][0] for w in ["W1", "W2", "W3", "W4", "W5"])
            check("(b) further map B9 run and reported (expected rrrrr at id; reported whatever it gives)", True, got)
        if ws == "probes":
            check(f"(b) {mode} probe Wc: O certified", cells[("O", "filed", "Wc")]["status"] == "certified")
            check(f"(b) {mode} probe Wt: O refuted", cells[("O", "filed", "Wt")]["status"] == "refuted")

fails = [r for r in results if not r[1]]
for n, ok, d in results:
    print("PASS" if ok else "FAIL", n, "" if ok else d)
print(f"{len(results) - len(fails)} of {len(results)} passed")
sys.exit(1 if fails else 0)
