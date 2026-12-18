"""Audit 18, lead 31: each exact law's mean against its moment for M10's three families at the base design, on the
five worlds test_laws_against_the_independent_law uses (G1, G2, N1, N2, H1, kinds renamed by the rule). The test
checks B's tail means only; this prints the largest gap for B, S and Y.

Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/18_leads_on_the_measured_run_and_the_text/scripts/tail_means.py

It writes nothing. About a second. LLM-assisted; 2026-12-18.
"""
from __future__ import annotations

import os
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
FIX = os.path.join(REPO, "tests", "fable_constructor", "fixtures")
for p in (os.path.join(FIX, "m10"), os.path.join(FIX, "m9"), os.path.join(REPO, "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

import calibrate_m10 as K  # noqa: E402
import claim_m10 as C  # noqa: E402
import draws_m10 as D  # noqa: E402
import fill_m10 as F  # noqa: E402
import lang_m9 as L5  # noqa: E402

worlds = {b.id: b for b in L5.parse(open(os.path.join(FIX, "m9", "m9.l5"), encoding="utf-8").read())}
for wid in ("G1", "G2", "N1", "N2", "H1"):
    p = F.parse_one(K.renamed(worlds[wid].text))
    laws = C.Laws(p, D.BASE_DESIGN)
    gaps = {}
    for fam, table, mom in (("B", laws.B, laws.Bmoments), ("S", laws.S, laws.Smoments), ("Y", laws.Y, laws.Ymoments)):
        g = 0.0
        n = 0
        for k, tl in table.items():
            if not hasattr(tl, "mean"):   # None (cross not parented) or "moments" (no exact law)
                continue
            g = max(g, abs(float(tl.mean()) - float(mom[k][0])))
            n += 1
        gaps[fam] = (n, g)
    print(wid, {f: f"{n} laws, largest |mean - moment| {g:.3g}" for f, (n, g) in gaps.items()})
