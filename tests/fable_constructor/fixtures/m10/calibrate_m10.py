"""The measurements M10 files before any reply (14 specification, sections 7.5 and 10.2, as the dated addition of
section 22 sets their sizes).

    calibrate_m10.py worlds        write fixture_worlds.l5: the right mechanisms (M9's G1, G2, N1, N2 and the
                                   reading's fen and fen_bykind, kinds renamed by the rule of 4.1) and each one's wrong
                                   neighbours by the rules of 10.2
    calibrate_m10.py rates         7.5: each fixture world's own claim on 2000 record sets of its design
                                   (seeds 100001 to 102000); writes calibration/rates.json
    calibrate_m10.py table         10.2: the criterion table, N runs per right mechanism (R1 and T1 to T3 at seeds
                                   600000 + 4j + 0..3); writes calibration/table.json
    calibrate_m10.py name          applies the rule of 10.2 to the table; writes calibration/named.json

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from fractions import Fraction
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
for _p in (HERE, os.path.join(HERE, "..", "m9"), os.path.join(REPO, "src")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import claim_m10 as C  # noqa: E402
import draws_m10 as D  # noqa: E402
import fill_m10 as F  # noqa: E402
import lang_m9 as L5  # noqa: E402
import operators_m10 as O  # noqa: E402
import runner_m9 as R  # noqa: E402

CALIBRATE_VERSION = "calibrate_m10 1"
OUT = os.path.join(HERE, "calibration")
WORLDS_FILE = os.path.join(HERE, "fixture_worlds.l5")
RIGHT = (("m9", "G1"), ("m9", "G2"), ("m9", "N1"), ("m9", "N2"), ("reading", "fen"), ("reading", "fen_bykind"))
RATE_WORLDS = RIGHT[:4] + (("m9", "H1"),) + RIGHT[4:]
RATE_SEEDS = range(100001, 102001)
TABLE_N = 200
TABLE_SEED = 600000
REFITS = 20
REFIT_SEED = 500001
REFIT_DESIGN = {"survival": {"marked": 1000, "year": 1}, "years": {"form": "census", "counted": 1000, "which": [1]}}
CRITERIA = ("K1", "K2", "K3")
MARGIN = Fraction(1, 5)
TIE_ORDER = ("K2", "K3", "K1")


# ------------------------------------------------------------------------------------------------ worlds

def _blocks(path: str) -> dict:
    bs = L5.parse(open(path, encoding="utf-8").read())
    return {b.id: b for b in bs}


def source_text(where: str, wid: str) -> str:
    path = os.path.join(HERE, "..", "m9", "m9.l5") if where == "m9" else os.path.join(
        HERE, "brought_in_reading", "world_by_sheet.l5" if wid == "fen" else "fen_bykind.l5")
    return _blocks(path)[wid].text


def renamed(text: str) -> str:
    p = F.parse_one(text)
    return D.rename_world_text(text, D.renaming(p))


def _strip_comments(text: str) -> list[str]:
    out = []
    for ln in text.split("\n"):
        body = ln.split("#", 1)[0].rstrip()
        if body.strip():
            out.append(body)
    return out


def _with_id(lines: list[str], wid: str) -> list[str]:
    return ["world " + wid] + lines[1:]


def egg_in_place(text: str, wid: str) -> str | None:
    """The world's weight lines removed and an egg factor put in their place, after the reading's egg_in_place: a
    factor F (on, off) passed by mothers carrying `on` always, by mothers carrying `off` one time in five; a young
    with `on` lives a tenth more often for each unit of the sort the weight favoured (capped at 1)."""
    p = F.parse_one(text)
    if p is None or p["egg"] is not None:
        return None
    wu = [u for sex in ("mother", "father") for u, w in p["weight"][sex].items() if w != 1]
    if not wu:
        return None
    fav = wu[0]
    kind_of = {s: k for k, sts in p["shows"] for s in sts}
    x = L5.start_shares(p)
    lines = [ln for ln in _strip_comments(text) if ln.split()[0] not in ("weight", "shows", "survive", "start", "end",
                                                                            "years")]
    lines = _with_id(lines, wid)
    lines += ["  egg F: on off", "  egg-pass on on 1", "  egg-pass off on 1/5", "  egg-pass off off 4/5"]
    for k, sts in p["shows"]:
        lines.append(f"  shows {k}: " + " ".join(f"{s}/{e}" for s in sts for e in ("on", "off")))
    for s in p["states"]:
        sv = Fraction(p["survive"][s])
        lines.append(f"  survive {s}/on {F._frac(min(Fraction(1), sv + Fraction(s.count(fav), 10)))}")
        lines.append(f"  survive {s}/off {F._frac(sv)}")
    for s in p["states"]:
        for e in ("on", "off"):
            lines.append(f"  start {s}/{e} {F._frac(x[s] / 2)}")
    lines += [f"  years {p['years']}", "end"]
    del kind_of
    return "\n".join(lines) + "\n"


def neighbours(text: str, wid: str) -> list[tuple[str, str, str]]:
    """(id, rule, text) of the wrong neighbours by the rules of 10.2, each parsed, duplicates of the right world or
    of an earlier neighbour (by content) left out."""
    p = F.parse_one(text)
    base = _strip_comments(text)
    out = []
    for o in O.shift(wid, "\n".join(base), []):
        out.append((wid + o["tag"], "other numbers from the parents", o["text"]))
    has_w = any(w != 1 for sex in ("mother", "father") for w in p["weight"][sex].values())
    if has_w:
        moved = []
        for ln in base:
            w = ln.split()
            if w[0] == "weight":
                ln = "  " + " ".join(["weight", "father" if w[1] == "mother" else "mother"] + w[2:])
            moved.append(ln)
        out.append((wid + ".bias_moved", "the bias moved to the other parent", "\n".join(_with_id(moved, wid + ".bias_moved")) + "\n"))
        nob = [ln for ln in base if ln.split()[0] != "weight"]
        out.append((wid + ".no_bias", "no bias", "\n".join(_with_id(nob, wid + ".no_bias")) + "\n"))
        egg = egg_in_place(text, wid + ".egg_in_place")
        if egg:
            out.append((wid + ".egg_in_place", "an egg factor in its place", egg))
    else:
        add = []
        for ln in base:
            add.append(ln)
            if ln.split()[0] == "transmit" and ln.split()[1] == "father":
                add.append(f"  weight mother {p['units'][0]} 3")
        out.append((wid + ".bias_added", "a bias added", "\n".join(_with_id(add, wid + ".bias_added")) + "\n"))
    for o in O.mirror_sex(wid, "\n".join(base), []):
        out.append((wid + o["tag"], "the sex mirror", o["text"]))
    seen = {L5.identity(L5.parse(text)[0])}
    kept = []
    for nid, rule, t in out:
        bs = L5.parse(t)
        if len(bs) != 1 or bs[0].refusals:
            continue
        idn = L5.identity(bs[0])
        if idn in seen:
            continue
        seen.add(idn)
        kept.append((nid, rule, t))
    return kept


def cmd_worlds() -> int:
    parts = ["# M10's fixture worlds for the measurements of 7.5 and 10.2 (14 specification; section 22).",
             "# The right mechanisms are M9's G1, G2, N1, N2 (m9.l5) and the reading's fen and fen_bykind",
             "# (brought_in_reading/), each with its kinds renamed by the rule of 4.1; each is followed by its wrong",
             "# neighbours by the rules of 10.2, made by calibrate_m10.py worlds. Conjectures, unadmitted.",
             "# Writer: the M10 build agent (LLM-assisted), 2026-12-18.", ""]
    for where, wid in RATE_WORLDS:
        t = renamed(source_text(where, wid))
        t = "\n".join(_strip_comments(t)) + "\n"
        parts.append(f"# right mechanism {wid} (from {where})")
        parts.append(t)
        if (where, wid) in RIGHT:
            for nid, rule, nt in neighbours(t, wid):
                parts.append(f"# neighbour of {wid}: {rule}")
                parts.append(nt)
    with open(WORLDS_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print("wrote", os.path.relpath(WORLDS_FILE, REPO))
    return 0


def fixture() -> dict:
    """{right id: {"text", "neighbours": [(id, rule, text)]}} from fixture_worlds.l5."""
    lines = open(WORLDS_FILE, encoding="utf-8").read().split("\n")
    out, cur, rule = {}, None, None
    bs = {b.id: b for b in L5.parse("\n".join(lines))}
    for ln in lines:
        if ln.startswith("# right mechanism "):
            cur = ln.split()[3]
            out[cur] = {"text": bs[cur].text, "neighbours": []}
        elif ln.startswith("# neighbour of "):
            rule = ln.split(": ", 1)[1]
        elif ln.startswith("world ") and cur and ln.split()[1] != cur:
            nid = ln.split()[1]
            out[cur]["neighbours"].append((nid, rule, bs[nid].text))
    return out


def design_for(p: dict) -> dict:
    d = json.loads(json.dumps(D.BASE_DESIGN))
    return d


# ------------------------------------------------------------------------------------------------ 7.5

def _rate_one(args):
    wid, text = args
    p = F.parse_one(text)
    design = design_for(p)
    L = R.Law(p)
    ser = R.series(p, L)
    laws = C.Laws(p, design)
    refused, by_fam, decisive = 0, {"B": 0, "S": 0, "Y": 0}, 0
    for s in RATE_SEEDS:
        d = D.draw(p, design, s, L, ser)
        c = C.cell(laws, d["record"])
        if c["verdict"] != "holds":
            refused += 1
            for f in by_fam:
                if c["counts"][f]["outside"]:
                    by_fam[f] += 1
            decisive += any(r.get("decisive") for r in c["statistics"])
    n = len(RATE_SEEDS)
    return wid, {"sets": n, "seeds": [RATE_SEEDS[0], RATE_SEEDS[-1]], "refused": refused, "rate": refused / n,
                 "interval95": wilson(refused, n), "refused_by_family": by_fam, "decisive": decisive}


def wilson(k: int, n: int, z: float = 1.959963984540054) -> list[float]:
    if n == 0:
        return [0.0, 1.0]
    ph = k / n
    den = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / den
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return [max(0.0, c - h), min(1.0, c + h)]


def upper_quantile(n: int, rate: float, q: float = 0.999) -> int:
    """The least k with P(Bin(n, rate) <= k) >= q."""
    acc = 0.0
    for k in range(n + 1):
        acc += math.comb(n, k) * rate ** k * (1 - rate) ** (n - k)
        if acc >= q:
            return k
    return n


def cmd_rates(workers: int) -> int:
    fx = fixture()
    jobs = [(wid, fx[wid]["text"]) for _w, wid in RATE_WORLDS]
    t = time.time()
    with Pool(workers) as pool:
        res = dict(pool.map(_rate_one, jobs))
    os.makedirs(OUT, exist_ok=True)
    out = {"what": "7.5: each fixture world's own claim (B, S, Y, exact laws, alpha 1e-4) on 2000 record sets of the "
                   "base design, kinds renamed by the rule", "calibrate": CALIBRATE_VERSION, "seconds": round(time.time() - t),
           "worlds": res,
           "g1_seeds_1_to_20_bound": upper_quantile(20, res["G1"]["rate"])}
    json.dump(out, open(os.path.join(OUT, "rates.json"), "w"), indent=1)
    for w, r in res.items():
        print(w, r["refused"], round(r["rate"], 4), r["refused_by_family"])
    return 0


# ------------------------------------------------------------------------------------------------ 10.2

def all_free(text: str) -> set:
    return set()


def k3_normal(reader_text: str, filled_p: dict, op=None) -> dict:
    """K3's law: REFITS record sets of the refit design drawn from the filled world, the reader world refilled from
    each (and, for an operator output, the operator applied to the refilled world), each statistic's mean and variance
    under each refill; mean of the means, mean of the variances plus the variance of the means."""
    L = R.Law(filled_p)
    ser = R.series(filled_p, L)
    acc: dict = {}
    n = 0
    for i in range(REFITS):
        d = D.draw(filled_p, REFIT_DESIGN, REFIT_SEED + i, L, ser)
        if "refused" in d:
            continue
        rec = d["record"]
        f = F.fill(reader_text, set(), rec, REFIT_DESIGN)
        if f is None:
            continue
        t = f["text"]
        if op is not None:
            outs = [o for o in O.OPERATORS[op[0]]("X", t, []) if o["tag"] == op[1]]
            if not outs:
                continue
            t = outs[0]["text"]
        q = F.parse_one(t)
        if q is None:
            continue
        lw = C.Laws(q, D.BASE_DESIGN, exact=False)
        if lw.na:
            continue
        n += 1
        for fam, mom in (("B", lw.Bmoments), ("S", lw.Smoments), ("Y", lw.Ymoments)):
            for k, (mu, v) in mom.items():
                key = (fam, *(k if isinstance(k, tuple) else (k,)))
                a = acc.setdefault(key, [0.0, 0.0, 0.0])
                m, vv = float(mu), float(v)
                a[0] += m
                a[1] += m * m
                a[2] += vv
    out = {}
    for key, (s1, s2, sv) in acc.items():
        mu = s1 / n
        var_mu = max(0.0, s2 / n - mu * mu)
        out[key] = (Fraction(mu), Fraction(sv / n + var_mu))
    return out


def _cells_kept(p, Ts, families, normal=None) -> bool:
    laws = C.Laws(p, D.BASE_DESIGN, exact=normal is None)
    return all(C.cell(laws, T, families, normal)["verdict"] == "holds" for T in Ts)


def _table_run(args):
    wid, text, neigh, j = args
    p = F.parse_one(text)
    L = R.Law(p)
    ser = R.series(p, L)
    recs = []
    for i in range(4):
        d = D.draw(p, D.BASE_DESIGN, TABLE_SEED + 4 * j + i, L, ser)
        recs.append(d.get("record"))
    if any(r is None for r in recs):
        return wid, j, None
    R1, Ts = recs[0], recs[1:]
    row = {}
    for cid, _rule, ct in [(wid, "right", text)] + neigh:
        res = {}
        k1 = F.fill(ct, set(), R1, D.BASE_DESIGN, round_to=100)
        q1 = F.parse_one(k1["text"]) if k1 else None
        res["K1"] = bool(q1) and _cells_kept(q1, Ts, ("B", "S", "Y"))
        k2 = F.fill(ct, set(), R1, D.BASE_DESIGN)
        q2 = F.parse_one(k2["text"]) if k2 else None
        res["K2"] = bool(q2) and _cells_kept(q2, Ts, ("B", "S"))
        if q2:
            nm = k3_normal(ct, q2)
            res["K3"] = _cells_kept(q2, Ts, ("B", "S", "Y"), normal=nm)
        else:
            res["K3"] = False
        res["filled_not_kept"] = bool(k2 and k2["not_kept"])
        row[cid] = res
    return wid, j, row


def cmd_table(workers: int, n: int) -> int:
    fx = fixture()
    jobs = [(wid, fx[wid]["text"], fx[wid]["neighbours"], j) for _w, wid in RIGHT for j in range(n)]
    t = time.time()
    rows: dict = {}
    with Pool(workers) as pool:
        for wid, j, row in pool.imap_unordered(_table_run, jobs, chunksize=2):
            rows.setdefault(wid, {})[j] = row
    out = {"what": "10.2: the criterion table", "calibrate": CALIBRATE_VERSION, "runs": n, "refits": REFITS,
           "seconds": round(time.time() - t), "worlds": {}}
    for _w, wid in RIGHT:
        runs = [rows[wid][j] for j in range(n) if rows[wid].get(j) is not None]
        cand = [wid] + [nid for nid, _r, _t in fx[wid]["neighbours"]]
        rules = {nid: r for nid, r, _t in fx[wid]["neighbours"]}
        tab = {}
        for c in CRITERIA:
            kept = {cid: sum(1 for r in runs if r[cid][c]) for cid in cand}
            m = len(runs)
            r_ = kept[wid] / m
            wrong = {cid: kept[cid] / m for cid in cand if cid != wid}
            worst = max(wrong, key=lambda k: wrong[k]) if wrong else None
            tab[c] = {"r": r_, "r_interval95": wilson(kept[wid], m), "kept": kept,
                      "f": wrong[worst] if worst else 0.0, "f_neighbour": worst,
                      "f_interval95": wilson(kept[worst], m) if worst else [0.0, 0.0],
                      "margin": r_ - (wrong[worst] if worst else 0.0)}
        out["worlds"][wid] = {"runs_drawn": len(runs), "neighbours": rules, "criteria": tab,
                              "filled_not_kept_runs": sum(1 for r in runs if r[wid]["filled_not_kept"])}
    os.makedirs(OUT, exist_ok=True)
    json.dump(out, open(os.path.join(OUT, "table.json"), "w"), indent=1)
    for wid, v in out["worlds"].items():
        print(wid, {c: (round(v["criteria"][c]["r"], 3), round(v["criteria"][c]["f"], 3), v["criteria"][c]["f_neighbour"])
                    for c in CRITERIA})
    return 0


def name_criterion(table: dict) -> dict:
    s = {c: min(Fraction(w["criteria"][c]["margin"]).limit_denominator(10 ** 6) for w in table["worlds"].values())
         for c in CRITERIA}
    best = max(s.values())
    named = None
    if best > MARGIN:
        named = next(c for c in TIE_ORDER if s[c] == best)
    return {"s": {c: float(v) for c, v in s.items()}, "margin": float(MARGIN), "named": named,
            "rule": "s(c) = least over the right mechanisms of r - f; the largest s(c) above 0.2 names the criterion; "
                    "ties K2, K3, K1; none above 0.2: no criterion names survivors"}


def cmd_name() -> int:
    table = json.load(open(os.path.join(OUT, "table.json")))
    out = name_criterion(table)
    json.dump(out, open(os.path.join(OUT, "named.json"), "w"), indent=1)
    print(out)
    return 0


def main(argv: list[str]) -> int:
    cmd = argv[1]
    workers = int(argv[argv.index("--workers") + 1]) if "--workers" in argv else 3
    if cmd == "worlds":
        return cmd_worlds()
    if cmd == "rates":
        return cmd_rates(workers)
    if cmd == "table":
        n = int(argv[argv.index("--runs") + 1]) if "--runs" in argv else TABLE_N
        return cmd_table(workers, n)
    if cmd == "name":
        return cmd_name()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
