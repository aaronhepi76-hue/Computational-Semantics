"""L1: a small statement language for the construction layer (X008, session S06).

Three kinds of block, one statement per line, each block ended by `end`:

  world <id>        a mechanism that can be run (heredity copying or blending)
  account <id> <name>   kinds, claims over a family of worlds, lines marked unchecked, free words
  problem <id>      the problem in words, the family of worlds, the open list of rival accounts

The parser is strict: a line it does not know is refused with the forms it does know; a block that lacks a
needed line is refused with the missing line named. Nothing is ever filled in.

Claims are drawn from a small menu that the layer supplies (recorded as a limit, criticism C018):
  claim follows <q1> <q2> over <family>     q in {change, copies, carriers}
  claim fades-without-copying over <family>
  knowledge-of over <family>

Running a world gives a series. Each claim is checked world by world and generation by generation; the
universal beyond the family is never checked and is written to the unchecked ledger. For two-allele
one-locus copying worlds the one-generation step of the world and of each account's claim is compiled to
the repository checker's compact format and checked (compile_down).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from fractions import Fraction as F
from itertools import combinations_with_replacement
from typing import Any

WORLD_LINES = {
    "heredity": "heredity copying | heredity blending",
    "locus": "locus <name>: <allele> <allele> ...",
    "per-organism": "per-organism <n>   (copies at the locus per organism; only 2 is run)",
    "survive": "survive <genotype> <share>   |   survive <trait> <a> <b>   (blending: a + b*value)",
    "pass": "pass <heterozygote> <allele> <share>",
    "start": "start <allele> <share>   |   start <value>:<share> <value>:<share> ...   (blending)",
    "trait": "trait <name>   (blending)",
    "run": "run <generations>",
}
ACCOUNT_LINES = {
    "kind": "kind <name>: <words>",
    "claim": "claim follows <q1> <q2> over <family>  |  claim fades-without-copying over <family>",
    "knowledge-of": "knowledge-of over <family>",
    "unchecked": "unchecked: <words>",
    "words": "words: <free words, kept verbatim>",
}
PROBLEM_LINES = {
    "text": "text: <the problem in words>",
    "family": "family <id>: <world ids>",
    "rivals": "rivals: <account ids>   (open: later lines may add more)",
}
QUANTITIES = {"change", "copies", "carriers"}


@dataclass
class Refusal:
    block: str
    line_no: int | None
    line: str | None
    reason: str

    def as_dict(self):
        return self.__dict__.copy()


@dataclass
class Block:
    kind: str
    id: str
    name: str
    lines: list[tuple[int, str]]
    text: str
    parsed: dict = field(default_factory=dict)
    refusals: list[Refusal] = field(default_factory=list)


def split_blocks(src: str) -> list[Block]:
    blocks, cur, buf = [], None, []
    for n, raw in enumerate(src.splitlines(), 1):
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            if cur is not None:
                buf.append(raw)
            continue
        s = line.strip()
        head = s.split()
        if cur is None:
            if head[0] in ("world", "account", "problem") and len(head) >= 2:
                cur = Block(head[0], head[1], " ".join(head[2:]), [], "")
                buf = [raw]
            else:
                blocks.append(Block("?", f"line{n}", "", [(n, s)], raw,
                                    refusals=[Refusal(f"line{n}", n, s, "outside any block; blocks start with world, account or problem")]))
            continue
        buf.append(raw)
        if s == "end":
            cur.text = "\n".join(buf)
            blocks.append(cur)
            cur = None
        else:
            cur.lines.append((n, s))
    if cur is not None:
        cur.text = "\n".join(buf)
        cur.refusals.append(Refusal(cur.id, None, None, "block has no `end` line"))
        blocks.append(cur)
    return blocks


def _frac(x: str) -> F:
    return F(x)


def parse_world(b: Block) -> None:
    p: dict[str, Any] = {"survive": {}, "pass": {}, "start": {}}
    for n, s in b.lines:
        w = s.split()
        k = w[0]
        try:
            if k == "heredity" and len(w) == 2 and w[1] in ("copying", "blending"):
                p["heredity"] = w[1]
            elif k == "locus" and len(w) >= 3 and w[1].endswith(":"):
                p["locus"] = w[1][:-1]
                p["alleles"] = w[2:]
            elif k == "per-organism" and len(w) == 2:
                p["per_organism"] = int(w[1])
            elif k == "trait" and len(w) == 2:
                p["trait"] = w[1]
            elif k == "survive" and len(w) == 3:
                p["survive"][w[1]] = _frac(w[2])
            elif k == "survive" and len(w) == 4:
                p["survive_trait"] = (w[1], _frac(w[2]), _frac(w[3]))
            elif k == "pass" and len(w) == 4:
                p["pass"][w[1]] = (w[2], _frac(w[3]))
            elif k == "start" and len(w) == 3 and ":" not in w[1]:
                p["start"][w[1]] = _frac(w[2])
            elif k == "start" and all(":" in x for x in w[1:]):
                p["start_dist"] = {F(a): F(c) for a, c in (x.split(":") for x in w[1:])}
            elif k == "run" and len(w) == 2:
                p["run"] = int(w[1])
            else:
                forms = "; ".join(WORLD_LINES.values())
                b.refusals.append(Refusal(b.id, n, s, f"not a world line L1 knows. World lines are: {forms}"))
        except (ValueError, ZeroDivisionError) as e:
            b.refusals.append(Refusal(b.id, n, s, f"a number could not be read ({e})"))
    need = ["heredity", "run"]
    if p.get("heredity") == "copying":
        need += ["locus", "per_organism"]
    if p.get("heredity") == "blending":
        need += ["trait", "survive_trait", "start_dist"]
    for k in need:
        if k not in p:
            b.refusals.append(Refusal(b.id, None, None, f"missing: a `{k.replace('_', ' ')}` line"))
    if p.get("heredity") == "copying" and "alleles" in p:
        al = p["alleles"]
        if p.get("per_organism") not in (None, 2):
            b.refusals.append(Refusal(b.id, None, None,
                                      f"per-organism {p.get('per_organism')}: L1 runs only two copies per organism at a locus"))
        gts = ["".join(sorted(g, key=al.index)) for g in combinations_with_replacement(al, 2)]
        p["genotypes"] = gts
        for g in gts:
            if g not in p["survive"]:
                b.refusals.append(Refusal(b.id, None, None, f"missing: survive {g} (every genotype's survival must be stated)"))
        for g in p["survive"]:
            if g not in gts:
                b.refusals.append(Refusal(b.id, None, None, f"survive {g}: not a genotype of locus {p['locus']} ({' '.join(gts)})"))
        for g, (a, sh) in p["pass"].items():
            if g not in gts or g[0] == g[1] or a not in g:
                b.refusals.append(Refusal(b.id, None, None, f"pass {g} {a}: not a heterozygote carrying {a}"))
        if set(p["start"]) | {al[-1]} != set(al) and set(p["start"]) != set(al):
            b.refusals.append(Refusal(b.id, None, None, f"missing: start shares for {set(al) - set(p['start']) - {al[-1]}}"))
    b.parsed = p


def parse_account(b: Block) -> None:
    p: dict[str, Any] = {"kinds": {}, "claims": [], "unchecked": [], "words": []}
    for n, s in b.lines:
        w = s.split()
        k = w[0].rstrip(":")
        if k == "kind" and len(w) >= 3 and w[1].endswith(":"):
            p["kinds"][w[1][:-1]] = " ".join(w[2:])
        elif k == "claim" and len(w) == 6 and w[1] == "follows" and w[4] == "over" and w[2] in QUANTITIES and w[3] in QUANTITIES:
            p["claims"].append({"kind": "follows", "q1": w[2], "q2": w[3], "family": w[5], "line": s})
        elif k == "claim" and len(w) == 4 and w[1] == "fades-without-copying" and w[2] == "over":
            p["claims"].append({"kind": "fades", "family": w[3], "line": s})
        elif k == "knowledge-of" and len(w) == 3 and w[1] == "over":
            p["claims"].append({"kind": "knowledge-of", "family": w[2], "line": s})
        elif s.startswith("unchecked:"):
            p["unchecked"].append(s[len("unchecked:"):].strip())
        elif s.startswith("words:"):
            p["words"].append(s[len("words:"):].strip())
        else:
            forms = "; ".join(ACCOUNT_LINES.values())
            b.refusals.append(Refusal(b.id, n, s, f"not an account line L1 knows. Account lines are: {forms}"))
    if not p["claims"]:
        b.refusals.append(Refusal(b.id, None, None, "missing: at least one `claim` line (an account with no claim states no theory L1 can check; its words are kept)"))
    b.parsed = p


def parse_problem(b: Block) -> None:
    p: dict[str, Any] = {"families": {}, "rivals": [], "text": []}
    for n, s in b.lines:
        if s.startswith("text:"):
            p["text"].append(s[5:].strip())
        elif s.startswith("family ") and ":" in s:
            fid, ws = s[len("family "):].split(":", 1)
            p["families"][fid.strip()] = ws.split()
        elif s.startswith("rivals:"):
            p["rivals"] += s[len("rivals:"):].split()
        else:
            forms = "; ".join(PROBLEM_LINES.values())
            b.refusals.append(Refusal(b.id, n, s, f"not a problem line L1 knows. Problem lines are: {forms}"))
    for k, what in (("text", "text"), ("families", "family"), ("rivals", "rivals")):
        if not p[k]:
            b.refusals.append(Refusal(b.id, None, None, f"missing: a `{what}` line"))
    b.parsed = p


def parse(src: str) -> list[Block]:
    blocks = split_blocks(src)
    for b in blocks:
        {"world": parse_world, "account": parse_account, "problem": parse_problem}.get(b.kind, lambda _b: None)(b)
    return blocks


# ----------------------------------------------------------------------------------------------- runs

LIM = 10 ** 15


def gamete_share(world: dict, g: str, a: str) -> F:
    n = g.count(a)
    if n == 0:
        return F(0)
    if g[0] == g[1]:
        return F(1)
    if g in world["pass"]:
        pa, sh = world["pass"][g]
        return sh if pa == a else 1 - sh
    return F(1, 2)


def start_shares(world: dict) -> dict[str, F]:
    al = world["alleles"]
    s = dict(world["start"])
    rest = [a for a in al if a not in s]
    if len(rest) == 1:
        s[rest[0]] = 1 - sum(s.values())
    return {a: s[a] for a in al}


def step_copying(world: dict, p: dict[str, F]) -> dict:
    al = world["alleles"]
    freq = {}
    for g in world["genotypes"]:
        a, b = g[0], g[1]
        freq[g] = p[a] * p[b] * (1 if a == b else 2)
    W = sum(freq[g] * world["survive"][g] for g in freq)
    nxt, org = {}, {}
    for a in al:
        nxt[a] = sum(freq[g] * world["survive"][g] * gamete_share(world, g, a) for g in freq) / W
        org[a] = sum(freq[g] * world["survive"][g] * F(g.count(a), 2) for g in freq) / W
    return {"next": nxt, "organism_next": org, "mean_survival": W}


def sign(x) -> int:
    return (x > 0) - (x < 0)


def run_copying(world: dict) -> dict:
    p = start_shares(world)
    gens = []
    for t in range(world["run"]):
        st = step_copying(world, p)
        row = {"t": t, "p": {a: float(v) for a, v in p.items()}, "mean_survival": float(st["mean_survival"]),
               "sign_change": {}, "sign_copies": {}, "sign_carriers": {}}
        for a in world["alleles"]:
            row["sign_change"][a] = sign(st["next"][a] - p[a])
            row["sign_copies"][a] = sign(st["next"][a] / p[a] - 1) if p[a] > 0 else 0
            row["sign_carriers"][a] = sign(st["organism_next"][a] - p[a])
        gens.append(row)
        p = {a: v.limit_denominator(LIM) for a, v in st["next"].items()}
    return {"heredity": "copying", "gens": gens, "end": {a: float(v) for a, v in p.items()}}


def run_blending(world: dict) -> dict:
    name, a0, b0 = world["survive_trait"]
    a0, b0 = float(a0), float(b0)
    dist = {float(z): float(c) for z, c in world["start_dist"].items()}
    gens = []
    for t in range(world["run"]):
        surv = {z: max(0.0, a0 + b0 * z) for z in dist}
        W = sum(dist[z] * surv[z] for z in dist)
        sel = {z: dist[z] * surv[z] / W for z in dist}
        mean = sum(z * c for z, c in dist.items())
        cov = sum(c * (z - mean) * (surv[z] - W) for z, c in dist.items())
        new: dict[float, float] = {}
        for z1, c1 in sel.items():
            for z2, c2 in sel.items():
                z = round((z1 + z2) / 2, 9)
                new[z] = new.get(z, 0.0) + c1 * c2
        new_mean = sum(z * c for z, c in new.items())
        var = sum(c * (z - mean) ** 2 for z, c in dist.items())
        gens.append({"t": t, "mean": mean, "variance": var, "mean_survival": W,
                     "sign_change": {name: sign(round(new_mean - mean, 12))},
                     "sign_carriers": {name: sign(round(cov, 12))},
                     "step": new_mean - mean})
        # keep the support finite: values put on a grid of 1/64 (first run without this did not finish:
        # the support doubles each generation). The grid moves the mean by less than 1/128 per step.
        merged: dict[float, float] = {}
        for z, c in new.items():
            zz = round(z * 64) / 64
            merged[zz] = merged.get(zz, 0.0) + c
        dist = merged
    return {"heredity": "blending", "gens": gens, "end": {"mean": gens[-1]["mean"] + gens[-1]["step"]}}


def run_world(world: dict) -> dict:
    return run_copying(world) if world["heredity"] == "copying" else run_blending(world)


# ------------------------------------------------------------------------------------------- claims

def check_follows(claim: dict, world: dict, run: dict) -> dict:
    q1, q2 = claim["q1"], claim["q2"]
    if "copies" in (q1, q2) and run["heredity"] != "copying":
        return {"verdict": "not applicable", "why": "no copies in a world whose heredity is not copying"}
    k1, k2 = f"sign_{q1}", f"sign_{q2}"
    fails = []
    for row in run["gens"]:
        for a in row[k1]:
            if row[k1][a] != row[k2][a]:
                fails.append({"t": row["t"], "variant": a, q1: row[k1][a], q2: row[k2][a]})
    return {"verdict": "holds" if not fails else "fails", "generations_checked": len(run["gens"]),
            "failures": len(fails), "first_failures": fails[:4]}


def check_fades(claim: dict, world: dict, run: dict) -> dict:
    if run["heredity"] == "copying":
        return {"verdict": "not applicable", "why": "the claim is about worlds without copying"}
    s0, s1 = abs(run["gens"][0]["step"]), abs(run["gens"][-1]["step"])
    ratio = s1 / s0 if s0 else float("nan")
    return {"verdict": "holds" if ratio < 0.01 else "fails", "first_step": s0, "last_step": s1, "ratio": ratio}


def spreads(run: dict, a: str) -> bool:
    if run["heredity"] != "copying":
        return run["end"]["mean"] > run["gens"][0]["mean"] + 1e-9
    return run["end"][a] > run["gens"][0]["p"][a] + 1e-9


def knowledge_of(claim: dict, world: dict, run: dict) -> dict:
    """My reading, not the owner's: a variant that spreads is knowledge of a feature of its world if
    neutralising that feature (passing made Mendelian; survival made equal) stops the spread."""
    if run["heredity"] != "copying":
        return {"verdict": "not applicable", "why": "no variants that are copied"}
    out = {}
    w_pass = dict(world, **{"pass": {}})
    w_surv = dict(world, **{"survive": {g: F(1) for g in world["survive"]}})
    r_pass, r_surv = run_copying(w_pass), run_copying(w_surv)
    for a in world["alleles"]:
        if not spreads(run, a):
            continue
        sp, ss = spreads(r_pass, a), spreads(r_surv, a)
        feat = [f for f, kept in (("passing", sp), ("survival", ss)) if not kept]
        out[a] = {"spreads": True, "with passing made Mendelian": sp, "with survival made equal": ss,
                  "knowledge of": feat or ["neither feature alone"]}
    return {"verdict": "read", "variants": out}


CHECKS = {"follows": check_follows, "fades": check_fades, "knowledge-of": knowledge_of}


def coming_apart(run: dict) -> list[dict]:
    """X003 definition A: an allele's change differs in sign from what organism accounting gives."""
    if run["heredity"] != "copying":
        return []
    return [{"t": r["t"], "variant": a, "change": r["sign_change"][a], "carriers": r["sign_carriers"][a]}
            for r in run["gens"] for a in r["sign_change"] if r["sign_change"][a] != r["sign_carriers"][a]]


