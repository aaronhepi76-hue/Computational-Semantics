"""Writes set_m6b.l2, the worlds M6b searches, from section 2 of
semantics/spec/06_constructor_bridge/10_m6b_separating_world_search_specification.md: the one-locus grid (243
worlds), the one-line changes of W5 and Wc that are not grid worlds (8 each), the one-line changes of W6 (9, and one
that L2 refuses), and the problem block P6b naming the sets. The test runs it again and compares the bytes.

Fixture code. Imports nothing from the repository. Writer: the M6b build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "set_m6b.l2")

SURV = ["1/2", "7/10", "1"]
PASS = ["absent", "11/20", "9/10"]
START = ["1/20", "1/10", "1/2"]
LINES = [("DD", SURV), ("Dd", SURV), ("dd", SURV), ("pass", PASS), ("start", START)]

# the tie worlds whose one-line changes are listed (section 2.2), with W6's lines the grid gives no values for
TIE = {
    "W0": {"DD": "1", "Dd": "1", "dd": "1", "pass": "absent", "start": "1/10"},
    "W1": {"DD": "1/2", "Dd": "1", "dd": "1", "pass": "absent", "start": "1/10"},
    "W5": {"DD": "7/10", "Dd": "1", "dd": "4/5", "pass": "absent", "start": "1/10"},
    "Wc": {"DD": "1/100", "Dd": "1", "dd": "1", "pass": "absent", "start": "1/10"},
    "W6": {"DD": "1/2", "Dd": "1", "dd": "1", "pass": "9/10", "start": "1/10"},
}
CHANGED = ["W5", "Wc", "W6"]          # W0 to W4's changes are all grid worlds (section 2.2)


def grid() -> list[tuple[str, dict]]:
    out = []
    for i, (a, b, c, p, s) in enumerate(product(SURV, SURV, SURV, PASS, START)):
        out.append((f"g{i + 1:03d}", {"DD": a, "Dd": b, "dd": c, "pass": p, "start": s}))
    return out


def in_grid(v: dict) -> bool:
    return all(v[k] in vals for k, vals in LINES)


def same(a: str, b: str) -> bool:
    if "absent" in (a, b):
        return a == b
    return Fraction(a) == Fraction(b)


def changes(t: str) -> list[tuple[str, dict, str]]:
    base = TIE[t]
    out = []
    for k, vals in LINES:
        for v in vals:
            if same(base[k], v):
                continue
            nv = dict(base, **{k: v})
            out.append((f"{t}_{k}_{v.replace('/', '_')}", nv, f"{t} with `{k}` changed from {base[k]} to {v}"))
    return out


def world_text(wid: str, v: dict, comment: str, three: bool = False) -> str:
    lines = [f"world {wid}  # {comment}", "  heredity copying", "  locus A: D d e" if three else "  locus A: D d",
             "  per-organism 2", f"  survive DD {v['DD']}", f"  survive Dd {v['Dd']}"]
    if three:
        lines.append("  survive De 1")
    lines.append(f"  survive dd {v['dd']}")
    if three:
        lines += ["  survive de 11/10", "  survive ee 6/5"]
    if v["pass"] != "absent":
        lines.append(f"  pass Dd D {v['pass']}")
    lines.append(f"  start D {v['start']}")
    if three:
        lines.append("  start d 8/10")
    lines += ["  run 40", "end"]
    return "\n".join(lines)


def sets() -> dict:
    """The worlds of each set, in the set's order (section 2.3), and the refused change."""
    g = [w for w, _ in grid()]
    extra = {t: [(w, v) for w, v, _ in changes(t) if t == "W6" or not in_grid(v)] for t in CHANGED}
    w5 = [w for w, _ in extra["W5"]]
    wc = [w for w, _ in extra["Wc"]]
    w6 = [w for w, _ in extra["W6"] if w != "W6_start_1_2"]
    return {"S_GO": g + w5, "S_ck": [w for w in g if w != "g236"] + w5 + wc, "S_OOb": g + w5 + w6, "S_gl1": list(g),
            "refused": ["W6_start_1_2"]}


def text() -> str:
    head = ["# M6b: the worlds searched (10_m6b_separating_world_search_specification.md, section 2), written out by",
            "# make_set.py. Written by the M6b build agent (a model) from M6b's text before any M6b code ran. Every",
            "# world here is a conjecture, unadmitted (M2 specification, decision 12a).", ""]
    blocks = []
    for wid, v in grid():
        blocks.append(world_text(wid, v, "grid: DD {DD}, Dd {Dd}, dd {dd}, pass {pass}, start {start}".format(**v)))
    for t in CHANGED:
        for wid, v, why in changes(t):
            if t != "W6" and in_grid(v):
                continue
            note = why + (" (refused: the start shares sum above 1)" if wid == "W6_start_1_2" else "")
            blocks.append(world_text(wid, v, note, three=(t == "W6")))
    s = sets()
    prob = ["problem P6b",
            "  text: does any world of a set filed first give two accounts that tie on every stated world different verdicts"]
    for name in ("S_GO", "S_ck", "S_OOb", "S_gl1"):
        prob.append(f"  family {name}: " + " ".join(s[name]))
    prob += ["  rivals: G O Ob Gu O_anch Gl Gh", "end"]
    return "\n".join(head) + "\n" + "\n\n".join(blocks + ["\n".join(prob)]) + "\n"


if __name__ == "__main__":
    data = text().encode("utf-8")
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        sys.exit(0 if open(OUT, "rb").read() == data else 1)
    with open(OUT, "wb") as f:
        f.write(data)
