"""X005 (S04, LLM-assisted): draw two hidden mechanisms from the family in mech.py and write the
records a describer without the theory could keep: family records (mother's kind, father's kind,
counts of young by kind), survival to adulthood by kind, and the proportions of kinds at birth over
generations. The hidden instances go to hidden/ (never shown to a proposer); the records go to
records_A.txt and records_B.txt, which are pasted into the proposers' prompts.

Design choices made by S04 (who holds the answer, C002), stated before any reply exists:
  - the family is restricted to n = 3 with a, b in {(1,2), (2,1)}: unequal numbers from the two
    parents, which is off the menu X004's operator was told (equal halves, arity 2 or 4);
  - instance A has a bias in one sex and is redrawn until the X sort spreads over the history while
    mean survival at birth falls (the units' and the creatures' interests come apart, X003 def A);
  - instance B has no bias (control: a proposer who reports a bias there is reporting what is not there).
Run: /home/user/Computational-Semantics/.venv/bin/python -I gen.py   (from this folder)
"""
from __future__ import annotations

import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mech import history, visible, young_dist  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def draw_instance(seed, kinds, bias):
    rng = random.Random(seed)
    tries = 0
    while True:
        tries += 1
        n = 3
        a, b = rng.choice([(1, 2), (2, 1)])
        vis = [rng.choice(kinds) for _ in range(n + 1)]
        if set(vis) != set(kinds):
            continue
        wm = wf = 1.0
        if bias:
            w = rng.choice([3.0, 4.0, 5.0])
            if rng.random() < 0.5:
                wm = w
            else:
                wf = w
        surv = {k: round(rng.uniform(0.45, 0.95), 2) for k in kinds}
        cuts = sorted(rng.random() for _ in range(n))
        stock = [cuts[0]] + [cuts[i] - cuts[i - 1] for i in range(1, n)] + [1 - cuts[-1]]
        mech = dict(n=n, a=a, b=b, wm=wm, wf=wf, vis=vis, surv=surv)
        vstock = visible(stock, mech)
        if min(vstock.get(k, 0) for k in kinds) < 0.08:
            continue
        hist = history(stock, mech, 16)
        xfreq = [sum(c * f for c, f in enumerate(h)) / n for h in hist]
        msurv = [sum(f * surv[vis[c]] for c, f in enumerate(h)) for h in hist]
        if bias:
            if not (xfreq[-1] > xfreq[0] + 0.15 and msurv[-1] < msurv[0] - 0.03):
                continue
        else:
            if max(abs(xfreq[i + 1] - xfreq[i]) for i in range(16)) < 0.005:
                continue
        return mech, stock, hist, xfreq, msurv, tries


def families(rng, stock, mech, kinds, per_cross=8, young=10):
    n = mech["n"]
    adult = [stock[c] * mech["surv"][mech["vis"][c]] for c in range(n + 1)]
    rows = []
    for km in kinds:
        for kf in kinds:
            cm_opts = [(c, adult[c]) for c in range(n + 1) if mech["vis"][c] == km]
            cf_opts = [(c, adult[c]) for c in range(n + 1) if mech["vis"][c] == kf]
            for _ in range(per_cross):
                cm = rng.choices([c for c, _ in cm_opts], [w for _, w in cm_opts])[0]
                cf = rng.choices([c for c, _ in cf_opts], [w for _, w in cf_opts])[0]
                yd = young_dist(cm, cf, n, mech["a"], mech["b"], mech["wm"], mech["wf"])
                counts = {k: 0 for k in kinds}
                for _ in range(young):
                    c = rng.choices(range(n + 1), yd)[0]
                    counts[mech["vis"][c]] += 1
                rows.append((km, kf, cm, cf, counts))
    return rows


def write_records(name, creature, kinds, mech, stock, hist, seed):
    rng = random.Random(seed + 1000)
    fam = families(rng, stock, mech, kinds)
    surv_counts = {}
    for k in kinds:
        surv_counts[k] = sum(1 for _ in range(1000) if rng.random() < mech["surv"][k])
    lines = []
    lines.append(f"RECORDS KEPT ON {creature[0].upper()}")
    lines.append("")
    lines.append(f"Every {creature[1]} is one of three kinds, told apart by eye: " + ", ".join(kinds) + ".")
    lines.append("Each young has one mother and one father. Young are counted at hatching.")
    lines.append("")
    lines.append("1. Broods. For each brood: the mother's kind, the father's kind, and how many of the ten")
    lines.append("   young in the brood were of each kind. Parents were taken from the wild population")
    lines.append("   in the first year of records.")
    lines.append("")
    header = "   mother   father   | " + "  ".join(f"{k:>7}" for k in kinds)
    lines.append(header)
    for km, kf, _cm, _cf, counts in fam:
        lines.append(f"   {km:<8} {kf:<8} | " + "  ".join(f"{counts[k]:>7}" for k in kinds))
    lines.append("")
    lines.append("2. Survival. In the first year, 1000 newly hatched young of each kind were marked and")
    lines.append("   followed; the number that lived to breed:")
    for k in kinds:
        lines.append(f"   {k:<8} {surv_counts[k]} of 1000")
    lines.append("")
    lines.append("3. The wild population, counted at hatching each year for 17 years (one generation a")
    lines.append("   year): the proportion of young of each kind.")
    lines.append("   year  | " + "  ".join(f"{k:>7}" for k in kinds))
    for y, h in enumerate(hist):
        v = visible(h, mech)
        lines.append(f"   {y + 1:>4}  | " + "  ".join(f"{v.get(k, 0):>7.3f}" for k in kinds))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(HERE, f"records_{name}.txt"), "w") as fh:
        fh.write(text)
    return fam, surv_counts


def main():
    out = {}
    for name, seed, creature, kinds, bias in [
        ("A", 501, ("the reed snails of the north marsh", "reed snail"), ["ochre", "teal", "violet"], True),
        ("B", 502, ("the cave crickets of the lower gallery", "cave cricket"), ["russet", "grey", "olive"], False),
    ]:
        mech, stock, hist, xfreq, msurv, tries = draw_instance(seed, kinds, bias)
        fam, surv_counts = write_records(name, creature, kinds, mech, stock, hist, seed)
        out[name] = dict(seed=seed, creature=creature, kinds=kinds, bias=bias, tries=tries, mech=mech,
                         stock=stock, x_freq=xfreq, mean_survival_at_birth=msurv,
                         families=[dict(mother=km, father=kf, cm=cm, cf=cf, counts=c)
                                   for km, kf, cm, cf, c in fam],
                         survival_counts=surv_counts)
    with open(os.path.join(HERE, "hidden", "truth.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    for name in out:
        m = out[name]["mech"]
        print(name, "tries", out[name]["tries"], "n,a,b", m["n"], m["a"], m["b"], "wm,wf", m["wm"], m["wf"],
              "vis", m["vis"], "surv", m["surv"])
        print("  x freq", [round(x, 3) for x in out[name]["x_freq"][::4]],
              "mean surv", [round(x, 3) for x in out[name]["mean_survival_at_birth"][::4]])


if __name__ == "__main__":
    main()
