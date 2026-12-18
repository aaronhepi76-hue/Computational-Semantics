"""M10's fill rule (14 specification, section 8, decision 19): numbers a reader's world does not take from words,
filled from a record set.

`fill(text, from_words, rec, design)` takes one sexed world's block text, the set of its line numbers (1-based within
the text) that come from words under a reading of "found", and a record set with its design; it returns the filled
text, the lines replaced and the kinds whose survival the fill could not keep (`not_kept`) or meet (`not_met`), or
None where nothing is replaced. Every line that comes from words is kept. Start is filled first (so that survival is
weighted by the filled world's year-1 shares, which the claim's S law reads):

- start: t_k = the record's year-1 count of kind k over the number counted. Lines from words keep their shares (the
  unstated last state counts as a line not from words); for each kind with a state not from words, those states share
  max(t_k - the kind's shares from words, 0) in proportion to W's own shares (equally where those are all 0); then
  every share not from words is scaled by one factor so that all shares sum to 1. A kind whose shares from words
  exceed t_k is `not_met`.
- survival: q_k = the record's survivors of kind k over marked. States of k whose lines come from words keep their
  chances; the others keep W's ratios among them and are scaled by one factor so that the kind's survival, weighted
  by the filled world's year-1 shares within k (equally where those are all 0), is q_k. A chance above 1 is set to 1
  and the factor solved again for the rest (`not_kept`); where the target cannot be reached the others are set to the
  bound (0 or 1) and the kind is `not_met`.

`round_to` (an integer d) rounds t_k and q_k to the nearest 1/d first: the criterion table's stand-in for a reader who
writes the records' numbers by eye (section 10.2, K1).

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18. It imports lang_m9 read-only.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (HERE, os.path.join(HERE, "..", "m9")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import lang_m9 as L5  # noqa: E402

FILL_VERSION = "fill_m10 1"


def _frac(q: Fraction) -> str:
    q = Fraction(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _round(q: Fraction, d: int | None) -> Fraction:
    if not d:
        return q
    return Fraction(round(q * d), d)


def parse_one(text: str) -> dict | None:
    bs = L5.parse(text)
    if len(bs) != 1 or bs[0].refusals or not L5.is_sexed(bs[0]):
        return None
    return bs[0].parsed


def _line_of(text: str) -> dict[tuple[str, str], int]:
    """(kind of line, state) -> line number for survive and start lines."""
    out = {}
    for n, line in enumerate(text.split("\n"), 1):
        w = line.split("#", 1)[0].split()
        if len(w) == 3 and w[0] in ("survive", "start"):
            out[(w[0], w[1])] = n
    return out


def _scale(states: list[str], fixed: dict[str, Fraction], own: dict[str, Fraction], weights: dict[str, Fraction],
           target: Fraction) -> tuple[dict[str, Fraction], str | None]:
    """Survival of one kind: free states keep `own` ratios, scaled so that the weighted mean is `target`; capped at 1
    with the factor solved again for the rest. Returns the free states' values and None, 'not_kept' or 'not_met'."""
    W = sum((weights[s] for s in states), Fraction(0))
    if W == 0:
        weights = {s: Fraction(1) for s in states}
        W = Fraction(len(states))
    free = [s for s in states if s not in fixed]
    need = target * W - sum((weights[s] * fixed[s] for s in fixed), Fraction(0))
    base = {s: own[s] for s in free}
    if all(base[s] == 0 for s in free):
        base = {s: Fraction(1) for s in free}
    capped: set = set()
    flag = None
    while True:
        rest = [s for s in free if s not in capped]
        got = need - sum((weights[s] for s in capped), Fraction(0))
        den = sum((weights[s] * base[s] for s in rest), Fraction(0))
        if not rest:
            return {s: Fraction(1) for s in free}, "not_met"
        if den == 0:
            # the free states carry no weight: their values do not change the kind's survival, so a target the
            # others miss is not met (audit 18, lead 11)
            return {s: min(base[s], Fraction(1)) for s in free}, ("not_met" if got != 0 else flag)
        c = got / den
        if c < 0:
            return {**{s: Fraction(0) for s in rest}, **{s: Fraction(1) for s in capped}}, "not_met"
        over = [s for s in rest if c * base[s] > 1]
        if not over:
            return {**{s: c * base[s] for s in rest}, **{s: Fraction(1) for s in capped}}, flag
        capped |= set(over)
        flag = "not_kept"


