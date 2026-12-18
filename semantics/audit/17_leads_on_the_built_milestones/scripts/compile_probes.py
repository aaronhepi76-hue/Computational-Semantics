"""Leads 17 and 18 (M2's compile, tests/fable_constructor/fixtures/m2/compile_m2.py): a component anchored in two
entries under two spellings of one genotype, and a world whose locus has another name. Nothing is written.
Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/17_leads_on_the_built_milestones/scripts/compile_probes.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), "tests", "fable_constructor", "fixtures", "m2"))
import compile_m2 as CM  # noqa: E402
import lang_m2 as L2  # noqa: E402

TARGET = {"p0": "Init", "sAA": "KsAA", "sAa": "KsAa", "saa": "Ksaa", "t": "Kt"}
COMP = {k: v for k, v in TARGET.items() if k != "t"}
line = "anchors update -> update; survive(Aa) -> survive(Aa); survive(aA) -> survive(AA); start(A) -> start(A); survive(AA) -> survive(AA); survive(aa) -> survive(aa)"
tr = L2.parse_transport(line)
print("17: the parser reads the line:", [e["from"] for e in tr["entries"]])
try:
    out = CM.transport(tr, "O_", COMP, ["p0", "sAA", "sAa", "saa"], {"W1": {}}, ["A", "a"], TARGET)
    print("17: the compile ACCEPTS it; O_KsAa is anchored to", out["lam"]["O_KsAa"], "(the second entry; the first is gone)")
except CM.CompileRefusal as e:
    print("17: the compile REFUSES it:", e)

W = """world {id}
heredity copying
locus {locus}: A a
per-organism 2
survive AA 1
survive Aa 1
survive aa {saa}
start A 1/10
run 3
end
"""
bs = {b.id: b.parsed for b in L2.parse(W.format(id="W0", locus="L", saa="1") + W.format(id="W1", locus="M", saa="1/2"))}
try:
    CM.same_locus(bs["W0"], {"W1": bs["W1"]})
    print("18: a world on locus M with the base on locus L, same alleles: ACCEPTED as one target")
except CM.CompileRefusal as e:
    print("18: REFUSED:", e)
