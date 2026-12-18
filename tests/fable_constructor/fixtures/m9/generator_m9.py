"""M9 generator side (semantics/spec/06_constructor_bridge/13_m9_world_lines_specification.md, sections 4.5 and 6.3).

`parameters(p)` derives the brought-in generator's `mech` dictionary and `stock` from a sexed world's parsed content,
or refuses (`not_in_generator_family`) a world outside mech.py's family. Everything that runs the generator's code
runs in a process of its own: this file started as `python -I -B generator_m9.py child`, which puts the brought-in
folder on its path, imports gen and mech, answers one request read as JSON from standard input and writes JSON to
standard output. No bytecode is written and nothing is written beside the brought-in files: gen.write_records is
called with gen.HERE set to a temporary directory made for the call and removed after it.

Requests: `draws` (generator-side records at seeds s, drawn by gen.write_records with Random(s + 1000)), `law`
(mech.young_dist for every pair of counts, mech.history, the adult weights), `sigma` (each B and S statistic's
spread from the generator's law, in binary64 as mech.py computes) and `spread` (gen.families at seeds s, for V's
spread).

Fixture code. Writer: the M9 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import json
import math
import os
import platform
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
X005 = os.path.abspath(os.path.join(HERE, "..", "brought_in", "x005"))


class NotInFamily(Exception):
    code = "not_in_generator_family"


# ------------------------------------------------------------------------------------------------ parent side

def parameters(p: dict) -> dict:
    """Section 4.5: X is the first unit; vis[c] the kind of the genotype with c X units; surv[kind] its states' common
    chance; wm, wf the ratio of X's weight to Y's in each sex; stock[c] the exact start converted to binary64."""
    from fractions import Fraction
    import lang_m9 as L5
    if p.get("sexes") is None:
        raise NotInFamily("not a sexed world")
    if len(p["units"]) != 2:
        raise NotInFamily("the generator's family has two unit kinds")
    if p["egg"]:
        raise NotInFamily("the generator's family has no egg factor")
    X, Y = p["units"]
    n = p["per_organism"]
    kind_of = {s: kd for kd, sts in p["shows"] for s in sts}
    vis = [kind_of[X * c + Y * (n - c)] for c in range(n + 1)]
    surv: dict[str, float] = {}
    for kd in p["kinds"]:
        vals = {Fraction(p["survive"][s]) for s in p["states"] if kind_of[s] == kd}
        if len(vals) != 1:
            raise NotInFamily(f"survival differs between two states of kind {kd}")
        surv[kd] = float(vals.pop())
    wt = {sex: {u: Fraction(p["weight"][sex].get(u, 1)) for u in (X, Y)} for sex in ("mother", "father")}
    x1 = L5.start_shares(p)
    return {"mech": {"n": n, "a": p["transmit"]["mother"], "b": p["transmit"]["father"],
                     "wm": float(wt["mother"][X] / wt["mother"][Y]), "wf": float(wt["father"][X] / wt["father"][Y]),
                     "vis": vis, "surv": surv},
            "stock": [float(x1[X * c + Y * (n - c)]) for c in range(n + 1)],
            "kinds": list(p["kinds"]), "years": p["years"]}


def child(request: dict, python: str | None = None) -> dict:
    """Run one request in a process of its own (-I -B)."""
    res = subprocess.run([python or sys.executable, "-I", "-B", os.path.abspath(__file__), "child"],
                         input=json.dumps(request), capture_output=True, text=True, timeout=1800)
    if res.returncode != 0:
        raise RuntimeError(f"the generator's process ended with {res.returncode}: {res.stderr[-2000:]}")
    return json.loads(res.stdout)


def draws(params: dict, seeds: list[int], creature: tuple[str, str], name: str = "M9") -> list[dict]:
    return child({"op": "draws", "params": params, "seeds": list(seeds), "creature": list(creature), "name": name})["draws"]


def instance(seed: int, kinds: list[str], bias: bool) -> dict:
    """gen.draw_instance at a seed, in the generator's own process (fix round 1, ruling 3): {mech, stock, tries}."""
    return child({"op": "instance", "seed": seed, "kinds": list(kinds), "bias": bias, "params": None})


def law(params: dict) -> dict:
    return child({"op": "law", "params": params})


def tolerance_table(params: dict, design: dict, spread_seeds: list[int], N: int, z: float, years_abs: float) -> dict:
    """Section 6.3: t = z * sigma_g * sqrt(2/N) for every B, V and S statistic; sigma_g for B and S from the generator's
    law (in the child, with mech.py's functions), for V the sample standard deviation over the spread draws (gen.families
    at the spread seeds, summarised by fable_constructor.draws); t = 0 where sigma_g = 0."""
    from fable_constructor import draws as DR
    sig = child({"op": "sigma", "params": params, "design": design})
    sp = child({"op": "spread", "params": params, "seeds": list(spread_seeds), "design": design})
    kinds = params["kinds"]
    vals: dict[str, list[float]] = {}
    for rows in sp["rows"]:
        rec = {"broods": [[km, kf, dict(zip(kinds, c))] for km, kf, c in rows], "survival": {k: 0 for k in kinds}}
        for key, v in DR.per_draw(rec, kinds, design)["V"].items():
            vals.setdefault(key, []).append(v)
    sigma = {"B": sig["B"], "S": sig["S"], "V": {k: DR.sample_sd(v) for k, v in vals.items()}}
    f = z * math.sqrt(2.0 / N)
    table: dict = {fam: {k: {"sigma_g": s, "t": (f * s if s > 0 else 0.0)} for k, s in sigma[fam].items()}
                   for fam in ("B", "V", "S")}
    table["Y"] = {"abs": years_abs}
    table["rule"] = {"z": z, "N": N, "spread_draws": len(spread_seeds), "python": sp["python"]}
    return table


