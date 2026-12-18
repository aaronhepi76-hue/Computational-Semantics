"""Leads 10 to 15 (M2), 49 to 52 (M4) and 58 (M6): small sources handed to the parsers as they are filed.

Each probe parses one source with the milestone's parser and prints the refusal codes, or the parsed content the
lead is about. Nothing is written. Run from the repository root:
    python3 semantics/audit/17_leads_on_the_built_milestones/scripts/parser_probes.py
"""
import os
import sys

ROOT = os.getcwd()
FX = os.path.join(ROOT, "tests", "fable_constructor", "fixtures")
for d in ("m2", "m4", "m6", "m9"):
    sys.path.insert(0, os.path.join(FX, d))
import lang_m2 as L2  # noqa: E402
import lang_m4 as L4  # noqa: E402

WORLD = """world W
heredity copying
locus A: A a
per-organism {po}
survive AA 1
survive Aa 1
survive aa {saa}
start A 1/10
run {run}
end
"""


def show(label, parser, src, field=None):
    bs = parser.parse(src)
    for b in bs:
        codes = [r.code for r in b.refusals]
        val = (b.parsed or {}).get(field) if field and getattr(b, "parsed", None) else None
        print(f"{label:58s} refusals={codes} {field + '=' + repr(val) if field else ''}")


print("== M2 (lang_m2) and M4 (lang_m4): leads 10, 11, 50, 51")
for parser, name in ((L2, "lang_m2"), (L4, "lang_m4")):
    show(f"{name}: per-organism 5/2", parser, WORLD.format(po="5/2", saa="1", run="3"), "per_organism")
    show(f"{name}: run 3/2", parser, WORLD.format(po="2", saa="1", run="3/2"), "run")
    show(f"{name}: run 1/2 (below 1)", parser, WORLD.format(po="2", saa="1", run="1/2"), "run")

print("== lead 12: blending survival with negative values")
BL = """world B
heredity blending
trait h
survive h -1 -2
start 0:1/2 1:1/2
run 3
end
"""
show("lang_m2: survive h -1 -2 (blending)", L2, BL, "survive_trait")

print("== lead 13: a repeated survival (the block is refused; what is left in parsed)")
REP = WORLD.format(po="2", saa="1", run="3").replace("survive aa 1\n", "survive aa 1\nsurvive aa 1/2\n")
show("lang_m2: survive aa twice", L2, REP, "survive")

print("== lead 14: kind words with repeated spaces")
ACC = """account G gene
kind gene:   two   spaces\there
quantity r(R) = p(R)
claim follows change {q} over F
words:   kept   as  written
end
"""
bs = L2.parse(ACC.format(q="r"))
print("lang_m2: kind words kept as", repr(bs[0].parsed["kinds"]), "words kept as", repr(bs[0].parsed["words"]))

print("== lead 15: a claim over `change`, which the account does not define")
show("lang_m2: claim follows change change", L2, ACC.format(q="change"))
show("lang_m2: claim follows change copies", L2, ACC.format(q="copies"))
show("lang_m2: claim follows change other", L2, ACC.format(q="other"))

print("== lead 49: a one-locus and a two-locus world with a one-allele locus")
show("lang_m4: one locus, one allele", L4, """world W
heredity copying
locus A: A
per-organism 2
survive AA 1
run 3
end
""", "alleles")
TWO = """world W2
heredity copying
locus A: A {a2}
locus B: B b
per-organism 2
survive-across-loci product
recombine A B 1/2
{sa}
survive BB 1
survive Bb 1
survive bb 1
{st}
run 3
end
"""
for label, a2, sa, st in (("two loci, locus A with one allele", "", "survive AA 1", "start A-B 1/2"),
                          ("two loci, two alleles each (control)", "a", "survive AA 1\nsurvive Aa 1\nsurvive aa 1",
                           "start A-B 1/4\nstart A-b 1/4\nstart a-B 1/4")):
    bs = L4.parse(TWO.format(a2=a2, sa=sa, st=st))
    print(f"{'lang_m4: ' + label:58s} reader={bs[0].reader} refusals={[(r.line_no, r.code) for r in bs[0].refusals]}"
          f" loci={(bs[0].parsed or {}).get('loci')}")

print("== lead 52: a run-reading update in an account with no replicator: line")
GR = """account X x
kind x: words
quantity r(R) = p(R)
claim follows change r over F
update: next(R) = run_sum(run_freq(g)*run_survive(g)*run_share(g,R)) / run_sum(run_freq(g)*run_survive(g))
transport: glossary
end
"""
bs = L4.parse(GR)
print(f"{'lang_m4: run_freq in update, no replicator:':58s} reader={bs[0].reader} refusals={[r.code for r in bs[0].refusals]}")
GQ = GR.replace("quantity r(R) = p(R)", "quantity r(R) = run_sum(run_freq(g))").replace(
    "update: next(R) = run_sum(run_freq(g)*run_survive(g)*run_share(g,R)) / run_sum(run_freq(g)*run_survive(g))",
    "update: next(R) = sum(freq(g)*survive(g)*share(g,R)) / sum(freq(g)*survive(g))")
bs = L4.parse(GQ)
print(f"{'lang_m4: run_freq in quantity, no replicator: (control)':58s} reader={bs[0].reader} refusals={[r.code for r in bs[0].refusals]}")

print("== lead 58 (M6): a world with three locus lines and a pass line")
import lang_m6 as L6  # noqa: E402

THREE = """world W3
heredity copying
locus A: A a
locus B: B b
locus C: C c
per-organism 2
pass Aa A 1/2
run 3
end
"""
for name, parser in (("lang_m6", L6), ("lang_m4 (the reader the specification routes it to)", L4)):
    b = parser.parse(THREE)[0]
    print(f"{name:58s} reader={b.reader} refusals={sorted({(r.line_no, r.code) for r in b.refusals}, key=str)}")
