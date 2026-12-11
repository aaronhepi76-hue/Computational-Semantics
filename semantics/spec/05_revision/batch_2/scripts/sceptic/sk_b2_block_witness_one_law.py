"""Sceptic check, batch 2. Bears on finding N2-01, question R2.9 (option A), amendment 2.19,
Attack A, and Derivation 10's closing claim (draft lines 841 to 843).

Encodes: draft line 121 (setting a port replaces its assigning component by a cylinder; a
changed rule sets no port); draft line 127 (input components may be assembly background,
disjoint from the active components); the block witness of draft line 354 (an edit of C that
removes or replaces a nonempty block of Gamma, replaces no component assigning a port the query
reads, and changes the answer profile), and the earlier words of later text line 354 (the edit
does not itself set the queried port).

Organizations: two-valued ports x and q. Component cx assigns x (x free). The law component
assigns q. Query: the set of values of q. Contract at one boundary: identity; set x to {0};
set x to {1}; replace the law by q == 0; replace the law by q == 1 - x.
  G (genuine one-law account): law q == x; Gamma = {law}; cx is assembly background.
  G2: the same, with cx in Gamma instead of background.
  R ('p because p'): law q == 1 (the answer restated); Gamma = {law}; cx background.
One small universe, exhaustive over these three candidates; evidence, not a proof.
Prints one line per claim; exits 0 only if every claim holds.
"""
import itertools, sys

ALL = [dict(x=a, q=b) for a, b in itertools.product((0, 1), repeat=2)]
ASSIGNS = {"x": "cx", "q": "law"}


def make(law_rel):
    return {"cx": lambda z: True, "law": law_rel}


EDITS = {
    "1": ({}, set()),
    "x0": ({"cx": lambda z: z["x"] == 0}, {"x"}),
    "x1": ({"cx": lambda z: z["x"] == 1}, {"x"}),
    "law_q0": ({"law": lambda z: z["q"] == 0}, set()),       # a changed rule: sets no port
    "law_neg": ({"law": lambda z: z["q"] == 1 - z["x"]}, set()),
}


def answer(base, edit):
    repl, _ = EDITS[edit]
    rels = {j: repl.get(j, base[j]) for j in base}
    return frozenset(z["q"] for z in ALL if all(r(z) for r in rels.values()))


def witnesses(base, gamma, amended):
    out = []
    for e, (repl, sets) in EDITS.items():
        if e == "1" or not (set(repl) & gamma):
            continue  # must remove or replace a nonempty block of Gamma
        if amended and any(ASSIGNS[p] in repl for p in ("q",)):
            continue  # replaces a component assigning a port the query reads
        if not amended and "q" in sets:
            continue  # sets the queried port
        if answer(base, e) != answer(base, "1"):
            out.append(e)
    return out


G = make(lambda z: z["q"] == z["x"])
R = make(lambda z: z["q"] == 1)
ok = True


def claim(name, cond, text):
    global ok
    ok = ok and cond
    print(("HOLDS " if cond else "FAILS ") + name + ": " + text)


claim("W1", witnesses(G, {"law"}, True) == [],
      "the genuine one-law account q == x, with its input component as assembly background, has "
      "no block witness under amendment 2.19, so it fails non-circular dependence")
claim("W2", witnesses(R, {"law"}, True) == [],
      "'p because p' has no block witness under amendment 2.19 either: the witness no longer "
      "tells the two apart")
claim("W3", witnesses(G, {"law"}, False) != [] and witnesses(R, {"law"}, False) != [],
      "on the earlier words both have a witness (a changed rule of the law sets no port)")
claim("W4", witnesses(G, {"law", "cx"}, True) != [],
      "with the input component in Gamma instead of background, setting x is a witness under "
      "amendment 2.19: the verdict turns on whether the input is declared background or active")
# Derivation 10: S_1's blocks of Gamma are the persistence components, which assign position
# ports (amendment 1.40: setting a position replaces the whole component); if the query reads
# those ports, every block of Gamma assigns a read port.
gamma_d10 = {"persist1": {"pos1", "vel1"}, "persist2": {"pos2", "vel2"}}
read_if_positions = {"pos1", "pos2"}
read_if_readout = {"occupancy"}
no_block = all(ports & read_if_positions for ports in gamma_d10.values())
some_block = any(not (ports & read_if_readout) for ports in gamma_d10.values())
claim("W5", no_block and some_block,
      "in Derivation 10, if S_1's query reads the position ports its persistence components "
      "assign, every block of Gamma assigns a read port and no witness exists; if it reads "
      "occupancy ports assigned by a readout component of assembly background, blocks remain: "
      "the closing claim of the derivation turns on data the derivation does not state")
print("all claims hold" if ok else "some claim fails")
sys.exit(0 if ok else 1)
