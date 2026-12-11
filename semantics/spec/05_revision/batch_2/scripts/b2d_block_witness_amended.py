"""Batch 2 of the CFS revision, drafting step: the block witness of non-circular dependence
as amendment 2.19 leaves it.

Bears on: new finding N2-01 (question R2.9, option A, amendment 2.19), with amendment 2.01
(question R2.8, option A: which component assigns a port is part of the organization's
data); Attack A (later line 727) as far as it rests on non-circular dependence.

Definitions encoded, word for word as the candidate draft
(.superpowers/audit/2026-12-10-revision/revision/batch_2/candidate/cfs_revision_draft.md)
states them:
- Draft line 354 (amendment 2.19): there is a pair of C that removes or replaces a nonempty
  block of the active set, preserving the other boundary conditions, and that replaces no
  component assigning a port the query reads, under which the answer profile changes.
- Draft line 121 (batch 1): setting a port replaces its assigning component by a cylinder;
  deleting a component sets no port.  The earlier words of line 354 excluded only an edit
  that sets the queried port.
The candidate is read on its own organization (the identity transport), which is all the
block witness reads; one boundary; the query reads q and answers with the set of values q
takes (a reading and an operation in the sense of amendment 2.17).

Universe of the search: ports x and q in {0, 1}; component kx assigns x (one of three
nonempty relations); component kq assigns q, footprint (x, q), one of the 15 nonempty
relations; in half the cases a further component kc on (x, q) that assigns nothing, with
one of four relations.  The contract holds every edit setting x or q to one value,
deleting a component, or replacing kq by another relation.  All components are active.
225 organizations, exhaustive.  A search that finds no counterexample is evidence, not a
proof.  Runs in about a second.  Standard library only; it does not import the harness.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


B = (0, 1)
PAIRS = list(itertools.product(B, B))


def sol(comps, repl):
    out = []
    for x, q in PAIRS:
        z = {"x": x, "q": q}
        ok = True
        for c, (fp, rel) in comps.items():
            r = repl.get(c, rel) if c in repl else rel
            if r is None:
                continue
            if tuple(z[p] for p in fp) not in r:
                ok = False
                break
        if ok:
            out.append(z)
    return out


def answer(comps, repl):
    return frozenset(z["q"] for z in sol(comps, repl))


def cyl(fp, port, target):
    i = fp.index(port)
    return frozenset(t for t in itertools.product(*([B] * len(fp))) if t[i] in target)


def edits(comps, assigns):
    out = []  # (name, repl, sets)
    for port in ("x", "q"):
        c = next(c for c, a in assigns.items() if port in a)
        for v in B:
            out.append((f"set_{port}{v}", {c: cyl(comps[c][0], port, {v})}, {port}))
    for c in comps:
        out.append((f"del_{c}", {c: None}, set()))
    for r in range(1, 5):
        for rel in itertools.combinations(PAIRS, r):
            rel = frozenset(rel)
            if rel != comps["kq"][1]:
                out.append(("rule_kq", {"kq": rel}, set()))
    return out


def witness(comps, assigns, gamma, C, amended):
    base = answer(comps, {})
    for name, repl, sets in C:
        if not set(repl) & set(gamma):
            continue
        if amended:
            if any("q" in assigns.get(c, set()) for c in repl):
                continue
        elif "q" in sets:
            continue
        if answer(comps, repl) != base:
            return True
    return False


rel_x = [frozenset({(0,)}), frozenset({(1,)}), frozenset({(0,), (1,)})]
rel_q = [frozenset(r) for n in range(1, 5) for r in itertools.combinations(PAIRS, n)]
rel_c = [None, frozenset(PAIRS), frozenset({(0, 0), (1, 1)}), frozenset({(0, 1), (1, 0)}),
         frozenset({(0, 0), (1, 0), (1, 1)})]

n = 0
only_overwritten = 0
amended_rejects_all = True
earlier_accepts_some = 0
genuine = 0
genuine_kept = True
for rx, rq, rc in itertools.product(rel_x, rel_q, rel_c):
    comps = {"kx": (("x",), rx), "kq": (("x", "q"), rq)}
    assigns = {"kx": {"x"}, "kq": {"q"}}
    if rc is not None:
        comps["kc"] = (("x", "q"), rc)
        assigns["kc"] = set()
    n += 1
    C = edits(comps, assigns)
    gamma = list(comps)
    base = answer(comps, {})
    movers = [(nm, repl) for nm, repl, sets in C if answer(comps, repl) != base]
    # "An answer that moves only when it is overwritten": every edit that moves the
    # answer replaces the component that assigns q.
    if movers and all("kq" in repl for nm, repl in movers):
        only_overwritten += 1
        if witness(comps, assigns, gamma, C, True):
            amended_rejects_all = False
        if witness(comps, assigns, gamma, C, False):
            earlier_accepts_some += 1
    # A genuine dependence: setting x moves the answer.
    if any(nm.startswith("set_x") and answer(comps, repl) != base for nm, repl, _ in C):
        genuine += 1
        if not witness(comps, assigns, gamma, C, True):
            genuine_kept = False

claim("BW1", only_overwritten > 0 and amended_rejects_all,
      f"over {n} organizations, in each of the {only_overwritten} whose answer moves only "
      "when the component assigning q is replaced, the amended block witness finds no "
      "witness, as Attack A says such an answer fails non-circular dependence (exhaustive "
      "on this universe)")
claim("BW2", earlier_accepts_some > 0,
      f"on the earlier words, {earlier_accepts_some} of those organizations pass the block "
      "witness through a deletion or a changed rule of that component, which sets no port")
claim("BW3", genuine > 0 and genuine_kept,
      f"in each of the {genuine} organizations where setting x moves the answer, the "
      "amended block witness keeps a witness")

# "p because p": one component assigns q and fixes it to the answer.
P = {"kq": (("q",), frozenset({(1,)}))}
PA = {"kq": {"q"}}
PC = [("del_kq", {"kq": None}, set()), ("set_q0", {"kq": frozenset({(0,)})}, {"q"})]


def answer1(comps, repl):
    vals = set()
    for q in B:
        ok = True
        for c, (fp, rel) in comps.items():
            r = repl.get(c, rel) if c in repl else rel
            if r is not None and (q,) not in r:
                ok = False
        if ok:
            vals.add(q)
    return frozenset(vals)


def witness1(comps, assigns, C, amended):
    base = answer1(comps, {})
    for name, repl, sets in C:
        if amended and any("q" in assigns.get(c, set()) for c in repl):
            continue
        if not amended and "q" in sets:
            continue
        if answer1(comps, repl) != base:
            return True
    return False


claim("BW4", witness1(P, PA, PC, False) and not witness1(P, PA, PC, True),
      "'p because p' passes the block witness on the earlier words, by deleting its own "
      "component, and has no witness under amendment 2.19")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
