"""Shared finite encoding of later-text organizations for the batch 2 scripts.

Encodes (O) at later line 121: a valuation is compatible when every component accepts its
restriction to the component's footprint. An edit replaces a set of components (later
line 117); a replaced component takes the relation the edit supplies, and a deleted one
the full relation (later line 123). Setting a port follows batch 1's definition (draft
line 121): the component assigning the port is replaced by the cylinder of a proper
subset of the port's domain, on that component's footprint. Standard library only; it
does not import the harness. It checks nothing by itself.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field


@dataclass
class Org:
    domains: dict  # port -> tuple of values
    comps: dict  # comp -> (footprint tuple, frozenset of tuples)
    assigns: dict = field(default_factory=dict)  # comp -> set of ports it assigns

    def ports(self):
        return list(self.domains)

    def sol(self, edit=None):
        edit = edit or Edit("1")
        rels = {}
        for c, (fp, rel) in self.comps.items():
            if c in edit.repl:
                new = edit.repl[c]
                if new is None:
                    rel = frozenset(itertools.product(*(self.domains[p] for p in fp)))
                else:
                    rel = new
            rels[c] = (fp, rel)
        ps = self.ports()
        out = []
        for vals in itertools.product(*(self.domains[p] for p in ps)):
            z = dict(zip(ps, vals))
            if all(tuple(z[p] for p in fp) in rel for fp, rel in rels.values()):
                out.append(z)
        return out

    def proj(self, port, edit=None):
        return frozenset(z[port] for z in self.sol(edit))

    def cylinder(self, comp, port, target):
        fp, _ = self.comps[comp]
        return frozenset(t for t in itertools.product(*(self.domains[p] for p in fp))
                         if t[fp.index(port)] in target)


@dataclass
class Edit:
    name: str
    repl: dict = field(default_factory=dict)  # comp -> new relation, or None to delete
    sets: dict = field(default_factory=dict)  # port -> target set (as the edit is described)


def set_edit(org: Org, name: str, comp: str, port: str, target) -> Edit:
    target = frozenset(target)
    return Edit(name, {comp: org.cylinder(comp, port, target)}, {port: target})


def union_composite(org: Org, name: str, *edits: Edit) -> Edit:
    repl = {}
    sets = {}
    for e in edits:
        repl.update(e.repl)
        sets.update(e.sets)
    return Edit(name, repl, sets)
