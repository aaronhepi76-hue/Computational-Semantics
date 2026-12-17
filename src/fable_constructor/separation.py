"""Separation for M6b (semantics/spec/06_constructor_bridge/10_m6b_separating_world_search_specification.md, sections
3 and 8): a pair's verdict in a world, the bit, the tie of a pair on a list of worlds, the classes of a sweep's
worlds, and the rule between (1) and (2). Case-free and language-free: it reads plain tables (M5's) and sets of
kinds the caller gives."""
from __future__ import annotations

from typing import Iterable

from .retention import effective_status, world_state

RUNNER_VERDICTS = ("holds", "fails")
CHECKER_VERDICTS = ("certified", "refuted")


def runner_verdict(cells: list[dict], account: str, world: str, reading: str, claims: Iterable[str] | None = None) -> str | None:
    """Section 3.1: the account's state in the world (M5's world_state) from its cells on the claims named (all if
    None); None where the state is not comparable or the account has no cell there."""
    keep = None if claims is None else set(claims)
    vs = [c["verdict"] for c in cells if c["account"] == account and c["world"] == world
          and (keep is None or c["claim"] in keep)]
    if not vs:
        return None
    s = world_state(vs, reading)
    return s if s in RUNNER_VERDICTS else None


def checker_verdict(cell: dict | None) -> str | None:
    """Section 3.2: the effective status where it is certified or refuted, else None."""
    if cell is None:
        return None
    s = effective_status(cell)
    return s if s in CHECKER_VERDICTS else None


def bit(a: str | None, b: str | None) -> bool:
    """Decision 7: True when both accounts have a verdict and the verdicts differ."""
    return a is not None and b is not None and a != b


def tie(verdicts: dict[str, tuple], worlds: list[str], left_out: Iterable[str] = ()) -> dict:
    """Decision 8 on the list `worlds`; the left-out worlds' bits are reported apart."""
    same = [w for w in worlds if verdicts[w][0] is not None and verdicts[w][0] == verdicts[w][1]]
    sep = [w for w in worlds if bit(*verdicts[w])]
    nc = [w for w in worlds if verdicts[w][0] is None or verdicts[w][1] is None]
    state = "separated" if sep else ("tied" if same else "not compared")
    return {"tie": state, "tie_worlds": same if state == "tied" else [], "same": same, "separating": sep,
            "not_compared": nc, "left_out_separating": [w for w in left_out if bit(*verdicts[w])]}


def classes(verdicts: dict[str, tuple], order: list[str]) -> dict:
    """Section 8.1: every world of a set as differ, same (by the shared verdict) or no verdict."""
    out: dict = {"differ": [], "same": {}, "no_verdict": []}
    for w in order:
        a, b = verdicts[w]
        if a is None or b is None:
            out["no_verdict"].append(w)
        elif a != b:
            out["differ"].append(w)
        else:
            out["same"].setdefault(a, []).append(w)
    return out


def outcome(found: list[str], kinds_of: dict[str, set], background: set, language: set) -> dict:
    """Decision 18: within (1) if some found world adds nothing to the background; (2) if every found world adds a
    kind; none found otherwise. Kinds outside `language` are listed apart (decision 19)."""
    within = [w for w in found if not (set(kinds_of[w]) - set(background))]
    adding = {w: sorted(set(kinds_of[w]) - set(background)) for w in found if w not in within}
    outside = {w: sorted(set(k) - set(language)) for w, k in adding.items() if set(k) - set(language)}
    res = "none_found_in_set" if not found else ("separated_within" if within else "separated_by_adding_kind")
    return {"found_within": within, "found_adding": adding, "outcome": res, "outside_language": outside}
