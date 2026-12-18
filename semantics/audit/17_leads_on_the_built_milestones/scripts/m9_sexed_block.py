"""Lead 94 (M9): what lang_m6 gives the sexed world G1 (13 specification, as built: "reader label L2 and the refusals
unknown_line ..., not_a_genotype, per_organism (where n != 2) and missing_line"). The test asserts only that
unknown_line is among the codes and that the reader is L2 or L3. Nothing is written. Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/17_leads_on_the_built_milestones/scripts/m9_sexed_block.py
"""
import os
import sys

FX = os.path.join(os.getcwd(), "tests", "fable_constructor", "fixtures")
for d in ("m2", "m4", "m6", "m9"):
    sys.path.insert(0, os.path.join(FX, d))
import lang_m6 as L4  # noqa: E402
import lang_m9 as L5  # noqa: E402

g1 = next(b for b in L5.parse(open(os.path.join(FX, "m9", "m9.l5")).read()) if b.id == "G1")
b = L4.parse(g1.text)[0]
print("reader:", b.reader)
print("codes:", sorted({r.code for r in b.refusals}))
print("unknown_line lines start with:", sorted({(r.line or "").split()[0] for r in b.refusals if r.code == "unknown_line"}))