# --------------------------------------------------------------------------------------- compile down

def compile_down(world_id: str, world: dict, base: dict, claims: dict[str, dict], mode: str = "strengthened_v1") -> dict:
    """M1 copy: X008's compile_down with the mode as an argument, returning per cell the status, the conjunct
    statuses, the envelope's details and the counterexample with both sides, and the spec compiled (for the
    origin). Everything else is X008's: one generation of a two-allele copying world, relative to a base world,
    into the checker's compact format. Parameters that differ from the base become knobs (baseline = base
    value, edit = this world's value); the rest are written in as constants. Each account's claim gives a
    candidate update: `copies` reads every passing share; `carriers` passes halves."""
    if world["heredity"] != "copying" or len(world["alleles"]) != 2:
        return {"compiled": False, "why": "compile_down handles only two-allele one-locus copying worlds"}
    if base["heredity"] != "copying" or base["alleles"] != world["alleles"]:
        return {"compiled": False, "why": "base world has other alleles"}
    from fable_harness.ir import load_compact_spec
    from fable_harness.kernel import check_account

    A, a = world["alleles"]
    gAA, gAa, gaa = world["genotypes"]
    p0 = start_shares(world)[A]
    het_share = gamete_share(world, gAa, A)
    base_share = gamete_share(base, gAa, A)
    params = {"sAA": (base["survive"][gAA], world["survive"][gAA]),
              "sAa": (base["survive"][gAa], world["survive"][gAa]),
              "saa": (base["survive"][gaa], world["survive"][gaa]),
              "t": (base_share, het_share)}
    knobbed = {k: v for k, v in params.items() if v[0] != v[1]}

    def term(x, k, read=True):
        if k == "t" and not read:
            return "(1/2)"
        return x(k) if k in knobbed else f"({params[k][1]})"

    def org(prefix: str, reads_t: bool) -> dict:
        x = (lambda n: n) if prefix == "" else (lambda n: prefix + n)
        P = x("p0")
        rel = (f"{x('p1')} * ({P}*{P}*{term(x,'sAA')} + 2*{P}*(1-{P})*{term(x,'sAa')} + (1-{P})*(1-{P})*{term(x,'saa')})"
               f" == {P}*{P}*{term(x,'sAA')} + 2*{P}*(1-{P})*{term(x,'sAa')}*{term(x,'t', reads_t)}")
        ports = {x("p0"): "real", x("p1"): "real"}
        knobs = []
        for k, (b0, v) in knobbed.items():
            ports[x(k)] = "real"
            knobs.append({"comp_id": f"K{prefix}{k}", "port_id": x(k), "edit_id": x(f"edit_{k}"),
                          "values": [str(v)], "baseline": [str(b0)]})
        return {"org_id": f"ORG_{prefix or 'W'}", "ports": ports, "knobs": knobs,
                "relations": {f"{prefix}Init": f"{x('p0')} == {p0}", f"{prefix}Gen": rel}}

    contract = ["id"] + [f"edit_{k}" for k in knobbed]
    out = {"compiled": True, "world": world_id, "knobs": {k: [str(b0), str(v)] for k, (b0, v) in knobbed.items()},
           "constants": {k: str(v[1]) for k, v in params.items() if k not in knobbed} | {"p0": str(p0)},
           "mode": mode, "verdicts": {}}
    for acc, q in claims.items():
        prefix = f"{acc}_"
        reads_t = q == "copies"
        names = ["p0", "p1"] + list(knobbed)
        spec = {
            "target_org": org("", True),
            "question": {"question_id": f"q_{world_id}", "cfs_semantics_mode": mode,
                         "query": {"kind": "production", "target_ports": ["p1"]},
                         "contract_pairs": contract, "auto_exclude_other_edits": True},
            "candidate": {
                "candidate_id": f"cand_{acc}", "cfs_semantics_mode": mode,
                "model_org": org(prefix, reads_t),
                "transport": {"glossary": {
                    "port_glossary": {n: prefix + n for n in names},
                    "comp_glossary": {**{f"K{k}": f"K{prefix}{k}" for k in knobbed},
                                      "Init": f"{prefix}Init", "Gen": f"{prefix}Gen"},
                    "edit_glossary": {"id": "id", **{f"edit_{k}": f"{prefix}edit_{k}" for k in knobbed}},
                }},
                "active_gamma": [f"K{prefix}{k}" for k in knobbed] + [f"{prefix}Init", f"{prefix}Gen"],
            },
        }
        if not knobbed:
            out["verdicts"][acc] = {"status": "not compiled", "why": "world equals the base: no edit to ask about"}
            continue
        try:
            b = load_compact_spec(spec)
            v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
            out["verdicts"][acc] = {"status": v.status, "claim_quantity": q, "mode": mode, **_m1_cell(v), "_spec": spec}
        except Exception as e:  # recorded, not hidden
            out["verdicts"][acc] = {"status": "error", "error": f"{type(e).__name__}: {e}"[:500]}
    return out


