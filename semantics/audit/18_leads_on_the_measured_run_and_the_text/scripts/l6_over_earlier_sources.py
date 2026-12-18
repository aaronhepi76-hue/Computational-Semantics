"""Audit 18, lead 29: every statements file filed by M2 to M9 parsed by lang_m10 and by lang_m9, block by block
(content digest and refusal codes), and whether any holds a `claim drawn from` line.

The files are every *.l2, *.l3, *.l4 and *.l5 under tests/fable_constructor/fixtures/m2 to m9, and the statements
text of M8's two reader replies (replies/reader_1.txt, reader_2.txt, read by M8's own statements_text).

Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/18_leads_on_the_measured_run_and_the_text/scripts/l6_over_earlier_sources.py

It writes nothing. LLM-assisted; 2026-12-18.
"""
from __future__ import annotations

import glob
import os
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
FIX = os.path.join(REPO, "tests", "fable_constructor", "fixtures")
for p in (os.path.join(FIX, "m10"), os.path.join(FIX, "m9"), os.path.join(FIX, "m8"), os.path.join(FIX, "m2"),
          os.path.join(REPO, "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

import lang_m10 as L6  # noqa: E402
import lang_m9 as L5  # noqa: E402
import quotes_m8 as Q  # noqa: E402

files = sorted(f for m in ("m2", "m3", "m4", "m5", "m6", "m6b", "m7", "m8", "m9")
               for ext in ("l2", "l3", "l4", "l5") for f in glob.glob(os.path.join(FIX, m, "**", f"*.{ext}"), recursive=True))
texts = [(os.path.relpath(f, REPO), open(f, encoding="utf-8").read()) for f in files]
for r in ("reader_1.txt", "reader_2.txt"):
    p = os.path.join(FIX, "m8", "replies", r)
    texts.append((os.path.relpath(p, REPO) + " (statements text)", Q.statements_text(open(p, encoding="utf-8").read())[0]))

same_all = True
for name, t in texts:
    a, b = L5.parse(t), L6.parse(t)
    da = [(x.id, L5.identity(x), sorted(r.code for r in x.refusals)) for x in a]
    db = [(x.id, L5.identity(x), sorted(r.code for r in x.refusals)) for x in b]
    claim = any(ln.split()[:3] == ["claim", "drawn", "from"] for ln in t.split("\n"))
    same = da == db
    same_all &= same
    print(f"{name}: blocks {len(a)}; lang_m10 gives lang_m9's digests and codes: {same}; a `claim drawn from` line: {claim}")
print("files:", len(texts), "| all the same:", same_all)
