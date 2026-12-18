"""Parts of a sexed world, the world's renaming, first staters, and what each source was shown (14 specification,
sections 11.1 to 11.4).

Parts (11.1), from the parsed content: mechanism parts `units` (n, number of unit sorts), `transmit` (a, b),
`weight.mother` and `weight.father` (the sex's weights over all unit sorts, unstated ones 1, divided by the least; a
part only if not all equal), `egg` (the factor's states and its passing rule as a whole function from a mother's state
to a distribution over the factor's states; a part only if the world has an egg line), `shows` (states to kinds);
values parts `survive` and `start`. A state is compared as the multiset of its units with its factor's state, so that
a renaming of units changes no state's identity but its names.

The world's renaming (11.2): one permutation of the unit sorts' names and one of the factor's state names, applied to
the whole world, with or without the swap of mother and father; kinds are never renamed. S's best renaming onto T,
without the swap and with it: the one under which most of S's mechanism parts equal T's; ties: `shows` equal, then the
identity, then the first in the order the permutations are enumerated. Where the two worlds have different numbers of
unit sorts (or of factor states), only the identity map of names is tried.

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18. It imports runner_m9 and lang_m9 read-only.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction
from itertools import permutations

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (HERE, os.path.join(HERE, "..", "m9")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import lang_m9 as L5  # noqa: E402
import runner_m9 as R  # noqa: E402

PARTS_VERSION = "parts_m10 1"
MECHANISM = ("units", "transmit", "weight.mother", "weight.father", "egg", "shows")
VALUES = ("survive", "start")
SEXES = ("mother", "father")


def _cs(s: str, um: dict, em: dict) -> tuple:
    g, _, e = s.partition("/")
    counts = {}
    for u in g:
        counts[um.get(u, u)] = counts.get(um.get(u, u), 0) + 1
    return (tuple(sorted(counts.items())), em.get(e, e) if e else None)


def parts(p: dict, um: dict | None = None, em: dict | None = None, swap: bool = False) -> dict:
    """The parts of world p with unit names mapped by um, factor state names by em, mother and father swapped if swap."""
    um, em = um or {}, em or {}
    out = {}
    units = p["units"]
    out["units"] = (p["per_organism"], len(units))
    a, b = p["transmit"]["mother"], p["transmit"]["father"]
    out["transmit"] = (b, a) if swap else (a, b)
    for sex in SEXES:
        ws = {u: Fraction(p["weight"][sex].get(u, 1)) for u in units}
        if len(set(ws.values())) > 1:
            lo = min(ws.values())
            key = ("father" if sex == "mother" else "mother") if swap else sex
            out["weight." + key] = frozenset((um.get(u, u), w / lo) for u, w in ws.items())
    if p["egg"]:
        L = R.Law(p)
        rule = frozenset((_cs(m, um, em), tuple(sorted((em.get(e, e), v) for e, v in L.egg_shares(m).items() if v)))
                         for m in p["states"])
        out["egg"] = (frozenset(em.get(e, e) for e in p["egg"]["states"]), rule)
    out["shows"] = frozenset((_cs(s, um, em), k) for k, sts in p["shows"] for s in sts)
    out["survive"] = frozenset((_cs(s, um, em), Fraction(v)) for s, v in p["survive"].items())
    x = L5.start_shares(p)
    out["start"] = frozenset((_cs(s, um, em), v) for s, v in x.items())
    return out


def _maps(S: dict, T: dict):
    us, ut = S["units"], T["units"]
    umaps = [dict(zip(us, perm)) for perm in permutations(ut)] if len(us) == len(ut) else [{}]
    es = S["egg"]["states"] if S["egg"] else []
    et = T["egg"]["states"] if T["egg"] else []
    emaps = [dict(zip(es, perm)) for perm in permutations(et)] if es and len(es) == len(et) else [{}]
    for um in umaps:
        for em in emaps:
            yield um, em


def _is_identity(um: dict, em: dict) -> bool:
    return all(k == v for k, v in um.items()) and all(k == v for k, v in em.items())


def best_renaming(S: dict, T: dict, swap: bool) -> dict:
    tp = parts(T)
    best, key = None, None
    for i, (um, em) in enumerate(_maps(S, T)):
        sp = parts(S, um, em, swap)
        eq = [k for k in MECHANISM if k in sp and sp.get(k) == tp.get(k)]
        k = (len(eq), sp["shows"] == tp["shows"], _is_identity(um, em) and not swap, -i)
        if key is None or k > key:
            best, key = {"units": um, "egg": em, "swap": swap, "equal": eq}, k
    return best


def compare(S: dict, T: dict) -> dict:
    """For each mechanism part of S or of T: `itself`, `renaming`, `swapped` (only with the sexes swapped) or None
    (a part of T is compared as one of S is: audit 18, lead 25), with the renamings used."""
    tp = parts(T)
    ident = parts(S)
    b0, b1 = best_renaming(S, T, False), best_renaming(S, T, True)
    out = {}
    for k in MECHANISM:
        if k not in ident and k not in tp:
            continue
        if ident.get(k) == tp.get(k):
            out[k] = "itself"
        elif k in b0["equal"]:
            out[k] = "renaming"
        elif (SWAPPED_NAME.get(k, k) if k in ident else k) in b1["equal"]:
            # a part of T alone is `swapped` when S's part in the other sex, swapped, equals it
            out[k] = "swapped"
        else:
            out[k] = None
    return {"parts": out, "renaming": {"units": b0["units"], "egg": b0["egg"]},
            "renaming_swapped": {"units": b1["units"], "egg": b1["egg"]}}


SWAPPED_NAME = {"weight.mother": "weight.father", "weight.father": "weight.mother"}
RANK = {"itself": 3, "renaming": 2, "swapped": 1, None: 0}


def shown(part: str, S: dict, worlds: list[dict]) -> str | None:
    """The best of `itself`, `renaming`, `swapped` over the worlds shown, or None (shown to no source)."""
    best = None
    for T in worlds:
        c = compare(S, T)["parts"].get(part)
        if RANK[c] > RANK[best]:
            best = c
    return best


def part_lines(text: str) -> dict[str, list[int]]:
    """The block-relative line numbers (1 = header) each mechanism part is made of."""
    out: dict[str, list[int]] = {k: [] for k in MECHANISM}
    for n, ln in enumerate(text.split("\n"), 1):
        w = ln.split("#", 1)[0].split()
        if not w:
            continue
        if w[0] in ("locus", "per-organism"):
            out["units"].append(n)
        elif w[0] == "transmit":
            out["transmit"].append(n)
        elif w[0] == "weight" and len(w) >= 2 and w[1] in SEXES:
            out["weight." + w[1]].append(n)
        elif w[0] in ("egg", "egg-pass"):
            out["egg"].append(n)
        elif w[0] == "shows":
            out["shows"].append(n)
    return out


def first_stater(node: str, part: str, nodes: dict, reading: str) -> dict:
    """11.3: follow a world back to the first stater of one of its mechanism parts. `nodes` maps an id to
    {kind: reader|fill|operator, source, operator, p, text, proposer, round, from_words: {reading: set of lines},
    earlier_only: {reading: set of lines}, round1_worlds: [ids]}."""
    nd = nodes[node]
    if nd["kind"] == "operator":
        src = nodes[nd["source"]]
        if parts(src["p"]).get(part) == parts(nd["p"]).get(part) and part in parts(nd["p"]):
            return first_stater(nd["source"], part, nodes, reading)
        return {"stater": "operator", "operator": nd["operator"], "world": node}
    if nd["kind"] == "fill":
        return first_stater(nd["source"], part, nodes, reading)
    lines = part_lines(nd["text"]).get(part, [])
    fw = nd["from_words"][reading]
    worded = [n for n in lines if n in fw]
    if not lines or not worded:
        return {"stater": "reader", "world": node}
    if len(worded) < len(lines):
        return {"stater": "mixed", "proposer": nd["proposer"], "round": nd["round"], "world": node}
    if nd["round"] == 2:
        if all(n in nd.get("earlier_only", {}).get(reading, set()) for n in worded):
            return {"stater": "proposer", "proposer": nd["proposer"], "round": 1, "world": node}
        for wid in nd.get("round1_worlds", []):
            w1 = nodes[wid]
            c = compare(nd["p"], w1["p"])["parts"].get(part)
            l1 = part_lines(w1["text"]).get(part, [])
            if c in ("itself", "renaming") and l1 and all(n in w1["from_words"][reading] for n in l1):
                return {"stater": "proposer", "proposer": nd["proposer"], "round": 1, "world": node}
    return {"stater": "proposer", "proposer": nd["proposer"], "round": nd["round"], "world": node}