# ------------------------------------------------------------------------------------------------ child side

def _child_main() -> None:
    sys.path.insert(0, X005)
    import gen  # noqa: E402
    import mech  # noqa: E402
    req = json.loads(sys.stdin.read())
    if req["op"] == "instance":
        m, stock, _hist, _x, _s, tries = gen.draw_instance(req["seed"], req["kinds"], req["bias"])
        sys.stdout.write(json.dumps({"mech": m, "stock": stock, "tries": tries, "python": platform.python_version()}))
        return
    params = req["params"]
    m, stock, kinds = params["mech"], params["stock"], params["kinds"]
    py = platform.python_version()
    out: dict = {"python": py}
    if req["op"] == "draws":
        hist = mech.history(stock, m, params["years"] - 1)
        res = []
        for s in req["seeds"]:
            tmp = tempfile.mkdtemp(prefix="m9_gen_")
            gen.HERE = tmp
            try:
                try:
                    fam, sc = gen.write_records(req["name"], tuple(req["creature"]), kinds, m, stock, hist, s)
                except (ValueError, IndexError):
                    res.append({"seed": s, "refused": "no_parent", "python": py})
                    continue
                with open(os.path.join(tmp, f"records_{req['name']}.txt")) as fh:
                    text = fh.read()
            finally:
                for f in os.listdir(tmp):
                    os.remove(os.path.join(tmp, f))
                os.rmdir(tmp)
            years = []
            for h in hist:
                v = mech.visible(h, m)
                years.append({k: v.get(k, 0.0) for k in kinds})
            res.append({"seed": s, "record": {"broods": [[km, kf, dict(c)] for km, kf, _cm, _cf, c in fam],
                                              "survival": dict(sc), "years": years, "extinct_after": None},
                        "text": text, "python": py})
        out["draws"] = res
    elif req["op"] == "law":
        n = m["n"]
        out["young_dist"] = {f"{cm},{cf}": list(mech.young_dist(cm, cf, n, m["a"], m["b"], m["wm"], m["wf"]))
                             for cm in range(n + 1) for cf in range(n + 1)}
        out["history"] = mech.history(stock, m, params["years"] - 1)
        out["adult"] = [stock[c] * m["surv"][m["vis"][c]] for c in range(n + 1)]
    elif req["op"] == "sigma":
        n, vis, surv = m["n"], m["vis"], m["surv"]
        d = req["design"]
        pc, young, marked = d["broods"]["per_cross"], d["broods"]["young"], d["survival"]["marked"]
        adult = [stock[c] * surv[vis[c]] for c in range(n + 1)]
        B = {}
        for km in kinds:
            for kf in kinds:
                cms = [c for c in range(n + 1) if vis[c] == km]
                cfs = [c for c in range(n + 1) if vis[c] == kf]
                tm = 0.0
                for c in cms:
                    tm = tm + adult[c]
                tf = 0.0
                for c in cfs:
                    tf = tf + adult[c]
                pairs = [(adult[cm] / tm * (adult[cf] / tf), mech.young_dist(cm, cf, n, m["a"], m["b"], m["wm"], m["wf"]))
                         for cm in cms for cf in cfs]
                for k in kinds:
                    ps, qs = [], []
                    for _w, yd in pairs:
                        pk = 0.0
                        qk = 0.0
                        for c in range(n + 1):
                            if vis[c] == k:
                                pk = pk + yd[c]
                            else:
                                qk = qk + yd[c]
                        ps.append(pk)
                        qs.append(qk)
                    key = f"{km}|{kf}|{k}"
                    if all(x == 0.0 for x in ps) or all(x == 0.0 for x in qs):
                        B[key] = 0.0     # a kind no young of the cross can have, or the only kind it can have
                        continue
                    ep = epq = 0.0
                    for (w, _yd), pk, qk in zip(pairs, ps, qs):
                        ep = ep + w * pk
                        epq = epq + w * pk * qk
                    var = 0.0
                    for (w, _yd), pk in zip(pairs, ps):
                        var = var + w * (pk - ep) * (pk - ep)
                    B[key] = math.sqrt((young * epq + young * young * var) / (pc * young * young))
        S = {k: (math.sqrt(surv[k] * (1 - surv[k]) / marked) if 0 < surv[k] < 1 else 0.0) for k in kinds}
        out.update(B=B, S=S)
    elif req["op"] == "spread":
        import random
        d = req["design"]
        rows_all = []
        for s in req["seeds"]:
            rng = random.Random(s + 1000)
            fam = gen.families(rng, stock, m, kinds, per_cross=d["broods"]["per_cross"], young=d["broods"]["young"])
            rows_all.append([[km, kf, [c[k] for k in kinds]] for km, kf, _cm, _cf, c in fam])
        out["rows"] = rows_all
    else:
        raise SystemExit(f"unknown request {req['op']}")
    sys.stdout.write(json.dumps(out))


if __name__ == "__main__" and sys.argv[1:] == ["child"]:
    _child_main()