def _m1_cell(v) -> dict:
    """M1: the conjunct statuses and details as the checker returns them, and the counterexample, both sides."""
    import json as _json
    d = _json.loads(v.details_json) if v.details_json else {}

    def fr(z):
        val = z.get("value")
        return f"{val['num']}/{val['den']}" if isinstance(val, dict) and "num" in val else str(val)
    ce = None
    if v.counterexample is not None:
        raw = v.counterexample.model_dump()
        ce = {"kind": type(v.counterexample).__name__, "pair": raw.get("edit_id"), "direction": raw.get("direction"),
              "y": {z["port_id"]: fr(z) for z in (raw.get("y_witness") or [])},
              "z": {z["port_id"]: fr(z) for z in (raw.get("z_witness") or [])},
              "raw": raw}
    return {"conjunct_status": d.get("conjunct_status"), "nc_failed_clause": d.get("nc_failed_clause"),
            "details": d, "counterexample": ce}


# ------------------------------------------------------------------------------------------- record

class Record:
    """Append-only JSON lines. Every event carries the statement text it is about, or its id."""

    def __init__(self, path: str):
        self.path = path

    def add(self, event: dict) -> None:
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(event, default=str, ensure_ascii=False) + "\n")

    def read(self) -> list[dict]:
        try:
            with open(self.path, encoding="utf-8") as f:
                return [json.loads(x) for x in f if x.strip()]
        except FileNotFoundError:
            return []
