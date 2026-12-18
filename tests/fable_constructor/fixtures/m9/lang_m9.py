"""M9 parser: L5, as specified in semantics/spec/06_constructor_bridge/13_m9_world_lines_specification.md, section 2.

L5 is L4 (lang_m6) with the sexed world. A whole source is read by lang_m6.parse, so every block keeps the line
numbers, reader label, refusals and content lang_m6 gives it; then each `world` block with a line whose first word is
`sexes` is read again here, in its place: its refusals and parsed content are cleared and L5's are put there, with
reader label `L5`. (lang_m6 hands such a block to lang_m2.parse_world, which refuses its new lines as `unknown_line`;
that reading is discarded.) References resolve as L2 resolves them, over every source, in filing order.

Refusal reasons say what was not read and why; they do not list the language's forms (M2 decision 8).

Fixture code. It imports lang_m6 and lang_m2 read-only. Writer: the M9 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import os
import re
import sys
from fractions import Fraction
from itertools import combinations_with_replacement
from typing import Any

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "m6"), os.path.join(HERE, "..", "m4"), os.path.join(HERE, "..", "m2")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import lang_m2 as L2  # noqa: E402
import lang_m6 as L4  # noqa: E402

PARSER_VERSION = "lang_m9 1"
READER = "L5"
Block = L2.Block
UNIT = re.compile(r"^[A-Za-z]$")
SEXES = ("mother", "father")

identity = L2.identity
content_of = L2.content_of
_content = L2._content
_plain = L2._plain
_num = L2._num


def is_sexed(b: Block) -> bool:
    """Section 2.1: a world block with a line (comments removed) whose first word is `sexes`."""
    return b.kind == "world" and any(s.split()[0] == "sexes" for _n, s in b.lines)


def parse(src: str) -> list[Block]:
    """Parse one source: lang_m6.parse, then each sexed world read again by L5's reader in its place."""
    blocks = L4.parse(src)
    for b in blocks:
        if is_sexed(b):
            # keep a refusal the splitter made (no_end): it is not lang_m2.parse_world's reading
            kept = [r for r in b.refusals if r.code == "no_end"]
            b.refusals = list(kept)
            b.parsed = {}
            b.reader = READER
            parse_sexed(b)
    return blocks


def resolve(sources: list[tuple[str, list[Block]]]) -> None:
    L2.resolve(sources)


def genotypes(units: list[str], n: int) -> list[str]:
    return ["".join(g) for g in combinations_with_replacement(units, n)]


def states_of(units: list[str], n: int, egg: dict | None) -> list[str]:
    """Section 2.3: genotypes in combinations_with_replacement order; with an egg factor, genotype outer and F's
    states inner, written `<genotype>/<F state>`."""
    gs = genotypes(units, n)
    if not egg:
        return gs
    return [f"{g}/{e}" for g in gs for e in egg["states"]]


# ------------------------------------------------------------------------------------------------ the sexed world

