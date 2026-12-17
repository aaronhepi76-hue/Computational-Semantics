"""M1 fixture: reading (r1), whether the returned witness is some world's state (decision 11 of
04_m1_fixture_specification.md). (r2) and (r3) are asked of the checker in compile_b.py (decision 12)."""
from __future__ import annotations

from fractions import Fraction

STATE = ("p0", "sAA", "sAa", "saa", "t")


def implied_t(pt: dict) -> Fraction | None:
    """The passing share the copying update needs at the point; None if any input is missing or the
    heterozygote term is zero (then t is free)."""
    if not all(k in pt for k in ("p0", "p1", "sAA", "sAa", "saa")):
        return None
    p = pt["p0"]
    den = 2 * p * (1 - p) * pt["sAa"]
    if den == 0:
        return None
    m = p * p * pt["sAA"] + 2 * p * (1 - p) * pt["sAa"] + (1 - p) * (1 - p) * pt["saa"]
    return (pt["p1"] * m - p * p * pt["sAA"]) / den


def r1(ce: dict | None, port_map: dict[str, str], model_reads_t: bool, worlds: dict[str, dict[str, str]],
       constants: dict[str, str] | None = None) -> dict:
    """ce: the cell's counterexample (decision 8). port_map: candidate port -> target port. worlds: world id ->
    state (target names -> value). constants: state values written into the compiled relations as constants
    (compile (a) only); they count as carried by both sides."""
    if not ce or ce.get("kind") != "F1Counterexample":
        return {"value": None, "why": "not asked: no F1 witness"}
    if ce.get("direction") == "empty_anchor":
        return {"value": False, "why": "no state witness (empty anchor)"}
    pt: dict[str, Fraction] = {}
    for k, v in (constants or {}).items():
        pt[k] = Fraction(v)
    for k, v in (ce.get("y") or {}).items():
        pt[port_map.get(k, k)] = Fraction(v)
    conflicts = []
    for k, v in (ce.get("z") or {}).items():
        if k in pt and pt[k] != Fraction(v):
            conflicts.append(f"{k}: model side {pt[k]}, target side {Fraction(v)}")
        pt[k] = Fraction(v)
    if not pt:
        return {"value": False, "why": "no state witness (no port values)"}
    holder = "target" if ce.get("direction") == "forward" else "model"
    holder_reads_t = True if holder == "target" else model_reads_t
    carried = [k for k in STATE if k in pt]
    it = None if "t" in pt else implied_t(pt)
    matches, misses = [], {}
    for w, st in worlds.items():
        why = []
        for k in STATE:
            if k in pt:
                if pt[k] != Fraction(st[k]):
                    why.append(f"{k} = {pt[k]} (world {st[k]})")
            elif k == "t":
                if holder_reads_t and it is not None and it != Fraction(st["t"]):
                    why.append(f"t needed by the {holder} side = {it} (world {st['t']})")
        p = pt.get("p0")
        if p is not None and not (0 < p < 1):
            why.append(f"p0 = {p} not in (0, 1)")
        if why:
            misses[w] = why
        else:
            matches.append(w)
    return {"value": bool(matches), "worlds": matches, "holder": holder, "carried": carried,
            "t_needed": None if it is None else str(it), "conflicts": conflicts,
            "why_not": None if matches else misses}


def r1_model_side(ce: dict | None, port_map: dict[str, str], worlds: dict[str, dict[str, str]],
                  constants: dict[str, str] | None = None) -> dict:
    """Reading (r1'), decision 11 after the review: the point is the model side alone (mapped to target names,
    with compile (a)'s constants); a state variable it does not carry is free; compared with every world."""
    if not ce or ce.get("kind") != "F1Counterexample":
        return {"value": None, "why": "not asked: no F1 witness"}
    if ce.get("direction") == "empty_anchor":
        return {"value": False, "why": "no state witness (empty anchor)"}
    pt = {k: Fraction(v) for k, v in (constants or {}).items()}
    for k, v in (ce.get("y") or {}).items():
        pt[port_map.get(k, k)] = Fraction(v)
    if not pt:
        return {"value": False, "why": "no state witness (no port values)"}
    matches, misses = [], {}
    for w, st in worlds.items():
        why = [f"{k} = {pt[k]} (world {st[k]})" for k in STATE if k in pt and pt[k] != Fraction(st[k])]
        p = pt.get("p0")
        if p is not None and not (0 < p < 1):
            why.append(f"p0 = {p} not in (0, 1)")
        if why:
            misses[w] = why
        else:
            matches.append(w)
    return {"value": bool(matches), "worlds": matches, "carried": [k for k in STATE if k in pt],
            "why_not": None if matches else misses}
