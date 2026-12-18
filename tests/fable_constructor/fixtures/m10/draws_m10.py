"""M10 draws (14 specification, sections 4.1 to 4.3): records drawn from a sexed world under M10's designs, the kinds
renamed by rule, and the rendering of records as text.

`draw(p, design, seed)` follows M9's section 3.2 exactly (one random.Random(seed), every random number
Fraction(rng.random()), exact categorical draws through runner_m9's own `_Cat` and year weights, the fixed order of
broods, survival, census), with two keys M9 does not read: `broods.crosses` (a list [mother kind, father kind, broods]
used in place of every ordered pair with `per_cross` broods) and `years.which` (a list of years used in place of 1 to
n); and a design may leave out any of its three sections. At the base design its record equals runner_m9.draw's.

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18. It imports runner_m9 and lang_m9 read-only.
"""
from __future__ import annotations

import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
M9 = os.path.join(HERE, "..", "m9")
for _p in (HERE, M9):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import runner_m9 as R  # noqa: E402

DRAWS_VERSION = "draws_m10 1"
BASE_DESIGN = {"broods": {"per_cross": 8, "young": 10, "parents_year": 1}, "survival": {"marked": 1000, "year": 1},
               "years": {"form": "census", "counted": 1000}}
KIND_NAMES = ["moss", "rust", "chalk", "flint"]
CREATURE = ("the fen hoppers of the east pools", "fen hopper")
NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
                10: "ten"}


def draw(p: dict, design: dict, seed: int, law: R.Law | None = None, ser: dict | None = None) -> dict:
    """One record or a refusal ({refused: code, ...}): no_parent, no_hatchling (M9's), series_ended (a census year or
    a parents' or survival year after the series ends)."""
    L = law or R.Law(p)
    ser = ser or R.series(p, L)
    rng = random.Random(seed)
    n_years = len(ser["states"])

    def U() -> Fraction:
        return Fraction(rng.random())

    kinds = L.kinds
    out: dict = {}
    br = design.get("broods")
    if br is not None:
        if br["parents_year"] > n_years:
            return {"refused": "series_ended", "year": br["parents_year"]}
        xp = R._year_weights(L, ser, br["parents_year"])
        adult_cat = {}
        for kd in kinds:
            sts = [s for s in L.states if L.kind_of[s] == kd]
            ws = [xp[s] * L.surv[s] for s in sts]
            adult_cat[kd] = R._Cat(sts, ws) if sum(ws, Fraction(0)) != 0 else None
        crosses = br.get("crosses") or [[km, kf, br["per_cross"]] for km in kinds for kf in kinds]
        young_cat: dict = {}
        broods = []
        for km, kf, nb in crosses:
            for kd in (km, kf):
                if kd not in adult_cat or adult_cat[kd] is None:
                    return {"refused": "no_parent", "kind": kd}
            for _ in range(nb):
                m = adult_cat[km].pick(U())
                f = adult_cat[kf].pick(U())
                if (m, f) not in young_cat:
                    y = L.Y(m, f)
                    young_cat[(m, f)] = R._Cat(L.states, [y[s] for s in L.states])
                c = young_cat[(m, f)]
                counts = {k: 0 for k in kinds}
                for _ in range(br["young"]):
                    counts[L.kind_of[c.pick(U())]] += 1
                broods.append([km, kf, counts])
        out["broods"] = broods
    sv = design.get("survival")
    if sv is not None:
        if sv["year"] > n_years:
            return {"refused": "series_ended", "year": sv["year"]}
        xh = R._year_weights(L, ser, sv["year"])
        survival = {}
        for kd in sv.get("kinds") or kinds:
            sts = [s for s in L.states if L.kind_of[s] == kd]
            ws = [xh[s] for s in sts]
            if not sts or sum(ws, Fraction(0)) == 0:
                return {"refused": "no_hatchling", "kind": kd}
            cat = R._Cat(sts, ws)
            alive = 0
            for _ in range(sv["marked"]):
                s = cat.pick(U())
                if U() < L.surv[s]:
                    alive += 1
            survival[kd] = alive
        out["survival"] = survival
    yr = design.get("years")
    if yr is not None:
        if yr.get("form") != "census":
            raise R.NotRun("design_not_run", "M10 draws the census form only")
        which = yr.get("which") or list(range(1, n_years + 1))
        if any(t > n_years for t in which):
            return {"refused": "series_ended", "year": max(which)}
        years = []
        for t in which:
            cat = R._Cat(L.states, [Fraction(v) for v in ser["states"][t - 1]])
            cnt = {k: 0 for k in kinds}
            for _ in range(yr["counted"]):
                cnt[L.kind_of[cat.pick(U())]] += 1
            years.append(cnt)
        out["years"] = years
        out["which"] = which
    out["extinct_after"] = ser["extinct_after"]
    return {"record": out}


# ------------------------------------------------------------------------------------------------ kind names (4.1)