def parse_sexed(b: Block) -> None:
    p: dict[str, Any] = {"weight": {"mother": {}, "father": {}}, "egg": None, "egg_pass": {}, "survive": {},
                         "start": {}, "shows": [], "transmit": {}}
    seen: set = set()
    deferred: list[tuple[int, str, list[str], Any]] = []     # lines naming units or states, checked at the end

    def once(n: int, s: str, key: Any) -> bool:
        if key in seen:
            b.refuse(n, s, "second_line", "this line restates one already read in the block")
            return False
        seen.add(key)
        return True

    def out_of_range(n: int, s: str, what: str) -> None:
        b.refuse(n, s, "value_out_of_range", f"{what} is outside its range")

    locus_lines = 0
    for n, s in b.lines:
        w = s.split()
        k = w[0]
        try:
            if k == "sexes":
                if w == ["sexes", "female", "male"]:
                    if once(n, s, "sexes"):
                        p["sexes"] = ["female", "male"]
                else:
                    b.refuse(n, s, "unknown_line", "this `sexes` line is not read: its words name no two sexes read here")
            elif k == "heredity" and len(w) == 2 and w[1] == "copying":
                if once(n, s, "heredity"):
                    p["heredity"] = "copying"
            elif k == "heredity" and len(w) == 2 and w[1] == "blending":
                b.refuse(n, s, "sexed_not_run", "blending heredity is not run in a sexed world")
            elif k == "locus" and len(w) >= 3 and w[1].endswith(":") and len(w[1]) > 1:
                locus_lines += 1
                if locus_lines > 1:
                    b.refuse(n, s, "sexed_one_locus", "a sexed world has one locus; the first locus line is used")
                    continue
                units = w[2:]
                if not (2 <= len(units) <= 4 and all(UNIT.match(u) for u in units) and len(set(units)) == len(units)):
                    b.refuse(n, s, "unit_name", "the units of a sexed world are two to four different one-letter names")
                    continue
                if once(n, s, "locus"):
                    p["locus"], p["units"] = w[1][:-1], units
            elif k == "per-organism" and len(w) == 2:
                v = _num(w[1])
                if v.denominator != 1 or not 1 <= v <= 6:
                    out_of_range(n, s, f"a count of units per individual, {v},")
                elif once(n, s, "per_organism"):
                    p["per_organism"] = int(v)
            elif k == "transmit" and len(w) == 3:
                if w[1] not in SEXES:
                    b.refuse(n, s, "unknown_line", f"`transmit {w[1]}` is not read: `{w[1]}` is not a parent")
                    continue
                v = _num(w[2])
                if v.denominator != 1 or v < 0:
                    out_of_range(n, s, f"a number of units passed, {v},")
                elif once(n, s, ("transmit", w[1])):
                    p["transmit"][w[1]] = int(v)
            elif k == "weight" and len(w) == 4:
                if w[1] not in SEXES:
                    b.refuse(n, s, "unknown_line", f"`weight {w[1]}` is not read: `{w[1]}` is not a parent")
                    continue
                v = _num(w[3])
                if v <= 0:
                    out_of_range(n, s, f"a weight, {v},")
                elif once(n, s, ("weight", w[1], w[2])):
                    deferred.append((n, s, w, v))
            elif k == "egg" and len(w) >= 3 and w[1].endswith(":") and len(w[1]) > 1:
                sts = w[2:]
                if not (2 <= len(sts) <= 4 and len(set(sts)) == len(sts) and all("/" not in x for x in sts)):
                    out_of_range(n, s, f"an egg factor of {len(sts)} state(s), or states not all different names,")
                elif once(n, s, "egg"):
                    p["egg"] = {"name": w[1][:-1], "states": sts}
            elif k == "egg-pass" and len(w) == 4:
                v = _num(w[3])
                if not 0 <= v <= 1:
                    out_of_range(n, s, f"a share, {v},")
                else:
                    deferred.append((n, s, w, v))
            elif k == "shows" and len(w) >= 3 and w[1].endswith(":") and len(w[1]) > 1:
                deferred.append((n, s, w, None))
            elif k == "survive" and len(w) == 3:
                v = _num(w[2])
                if not 0 <= v <= 1:
                    out_of_range(n, s, f"a survival chance, {v},")
                else:
                    deferred.append((n, s, w, v))
            elif k == "start" and len(w) == 3:
                v = _num(w[2])
                if not 0 <= v <= 1:
                    out_of_range(n, s, f"a start share, {v},")
                else:
                    deferred.append((n, s, w, v))
            elif k == "years" and len(w) == 2:
                v = _num(w[1])
                if v.denominator != 1 or v < 1:
                    out_of_range(n, s, f"a number of years, {v},")
                elif once(n, s, "years"):
                    p["years"] = int(v)
            elif k == "pass":
                b.refuse(n, s, "sexed_not_run", "a `pass` line is not read in a sexed world: transmission there is stated otherwise")
            else:
                b.refuse(n, s, "unknown_line", f"`{k}` with {len(w) - 1} word(s) after it is not read as a line of a sexed world")
        except (ValueError, ZeroDivisionError) as e:
            b.refuse(n, s, "number_not_read", f"a number could not be read ({e})")

    # required slots (a refused line leaves its slot empty)
    for key, what in (("sexes", "sexes"), ("heredity", "heredity"), ("locus", "locus"), ("per_organism", "per-organism"),
                      ("years", "years")):
        if key not in p:
            b.refuse(None, None, "missing_line", f"missing: a `{what}` line that could be read")
    for sex in SEXES:
        if sex not in p["transmit"]:
            b.refuse(None, None, "missing_line", f"missing: a `transmit {sex}` line that could be read")
    if "per_organism" in p and len(p["transmit"]) == 2 and sum(p["transmit"].values()) != p["per_organism"]:
        b.refuse(None, None, "transmit_sum", f"the units passed by mother and father do not sum to {p['per_organism']}")

    units = p.get("units")
    known = units is not None and "per_organism" in p
    states = states_of(units, p["per_organism"], p["egg"]) if known else None
    egg_states = p["egg"]["states"] if p["egg"] else None
    key_form = None
    listed: dict[str, str] = {}

    for n, s, w, v in deferred:
        k = w[0]
        if k == "weight":
            if units is None:
                continue        # the locus is not read: units are not checked (decision 18)
            if w[2] not in units:
                b.refuse(n, s, "not_an_allele", f"`{w[2]}` is not a unit of the locus")
            elif p["transmit"].get(w[1]) == 0:
                b.refuse(n, s, "weight_not_used", f"the {w[1]} passes no unit, so a weight in that sex is not used")
            else:
                p["weight"][w[1]][w[2]] = v
        elif k == "egg-pass":
            if egg_states is None:
                b.refuse(n, s, "not_an_egg_state", "an egg-pass line in a world with no egg factor read")
                continue
            if states is None:
                continue
            key, st = w[1], w[2]
            form = "egg" if key in egg_states else ("whole" if key in states else None)
            if form is None:
                b.refuse(n, s, "not_a_state", f"`{key}` is neither a state of the egg factor nor a state of the world")
            elif st not in egg_states:
                b.refuse(n, s, "not_an_egg_state", f"`{st}` is not a state of the egg factor")
            elif key_form is not None and form != key_form:
                b.refuse(n, s, "egg_keys_mixed", "this line's key is of the other form than the world's first egg-pass line")
            elif once(n, s, ("egg_pass", key, st)):
                key_form = form
                p["egg_pass"].setdefault(key, {})[st] = v
        elif k == "shows":
            if states is None:
                continue
            kind, sts = w[1][:-1], w[2:]
            bad = [x for x in sts if x not in states]
            if bad:
                b.refuse(n, s, "not_a_state", f"{', '.join(bad)}: not a state of this world")
            elif kind in [kd for kd, _ in p["shows"]] or any(x in listed for x in sts) or len(set(sts)) != len(sts):
                b.refuse(n, s, "second_line", "this line names a kind or a state an earlier line has named")
            else:
                for x in sts:
                    listed[x] = kind
                p["shows"].append([kind, [x for x in states if x in sts]])
        elif k in ("survive", "start"):
            if states is None:
                continue
            if w[1] not in states:
                b.refuse(n, s, "not_a_state", f"`{w[1]}` is not a state of this world")
            elif once(n, s, (k, w[1])):
                p[k][w[1]] = v

    if states is not None:
        p["states"] = states
        p["kinds"] = [kd for kd, _ in p["shows"]]
        for x in states:
            if x not in listed:
                b.refuse(None, None, "missing_line", f"missing: {x} in a `shows` line that could be read")
        for x in states:
            if x not in p["survive"]:
                b.refuse(None, None, "missing_line", f"missing: a survival of {x} that could be read")
        stated = set(p["start"])
        if stated | {states[-1]} != set(states) and stated != set(states):
            for x in states[:-1]:
                if x not in stated:
                    b.refuse(None, None, "missing_line", f"missing: a start share of {x} that could be read")
        total = sum(p["start"].values(), Fraction(0))
        if (stated == set(states) and total != 1) or total > 1:
            b.refuse(None, None, "value_out_of_range", f"the start shares sum to {total}")
        for key, shares in p["egg_pass"].items():
            if sum(shares.values(), Fraction(0)) != 1:
                b.refuse(None, None, "value_out_of_range", f"the egg-pass shares of {key} sum to {sum(shares.values(), Fraction(0))}")
    b.parsed = p


# ------------------------------------------------------------------------------------------------ helpers

def parse_identity(text: str) -> str:
    """What replay is handed: the content digest of a statement's text, parsed alone."""
    bs = parse(text)
    return identity(bs[0]) if len(bs) == 1 else "not one block"


def start_shares(p: dict) -> dict[str, Fraction]:
    """The start x_1 over states: the stated shares, the last state's as 1 minus the others when it is not stated."""
    x = {s: p["start"].get(s, Fraction(0)) for s in p["states"]}
    last = p["states"][-1]
    if last not in p["start"]:
        x[last] = 1 - sum((v for s, v in p["start"].items()), Fraction(0))
    return x


__all__ = ["PARSER_VERSION", "READER", "parse", "resolve", "identity", "parse_identity", "is_sexed", "states_of",
           "start_shares", "_content", "_plain"]
