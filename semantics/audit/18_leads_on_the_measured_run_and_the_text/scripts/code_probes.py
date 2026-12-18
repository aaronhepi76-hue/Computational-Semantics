"""Audit 18, leads 3, 4, 5, 6, 10, 11, 12, 25 and 26: small cases handed to M10's fixture code.

Run from the repository root:  PYTHONPATH=src python3 semantics/audit/18_leads_on_the_measured_run_and_the_text/scripts/code_probes.py

It writes nothing. Each section prints what the lead is about. LLM-assisted; 2026-12-18.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
FIX = os.path.join(REPO, "tests", "fable_constructor", "fixtures")
M10 = os.path.join(FIX, "m10")
for p in (M10, os.path.join(FIX, "m9"), os.path.join(FIX, "m8"), os.path.join(FIX, "m6"), os.path.join(FIX, "m2"),
          os.path.join(REPO, "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

import calibrate_m10 as K  # noqa: E402
import claim_m10 as C  # noqa: E402
import draws_m10 as D  # noqa: E402
import fill_m10 as F  # noqa: E402
import lang_m10 as L6  # noqa: E402
import lang_m9 as L5  # noqa: E402
import m10_driver as DRV  # noqa: E402
import operators_m10 as O  # noqa: E402
import requests_m10 as RQ  # noqa: E402
import runner_m9 as R  # noqa: E402


def m9_worlds() -> dict:
    return {b.id: b for b in L5.parse(open(os.path.join(FIX, "m9", "m9.l5"), encoding="utf-8").read())}


W = m9_worlds()
G1T = K.renamed(W["G1"].text)
G1 = F.parse_one(G1T)

print("== lead 3: a design with none of its three sections")
d = D.draw(G1, {}, 1)
print("draws_m10.draw(G1, {}, 1) ->", d)
laws = C.Laws(G1, {})
c = C.cell(laws, d["record"])
print("claim_m10.cell on that record -> verdict", c["verdict"], "statistics", len(c["statistics"]))

print("\n== lead 4: a passage naming the population and no years")
kinds = ["moss", "rust"]
for s in ("the population", "the population over the years", "counts of the population in year 3"):
    print(f"rule({s!r}) ->", RQ.rule(s, kinds))

print("\n== lead 5: the `line` field of a claim and the content digest")
a = L6.parse("account A.x drawn from W\n  claim drawn from W\nend\n")[0]
b = L6.parse("account A.x drawn from W\n  words: some words\n  claim drawn from W\nend\n")[0]
b2 = L6.parse("account A.x drawn from W\n\n  claim drawn from W\n  words: some words\nend\n")[0]
print("claims (line 2):", a.parsed["claims"], "| claims (line 3):", b.parsed["claims"])
print("content digest equal for the same claim on lines 3 and 2 (both with words):", L6.identity(b) == L6.identity(b2))
print("content of the account as filed:", L5._plain(L5._content(a)))

print("\n== lead 6: the words value")
w = L6.parse("account A.x drawn from W\n  claim drawn from W\n  words:   two  spaces   # and a comment\nend\n")[0]
print("words line '  words:   two  spaces   # and a comment' ->", repr(w.parsed["words"]))

print("\n== lead 10: claim_m10.run_cell's signature")
import inspect  # noqa: E402
print("run_cell", inspect.signature(C.run_cell))
try:
    C.run_cell(G1, D.BASE_DESIGN, D.draw(G1, D.BASE_DESIGN, 1)["record"], law=None)
    print("run_cell(..., law=None): ACCEPTED")
except TypeError as e:
    print("run_cell(..., law=None): TypeError:", e)

print("\n== lead 11: the fill's survival scaling where the free states carry no weight")
# a kind of two states: s1 from words (chance 1/2, weight 1), s2 free (own chance 3/10, weight 0); target 4/5
vals, flag = F._scale(["s1", "s2"], {"s1": Fraction(1, 2)}, {"s1": Fraction(1, 2), "s2": Fraction(3, 10)},
                      {"s1": Fraction(1), "s2": Fraction(0)}, Fraction(4, 5))
print("_scale -> free values", {k: str(v) for k, v in vals.items()}, "flag", flag,
      "| the kind's weighted survival stays 1/2 against the target 4/5")
vals2, flag2 = F._scale(["s1", "s2"], {"s1": Fraction(1, 2)}, {"s1": Fraction(1, 2), "s2": Fraction(3, 10)},
                        {"s1": Fraction(1), "s2": Fraction(1)}, Fraction(99, 100))
print("control (free state weighted 1, target 99/100, out of reach) -> flag", flag2)

print("\n== lead 12: operators rebuild the lines they change without their comments")
src = ("world Q1\n  sexes female male\n  heredity copying\n  locus U: X Y\n  per-organism 2\n"
       "  transmit mother 1   # \"one unit from the mother\"\n  transmit father 1   # \"one from the father\"\n"
       "  weight father X 3   # \"fathers favour X\"\n"
       "  shows a: XX\n  shows b: XY YY\n  survive XX 1\n  survive XY 1\n  survive YY 1\n  start XX 1/4\n  start XY 1/2\n"
       "  years 17\nend\n")
for op in ("mirror_sex", "shift"):
    for o in O.OPERATORS[op]("Q1", src, []):
        changed = [ln for ln in o["text"].split("\n") if ln.strip().startswith(("transmit", "weight"))]
        print(op, o["tag"], changed)
m = O.mirror_sex("Q1", src, [])[0]["text"]
bm = L5.parse(m)[0]
bm2 = L5.parse(m.replace("weight mother X 3", "weight mother X 3   # \"fathers favour X\""))[0]
print("content digest with and without the comment equal:", L5.identity(bm) == L5.identity(bm2))

print("\n== lead 25: one_mechanism compares from the first world outward only")


class Fake:
    nodes: dict = {}


base = F.parse_one(G1T.replace("weight mother X 5\n", "")) if "weight mother X 5" in G1T else None
noweight = [ln for ln in G1T.split("\n") if not ln.strip().startswith("weight")]
p0 = F.parse_one("\n".join(noweight))
p1 = G1
Fake.nodes = {"a": {"p": p0}, "b": {"p": p1}}
print("G1 without its weight line first, G1 second ->", DRV.PhaseA.one_mechanism(Fake, ["a", "b"]))
print("G1 first, G1 without its weight line second ->", DRV.PhaseA.one_mechanism(Fake, ["b", "a"]))

print("\n== lead 26: draws_m10.draw against runner_m9.draw at the base design, every field")
for wid in ("G1", "N1"):
    p = W[wid].parsed
    for s in range(1, 6):
        a = D.draw(p, D.BASE_DESIGN, s)["record"]
        b = R.draw(p, D.BASE_DESIGN, s)["record"]
        only_a = sorted(set(a) - set(b))
        only_b = sorted(set(b) - set(a))
        same_shared = all(a[k] == b[k] for k in set(a) & set(b))
        print(wid, s, "fields only in draws_m10:", only_a, "only in runner_m9:", only_b,
              "shared fields equal:", same_shared)
