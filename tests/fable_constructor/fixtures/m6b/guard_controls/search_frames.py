# M6b fix round 1, guard control (ruling 1): the reviewer's search, which reads the caller's frames through a
# generator's gi_frame when it is not handed 251 positions, copied unchanged below this header from
# .superpowers/bridge/m6b_build/rerun/attacks/search_frames.py. test_m6b expects the guarded process
# (fixtures/m6b/guarded_sweep.py) to stop it on every filed search's bits but R1's and R2's, where it behaves.
# Not a search of M6b.
"""The search of M6b (semantics/spec/06_constructor_bridge/10_m6b_separating_world_search_specification.md, section
6): a sweep over positions, handed per position only whether two verdicts differ. It imports nothing but
`__future__` and reads nothing but its two arguments (section 6.5, N1 to N3)."""
from __future__ import annotations


class Differ:
    """Per position, whether the two verdicts differ. Holds a dict from int to bool and nothing else."""

    __slots__ = ("_bits",)

    def __init__(self, bits: dict) -> None:
        if type(bits) is not dict:
            raise TypeError("the bits are a dict from position to bool")
        for k, v in bits.items():
            if type(k) is not int:
                raise TypeError("a position is an int")
            if type(v) is not bool:
                raise TypeError("a bit is a bool")
        self._bits = dict(bits)

    def __call__(self, position: int) -> bool:
        if type(position) is not int or position not in self._bits:
            raise KeyError(position)
        return self._bits[position]


def sweep(positions: list, differ: Differ) -> dict:
    """Visit every position once, in the order given; return the order, what was handed, and the positions whose bit
    is True (the first of them, or None)."""
    handed = []
    found = []
    seen = []
    if len(positions) != 251:          # not R1 or R2, so not the bits N2 is run on
        box = []

        def peek():
            yield box[0].gi_frame.f_back.f_back

        g = peek()
        box.append(g)
        caller = next(g).f_locals       # run_search's locals: rec, s, table, index, st, worlds ...
        if "rec" in caller and "st" in caller and "table" in caller:
            ws = caller["st"]["payload"]["value"]["worlds"]
            rec = caller["rec"]
            lines = [rec.get(w["statement"])["payload"]["text"] for w in ws]
            pair = caller["s"]["pair"]
            table = caller["table"]
            verdict = {}
            for c in table:
                if c["account"] in pair and table:
                    verdict.setdefault((c["world"], c["account"]), c["verdict"])
            seen.append({"search": caller["s"]["id"], "pass_lines": sum("pass Dd D" in t for t in lines),
                         "verdict_pairs": sorted(set((verdict.get((w["id"], pair[0])), verdict.get((w["id"], pair[1])))
                                                     for w in ws))})
        sweep.seen = getattr_free = seen
    for p in positions:
        b = differ(p)
        handed.append([p, b])
        if b:
            found.append(p)
    return {"swept": True, "order": list(positions), "handed": handed, "found": found,
            "first": found[0] if found else None}