def kind_order(p: dict) -> list[str]:
    """The world's kinds ordered by their share of the young hatched in year 1 (exact), largest first; ties by the
    order of the shows lines."""
    L = R.Law(p)
    share = L.kind_shares_exact(L.x1)
    return sorted(L.kinds, key=lambda k: (-share[k], L.kinds.index(k)))


def renaming(p: dict) -> dict[str, str]:
    """The world's kind names onto moss, rust, chalk, flint, by kind_order."""
    return {k: KIND_NAMES[i] for i, k in enumerate(kind_order(p))}


def rename_record(rec: dict, m: dict[str, str]) -> dict:
    out = dict(rec)
    if "broods" in rec:
        out["broods"] = [[m[km], m[kf], {m[k]: v for k, v in c.items()}] for km, kf, c in rec["broods"]]
    if "survival" in rec:
        out["survival"] = {m[k]: v for k, v in rec["survival"].items()}
    if "years" in rec:
        out["years"] = [{m[k]: v for k, v in y.items()} for y in rec["years"]]
    return out


def rename_world_text(text: str, m: dict[str, str]) -> str:
    """A world's text with its kind names replaced in its shows lines (the only lines that name kinds)."""
    out = []
    for line in text.split("\n"):
        body, sep, com = line.partition("#")
        w = body.split()
        if w and w[0] == "shows" and len(w) >= 2 and w[1].endswith(":") and w[1][:-1] in m:
            lead = body[:len(body) - len(body.lstrip())]
            body = lead + " ".join(["shows", m[w[1][:-1]] + ":"] + w[2:])
            line = body + (("  " + sep + com) if sep else "")
        out.append(line)
    return "\n".join(out)


def design_with_kinds(design: dict, kinds: list[str]) -> dict:
    """A design whose `crosses` lists name kinds by the records' names; returned unchanged (kept for symmetry)."""
    return design


# ------------------------------------------------------------------------------------------------ rendering (4.3)

def _words(n: int) -> str:
    return NUMBER_WORDS.get(n, str(n))


def render_one(record: dict, design: dict, kinds: list[str], creature: tuple[str, str] = CREATURE,
               heading: str | None = None) -> str:
    lines = [heading or f"RECORDS KEPT ON {creature[0].upper()}", ""]
    lines.append(f"Every {creature[1]} is one of {_words(len(kinds))} kinds, told apart by eye: " + ", ".join(kinds) + ".")
    lines.append("Each young has one mother and one father. Young are counted at hatching.")
    sec = 0
    br = design.get("broods")
    if br is not None:
        sec += 1
        lines.append("")
        lines.append(f"{sec}. Broods. For each brood: the mother's kind, the father's kind, and how many of the "
                     f"{_words(br['young'])}")
        lines.append("   young in the brood were of each kind. Parents were taken from the wild population")
        lines.append(f"   in year {br['parents_year']} of the records.")
        lines.append("")
        lines.append("   mother   father   | " + "  ".join(f"{k:>7}" for k in kinds))
        for km, kf, counts in record["broods"]:
            lines.append(f"   {km:<8} {kf:<8} | " + "  ".join(f"{counts[k]:>7}" for k in kinds))
    sv = design.get("survival")
    if sv is not None:
        sec += 1
        lines.append("")
        lines.append(f"{sec}. Survival. In year {sv['year']} of the records, {sv['marked']} newly hatched young of each "
                     f"kind were marked")
        lines.append("   and followed; the number that lived to breed:")
        for k in kinds:
            if k in record["survival"]:
                lines.append(f"   {k:<8} {record['survival'][k]} of {sv['marked']}")
    yr = design.get("years")
    if yr is not None:
        sec += 1
        lines.append("")
        which = record.get("which") or list(range(1, len(record["years"]) + 1))
        if yr.get("which"):
            lines.append(f"{sec}. The wild population, counted at hatching in years " + ", ".join(str(t) for t in which)
                         + " (one generation a year):")
        else:
            lines.append(f"{sec}. The wild population, counted at hatching each year for {len(which)} years (one "
                         f"generation a year):")
        lines.append(f"   of {yr['counted']} young taken at random each year, the number of each kind.")
        lines.append("   year  | " + "  ".join(f"{k:>7}" for k in kinds))
        for t, v in zip(which, record["years"]):
            lines.append(f"   {t:>4}  | " + "  ".join(f"{v.get(k, 0):>7}" for k in kinds))
    return "\n".join(lines) + "\n"


def render(sets: list[tuple[dict, dict]], kinds: list[str], creature: tuple[str, str] = CREATURE) -> str:
    """One or several record sets (record, design), joined by one empty line; several are headed (i OF m)."""
    if len(sets) == 1:
        return render_one(sets[0][0], sets[0][1], kinds, creature)
    m = len(sets)
    return "\n".join(render_one(r, d, kinds, creature, heading=f"RECORDS KEPT ON {creature[0].upper()} ({i} OF {m})")
                     for i, (r, d) in enumerate(sets, 1))
