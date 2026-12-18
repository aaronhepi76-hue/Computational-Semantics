"""Summaries of sets of drawn records and their comparison under a tolerance table (M9: the 13 specification,
section 6). Language-free and case-free: it reads only a draw's record (broods, survival, years), the design's
counts and the kinds' order, as origin.py reads only payload fields for M4. The record's rules for a draw and a
comparison are in record.py.

Statistic keys: B and V `km|kf|k` (mother's kind, father's kind, kind counted), S `k`, Y `year|k` (years from 1).
Every sum here is an explicit loop, left to right from 0.0, so that a summary does not depend on how a Python version
adds floats.

Writer: the M9 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import math
from typing import Any


def _add(xs) -> float:
    acc = 0.0
    for x in xs:
        acc = acc + x
    return acc


def per_draw(record: dict, kinds: list[str], design: dict) -> dict[str, dict[str, float]]:
    """One draw's statistics: B (a cross's share of kind k among its young), V (the sample variance, divisor
    per_cross - 1, of the cross's brood counts of k), S (survivors over marked)."""
    pc, young, marked = design["broods"]["per_cross"], design["broods"]["young"], design["survival"]["marked"]
    rows: dict[tuple[str, str], list[dict]] = {}
    for km, kf, counts in record["broods"]:
        rows.setdefault((km, kf), []).append(counts)
    B, V = {}, {}
    for km in kinds:
        for kf in kinds:
            rs = rows.get((km, kf), [])
            for k in kinds:
                xs = [float(r.get(k, 0)) for r in rs]
                key = f"{km}|{kf}|{k}"
                B[key] = _add(xs) / (pc * young)
                mean = _add(xs) / len(xs) if xs else 0.0
                V[key] = _add((x - mean) * (x - mean) for x in xs) / (pc - 1) if len(xs) > 1 else 0.0
    S = {k: record["survival"][k] / marked for k in kinds}
    return {"B": B, "V": V, "S": S}


def years_of(record: dict, kinds: list[str]) -> dict[str, float]:
    return {f"{t}|{k}": float(y.get(k, 0)) for t, y in enumerate(record["years"], 1) for k in kinds}


def summaries(records: list[dict], kinds: list[str], design: dict) -> dict[str, Any]:
    """Means and sample standard deviations over N records of every B, V and S statistic; Y from the first record,
    with whether every record has the same years (the `expected` form gives one series in every draw)."""
    per = [per_draw(r, kinds, design) for r in records]
    n = len(per)
    out: dict[str, Any] = {"N": n}
    for fam in ("B", "V", "S"):
        out[fam] = {}
        for key in per[0][fam]:
            xs = [d[fam][key] for d in per]
            mean = _add(xs) / n
            sd = math.sqrt(_add((x - mean) * (x - mean) for x in xs) / (n - 1)) if n > 1 else 0.0
            out[fam][key] = {"mean": mean, "sd": sd}
    ys = [years_of(r, kinds) for r in records]
    out["Y"] = ys[0]
    out["Y_same_in_every_draw"] = all(y == ys[0] for y in ys)
    return out


def sample_sd(values: list[float]) -> float:
    n = len(values)
    mean = _add(values) / n
    return math.sqrt(_add((x - mean) * (x - mean) for x in values) / (n - 1))


def near_boundary(v: float, digits: int, eps: float) -> bool:
    """Whether v lies within eps of a boundary between two values rounded to `digits` decimals."""
    scale = 10 ** digits
    b = (math.floor(v * scale) + 0.5) / scale
    return abs(v - b) <= eps


def compare(a: dict, b: dict, tolerance: dict, years_abs: float, digits: int = 3) -> dict[str, Any]:
    """Section 6.4: every B, V and S statistic within its t (|mean_a - mean_b| <= t; t = 0 asks equal means) and
    every Y value within years_abs. Returns per statistic the means, t, difference and outcome; per family the number
    of statistics, the number outside, those outside where t = 0, and the largest |difference|/t over t > 0; and
    `match`."""
    stats: dict[str, dict] = {}
    fams: dict[str, dict] = {}
    for fam in ("B", "V", "S"):
        stats[fam] = {}
        n_out = n_out0 = 0
        largest = 0.0
        for key in tolerance[fam]:
            t = tolerance[fam][key]["t"]
            ma, mb = a[fam][key]["mean"], b[fam][key]["mean"]
            d = abs(ma - mb)
            out = d > t
            over = (d / t) if t > 0 else None
            stats[fam][key] = {"a": ma, "b": mb, "sd_a": a[fam][key]["sd"], "sd_b": b[fam][key]["sd"], "t": t,
                               "diff": d, "over_t": over, "outside": out}
            n_out += out
            if out and t == 0:
                n_out0 += 1
            if over is not None and over > largest:
                largest = over
        fams[fam] = {"n": len(tolerance[fam]), "outside": n_out, "outside_where_t_is_0": n_out0, "largest_over_t": largest}
    ya, yb = a["Y"], b["Y"]
    keys = sorted(set(ya) | set(yb), key=lambda s: (int(s.split("|")[0]), s))
    ydiff = {k: (abs(ya[k] - yb[k]) if k in ya and k in yb else None) for k in keys}
    y_out = [k for k, d in ydiff.items() if d is None or d > years_abs]
    rounded = [k for k in keys if k in ya and k in yb and round(ya[k], digits) != round(yb[k], digits)]
    # 6.3 (fix round 1, ruling 12): a three-decimal value that differs is outside, unless the second side's (the
    # generator's) value lies within years_abs of a rounding boundary
    rounded_out = [k for k in rounded if not near_boundary(yb[k], digits, years_abs)]
    for k in rounded_out:
        if k not in y_out:
            y_out.append(k)
    largest_y = max((d for d in ydiff.values() if d is not None), default=0.0)
    fams["Y"] = {"n": len(keys), "outside": len(y_out), "largest_diff": largest_y, "rounded_differ": len(rounded),
                 "rounded_outside": len(rounded_out), "abs": years_abs}
    stats["Y"] = {"outside": y_out, "rounded_differ": rounded, "rounded_outside": rounded_out}
    match = all(fams[f]["outside"] == 0 for f in ("B", "V", "S", "Y"))
    return {"families": fams, "statistics": stats, "match": match}
