"""Lead 87 (M8, decision 13a): a problem with two families, one naming a world filed nowhere and one naming a refused
world. Does the report's attribution (m8_driver.refusal_origins) mark the first family's refusal as its own?
Nothing is written. Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/17_leads_on_the_built_milestones/scripts/m8_attribution.py
"""
import os
import sys

FX = os.path.join(os.getcwd(), "tests", "fable_constructor", "fixtures")
sys.path.insert(0, os.path.join(FX, "m8"))
import m8_driver as D  # noqa: E402

L3 = D.L3
TEXT = """world Wr
heredity copying
locus A: A a
per-organism 2
survive AA 1
survive Aa 1
run 3
end

problem P
text: two families
family F1: Wnowhere
family F2: Wr
rivals: G
end
"""
blocks = L3.parse(TEXT)
L3.resolve([("probe", blocks)])
for row in D.refusal_origins(blocks):
    for r in row["refusals"]:
        print(f"{row['block']:3s} {r['code']:22s} reason={r['reason']!r:60s} follows_from={r['follows_from']}")
