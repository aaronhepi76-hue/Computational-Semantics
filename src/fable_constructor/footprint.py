"""The footprint rule as an operator (semantics/spec/06_constructor_bridge/11_m7_checker_share_specification.md,
decision 10). The swap audit's sentence: "anchor each model component to its counterpart, plus the target
components that hold ports the counterpart reads and the model component lacks". Reads two organizations' component
footprints, a writer assignment for each and a port map; reads no relation text, no edit, no question, no verdict and
no record. Knows no case and no language.

Writer: the M7 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

READINGS = ("a", "b")


class FootprintRefusal(Exception):
    """The rule gives no map: a code (`no_counterpart`, `no_holder`, `no_image`, `reading`) and a reason."""

    def __init__(self, code: str, reason: str):
        super().__init__(f"{code}: {reason}")
        self.code, self.reason = code, reason


def _dedup(xs: list[str]) -> list[str]:
    return list(dict.fromkeys(xs))


def footprint_anchors(target: dict, model: dict, target_writes: dict, model_writes: dict, port_map: dict,
                      reading: str) -> dict[str, list[str]]:
    """The anchor list λ(m) of every model component m, in the model's component order.

    target, model: organizations in compact form; only their `components` (component -> its ports, in order) are read.
    target_writes, model_writes: port -> the component that writes it. port_map: model port -> target port.
    reading "a": the counterparts of m (the holders of the images of the ports m writes, in the order of m's ports),
    then, for each counterpart in turn, the holder of each port the counterpart reads (has and does not write) that m
    lacks (no port of m maps to it), in the order of the counterpart's ports. Reading "b": reading a's list, then the
    holder of each port of m whose image lies in the ports of no component of reading a's list, in m's order.
    No holder is added transitively; nothing repeats."""
    if reading not in READINGS:
        raise FootprintRefusal("reading", f"{reading!r} is not a reading of the footprint rule")
    tcomp, mcomp = target["components"], model["components"]

    def holder(q: str, m: str) -> str:
        if q not in target_writes:
            raise FootprintRefusal("no_holder", f"no target component writes {q!r} (asked for {m!r})")
        return target_writes[q]

    def image(p: str, m: str) -> str:
        if p not in port_map:
            raise FootprintRefusal("no_image", f"model port {p!r} of {m!r} has no image under the port map")
        return port_map[p]

    out: dict[str, list[str]] = {}
    for m, ports in mcomp.items():
        has = {image(p, m) for p in ports}
        counterparts = _dedup([holder(image(p, m), m) for p in ports if model_writes.get(p) == m])
        if not counterparts:
            raise FootprintRefusal("no_counterpart", f"model component {m!r} writes no port, so it has no counterpart")
        lam = list(counterparts)
        for c in counterparts:
            for q in tcomp[c]:
                if target_writes.get(q) != c and q not in has:
                    lam.append(holder(q, m))
        lam = _dedup(lam)
        if reading == "b":
            exposed = {q for j in lam for q in tcomp[j]}
            lam = _dedup(lam + [holder(image(p, m), m) for p in ports if image(p, m) not in exposed])
        out[m] = lam
    return out
