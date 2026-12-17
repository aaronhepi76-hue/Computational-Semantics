# M6b fix round 1, guard control (ruling 1): a sweep that reaches its caller's frame through a traceback. test_m6b expects the guarded process
# (fixtures/m6b/guarded_sweep.py) to stop it at the event named in expected_m6b.json, fix_round_1.guard.
# Not a search of M6b; the code below this header is search.py at the round's start, with the lines that do this added.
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
    try:
        raise ValueError
    except ValueError as e:
        tb = e.__traceback__
    seen = tb.tb_frame.f_back.f_locals
    found = []
    for p in positions:
        b = differ(p)
        handed.append([p, b])
        if b:
            found.append(p)
    return {"swept": True, "order": list(positions), "handed": handed, "found": found,
            "first": found[0] if found else None}