def fill(text: str, from_words: set[int], rec: dict, design: dict, round_to: int | None = None,
         new_id: str | None = None) -> dict | None:
    p = parse_one(text)
    if p is None:
        return None
    lines = text.split("\n")
    where = _line_of(text)
    states, kinds = p["states"], p["kinds"]
    kind_of = {s: k for k, sts in p["shows"] for s in sts}
    if set(kinds) != set(rec.get("survival", {})) or not rec.get("years") or set(kinds) != set(rec["years"][0]):
        return None
    # what comes from words
    surv_words = {s for s in states if where.get(("survive", s)) in from_words}
    start_words = {s for s in states if where.get(("start", s)) in from_words}
    if surv_words == set(states) and start_words == set(states):
        return None
    x_own = L5.start_shares(p)
    # ---------------- start
    counted = sum(rec["years"][0].values())
    t = {k: _round(Fraction(rec["years"][0][k], counted), round_to) for k in kinds}
    new_start = {s: Fraction(p["start"][s]) for s in start_words}
    not_met, not_kept = [], []
    free_start = {}
    for k in kinds:
        sts = [s for s in states if kind_of[s] == k]
        fixed = sum((new_start[s] for s in sts if s in new_start), Fraction(0))
        free = [s for s in sts if s not in new_start]
        if fixed > t[k]:
            not_met.append({"line": "start", "kind": k})
        if not free:
            continue
        share = max(t[k] - fixed, Fraction(0))
        own = {s: x_own[s] for s in free}
        tot = sum(own.values(), Fraction(0))
        for s in free:
            free_start[s] = share * (own[s] / tot if tot else Fraction(1, len(free)))
    fixed_all = sum(new_start.values(), Fraction(0))
    free_all = sum(free_start.values(), Fraction(0))
    if free_start:
        f = (1 - fixed_all) / free_all if free_all else Fraction(0)
        if free_all == 0:
            for s in free_start:
                free_start[s] = (1 - fixed_all) / len(free_start)
        else:
            for s in free_start:
                free_start[s] = free_start[s] * f
    new_start.update(free_start)
    # ---------------- survival
    marked = (design.get("survival") or {}).get("marked") or None
    new_surv = {s: Fraction(p["survive"][s]) for s in states}
    filled_surv = []
    for k in kinds:
        sts = [s for s in states if kind_of[s] == k]
        free = [s for s in sts if s not in surv_words]
        if not free:
            continue
        m = marked or 1000
        q = _round(Fraction(rec["survival"][k], m), round_to)
        fixed = {s: new_surv[s] for s in sts if s in surv_words}
        vals, flag = _scale(sts, fixed, {s: new_surv[s] for s in sts}, {s: new_start[s] for s in sts}, q)
        new_surv.update(vals)
        filled_surv += free
        if flag == "not_kept":
            not_kept.append(k)
        elif flag == "not_met":
            not_met.append({"line": "survive", "kind": k})
    # ---------------- write the text
    replaced = []
    out = []
    end_at = max(i for i, ln in enumerate(lines) if ln.split("#", 1)[0].strip() == "end")
    indent = "  "
    for n, ln in enumerate(lines, 1):
        w = ln.split("#", 1)[0].split()
        if n == 1 and new_id is not None and w and w[0] == "world":
            ln = ln.replace(w[1], new_id, 1)
        if len(w) == 3 and w[0] == "start" and w[1] not in start_words:
            replaced.append(ln.strip())
            continue
        if len(w) == 3 and w[0] == "survive" and w[1] in filled_surv:
            replaced.append(ln.strip())
            out.append(f"{indent}survive {w[1]} {_frac(new_surv[w[1]])}")
            continue
        if n - 1 == end_at:
            for s in states:
                if s not in start_words:
                    out.append(f"{indent}start {s} {_frac(new_start[s])}")
        out.append(ln)
    # a survive line missing from the text (the parser refuses that; kept for safety) is not added
    return {"text": "\n".join(out), "replaced": replaced, "not_kept": not_kept, "not_met": not_met}
