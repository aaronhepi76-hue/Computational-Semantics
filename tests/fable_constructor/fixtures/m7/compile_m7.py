"""M7's compile (11_m7_checker_share_specification.md, sections 3 and 5.3, and the alternatives of section 3.7):
X010's thirty one-generation checks written again with components, `nonneg_real` sorts, bounds in each relation and
one joint edit per world; the at-state form; the alternatives (the contract's order, a base that is a world, X010's
form with PM kept and v4's Gm); and the control's specs from the brought-in run_v4.py, unchanged.

The relation texts are X010's (`run.py`'s `hap_step`, `P{t}`, `I_h`, Gm's `M`, Gl's `L0`; `run_v4.py`'s `PM` and v4's
Gm), rebuilt here because X010 writes them inside a closure; the bounds and pins are appended as section 3.3 and 5.3
say. Fixture code: it knows this case; the package does not.

Writer: the M7 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
X010_DIR = os.path.join(HERE, "..", "brought_in", "x010")
RUN_PY = os.path.abspath(os.path.join(X010_DIR, "run.py"))
RUN_V4_PY = os.path.abspath(os.path.join(X010_DIR, "run_v4.py"))


def _load(name: str, path: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


X = _load("x010_run", RUN_PY)          # the runner and the worlds (run.py, unchanged)
V4 = _load("x010_run_v4", RUN_V4_PY)   # the control's build_spec (run_v4.py, unchanged)

NA, NB, hap, s = X.NA, X.NB, X.hap, X.s
BASE, _WS = X.worlds()
TAGS = ["E0", "L0", "L001", "L01", "L05", "H0", "H001", "H01", "H05", "N"]
WORLDS = dict(zip(TAGS, _WS))
PARAMS = ("r", "sA1", "sA2")
STATE_VARS = ("x0_0", "x0_1", "x0_2", "x0_3", "r", "sA1", "sA2")
PIN_ORDER = ("x0_0", "x0_1", "x0_2", "x0_3", "pA0", "r", "sA1", "sA2")
SHARES = tuple(f"x0_{h}" for h in range(4)) + tuple(f"x1_{h}" for h in range(4)) + ("pA0", "pA1")
FAMILY = {"L0": "L", "L001": "L", "L01": "L", "L05": "L", "H0": "H", "H001": "H", "H01": "H", "H05": "H"}
CAPS = {"per_call_timeout_ms": 20000, "per_loop_timeout_ms": 40000}
LONG_CAPS = {"per_call_timeout_ms": 60000, "per_loop_timeout_ms": 120000}
ACCOUNT_KINDS = {"Gm": "Gm", "Gm4": "Gm", "Gl": "Gl", "Gh": "Gh"}   # model kind -> the account whose claim it is
UPDATE_COMPONENTS = {"Gm": ["Gm_M"], "Gm4": ["Gm_M"], "Gl": ["Gl_L0"], "Gh": [f"Gh_G0_{h}" for h in range(4)]}


def params_of(w: dict) -> dict:
    return {"r": w["r"], "sA1": w["wA"][1], "sA2": w["wA"][2]}


def base_of(tag: str, base: str) -> tuple[str, dict]:
    """The base a target is compiled against: X010's (`x010`), or a world (`world`): the member of the world's family
    (worlds with its start and constants) with r = 0, or for that member the one with r = 1/2 (section 3.7).
    E0 and N have no other world with their start and constants: no target (refused)."""
    if base == "x010":
        return "base", BASE
    fam = FAMILY.get(tag)
    if fam is None:
        raise ValueError(f"no world shares {tag}'s start and constants")
    b = fam + ("05" if tag == fam + "0" else "0")
    return b, WORLDS[b]


def knobs(w: dict, b: dict) -> dict:
    """The parameters that differ from the base, in the order r, sA1, sA2: name -> (base value, world value)."""
    pw, pb = params_of(w), params_of(b)
    return {n: (pb[n], pw[n]) for n in PARAMS if pb[n] != pw[n]}


def bounded(rel: str, names: list[str], x, bound: str, mean: str | None, pins: dict | None) -> str:
    """Decision 6: (<relation>) and <= 1 on each share the relation mentions, <= 1/2 on r, <= 1 on sA1, sA2; under
    `state` also the simplex (where all four x0 are mentioned) and the mean > 0; then the at-state pins (5.3).
    `names` are the relation's ports without the account's prefix; `x` gives a name its prefix."""
    parts = [f"({rel})"]
    parts += [f"{x(p)} <= 1" for p in SHARES if p in names]
    parts += [f"{x(p)} <= 1/2" for p in ("r",) if p in names]
    parts += [f"{x(p)} <= 1" for p in ("sA1", "sA2") if p in names]
    if bound == "state":
        if all(f"x0_{h}" in names for h in range(4)):
            parts.append(" + ".join(x(f"x0_{h}") for h in range(4)) + " == 1")
        if mean:
            parts.append(f"({mean}) > 0")
    if pins:
        parts += [f"{x(p)} == {pins[p]}" for p in PIN_ORDER if p in names and p in pins]
    return " and ".join(parts)


def pins_of(w: dict) -> dict:
    p = params_of(w)
    out = {f"x0_{h}": s(w["start"][h]) for h in range(4)}
    out["pA0"] = s(w["start"][0] + w["start"][1])
    out.update({n: s(p[n]) for n in PARAMS})
    return out


class Org:
    """One organization of a target: the true step (`true`) or an account (`Gm`, `Gm4`, `Gl`, `Gh`), with its components,
    the port each component writes, and its relations; `form` "x010" gives the true step X010's component PM."""

    def __init__(self, tag: str, base: str, bound: str, form: str = "spec", at_state: bool = False):
        self.tag, self.bound, self.form, self.at_state = tag, bound, form, at_state
        self.w = WORLDS[tag]
        self.base_id, self.b = base_of(tag, base)
        self.K = knobs(self.w, self.b)
        if at_state:
            self.K = {n: (v, v) for n, (_, v) in knobs(self.w, BASE).items()} if base == "x010" else \
                {n: (v, v) for n, (_, v) in self.K.items()}
        self.pins = pins_of(self.w) if at_state else None

    def build(self, prefix: str, kind: str) -> tuple[dict, dict]:
        x = (lambda n: n) if prefix == "" else (lambda n: prefix + n)
        K, w = self.K, self.w
        pw = params_of(w)
        comps: dict[str, list[str]] = {}
        rels: dict[str, str] = {}
        writes: dict[str, str] = {}

        def par(n: str, reads: bool = True) -> str:
            if n == "r" and not reads:
                return "(0)"
            return x(n) if n in K else s(pw[n])

        def wa(c: int) -> str:
            return "(1)" if c == 0 else par("sA1" if c == 1 else "sA2")

        def wb(c: int) -> str:
            return s(w["wB"][c])

        def knobbed(names) -> list[str]:
            return [x(n) for n in names if n in K]

        def add(name: str, text: str, ports: list[str], writes_port: str | None, param: bool = False,
                mean: str | None = None) -> None:
            comps[name] = list(ports)
            names = [p[len(prefix):] for p in ports]
            rels[name] = text if param else bounded(text, names, x, self.bound, mean, self.pins)
            if writes_port is not None:
                writes[writes_port] = name

        X0 = [x(f"x0_{h}") for h in range(4)]
        if kind in ("true", "Gh", "Gm", "Gm4"):
            for h in range(4):
                add(f"{prefix}I_{h}", f"{x(f'x0_{h}')} == {s(w['start'][h])}", [x(f"x0_{h}")], x(f"x0_{h}"), param=True)
            add(f"{prefix}P0", f"{x('pA0')} == {x('x0_0')} + {x('x0_1')}", [x("pA0"), x("x0_0"), x("x0_1")], x("pA0"))
        if kind in ("true", "Gh"):
            reads_r = kind == "true"
            r = par("r", reads_r)
            terms_w, contrib = [], {h: [] for h in range(4)}
            for i in range(4):
                for j in range(4):
                    g = f"{X0[i]}*{X0[j]}*{wa(NA[i] + NA[j])}*{wb(NB[i] + NB[j])}"
                    terms_w.append(g)
                    for kk, coef in ((i, f"(1-{r})/2"), (j, f"(1-{r})/2"), (hap(NA[i], NB[j]), f"{r}/2"),
                                     (hap(NA[j], NB[i]), f"{r}/2")):
                        contrib[kk].append(f"{g}*{coef}")
            wbar = " + ".join(terms_w)
            for h in range(4):
                ports = X0 + [x(f"x1_{h}")] + (knobbed(["r"]) if reads_r else []) + knobbed(["sA1", "sA2"])
                add(f"{prefix}G0_{h}", f"{x(f'x1_{h}')} * ({wbar}) == " + " + ".join(contrib[h]), ports, x(f"x1_{h}"),
                    mean=wbar)
            add(f"{prefix}P1", f"{x('pA1')} == {x('x1_0')} + {x('x1_1')}", [x("pA1"), x("x1_0"), x("x1_1")], x("pA1"))
        if kind in ("Gm", "Gm4") or (kind == "true" and self.form == "x010"):
            v4 = kind != "Gm"   # v4's Gm and PM write x0_1 as pA0 - x0_0 (run_v4.py)

            def Xm(h: int) -> str:
                return f"({x('pA0')} - {x('x0_0')})" if (v4 and h == 1) else x(f"x0_{h}")
            w_terms, m_terms = [], []
            for i in range(4):
                for j in range(4):
                    g = f"{Xm(i)}*{Xm(j)}*{wa(NA[i] + NA[j])}*{wb(NB[i] + NB[j])}"
                    w_terms.append(g)
                    m_terms.append(f"{g}*({NA[i] + NA[j]}/2)")
            mean = " + ".join(w_terms)
            ports = ([x("x0_0"), x("x0_2"), x("x0_3"), x("pA0")] if v4 else X0) + [x("pA1")] + knobbed(["sA1", "sA2"])
            name = "PM" if kind == "true" else f"{prefix}M"
            add(name, f"{x('pA1')} * ({mean}) == " + " + ".join(m_terms), ports,
                None if kind == "true" else x("pA1"), mean=mean)
        if kind == "Gl":
            add(f"{prefix}I", f"{x('pA0')} == {s(w['start'][0] + w['start'][1])}", [x("pA0")], x("pA0"), param=True)
            P = x("pA0")
            num = f"{P}*{P}*{wa(2)} + {P}*(1-{P})*{wa(1)}"
            den = f"{P}*{P}*{wa(2)} + 2*{P}*(1-{P})*{wa(1)} + (1-{P})*(1-{P})"
            add(f"{prefix}L0", f"{x('pA1')} * ({den}) == {num}", [x("pA0"), x("pA1")] + knobbed(["sA1", "sA2"]),
                x("pA1"), mean=den)
        knob_comps = []
        for n, (b0, v) in K.items():
            c = f"K{prefix}{n}"
            add(c, f"{x(n)} == {s(b0)}", [x(n)], x(n), param=True)
            knob_comps.append(c)
        edits: list = ["id"]
        if not self.at_state:
            e = x(f"e_{self.tag}")
            edits.append({"edit_id": e, "kind": "rel_replace", "repl": knob_comps})
            for n, c in zip(K, knob_comps):
                rels[f"{c}@{e}"] = f"{x(n)} == {s(K[n][1])}"
        ports = {p: "nonneg_real" for c in comps.values() for p in c}
        org = {"org_id": "ORG_" + (prefix.rstrip("_") or "T"), "identity_edit": "id", "ports": ports,
               "components": comps, "edits": edits, "relations": rels}
        return org, writes


# ------------------------------------------------------------------------------------------------ the cell's spec

def question(tag: str, order: str, at_state: bool) -> dict:
    if at_state:
        pairs = ["id"]
    else:
        pairs = ["id", f"e_{tag}"] if order == "ie" else [f"e_{tag}", "id"]
    return {"question_id": "q_at_state" if at_state else f"q_{tag}", "cfs_semantics_mode": "strengthened_v1",
            "query": {"kind": "production", "target_ports": ["pA1"]}, "contract_pairs": pairs,
            "contract_provenance": "declared", "scope_exclusions": []}


def instantiate(template: dict, model_components: list[str]) -> dict[str, list[str]]:
    """A stated map, written over `<h>` and `<n>` (section 4.1), for the components of one model organization."""
    out: dict[str, list[str]] = {}
    for m in model_components:
        for pat, anchors in template.items():
            for h in ("0", "1", "2", "3"):
                for n in PARAMS:
                    cand = pat.replace("<h>", h).replace("<n>", n)
                    if cand == m:
                        out[m] = [a.replace("<h>", h).replace("<n>", n) for a in anchors]
    missing = [m for m in model_components if m not in out]
    if missing:
        raise ValueError(f"the stated map names no anchors for {missing}")
    return out


def cell_spec(tag: str, form: str, base: str, order: str, bound: str, kind: str, lam: dict, variant: str,
              at_state: bool = False, extra_m: list[str] | None = None) -> dict:
    """One cell's spec. `extra_m` (fix round 1, ruling 4: the cells Gm4-Bv) are conjuncts appended to the model's
    `Gm_M`: decision 6's state bound written over v4's own ports."""
    o = Org(tag, base, bound, form, at_state)
    target, _ = o.build("", "true")
    pre = ("Gm" if kind == "Gm4" else kind) + "_"
    model, _ = o.build(pre, kind)
    if extra_m:
        model["relations"]["Gm_M"] = model["relations"]["Gm_M"] + " and " + " and ".join(extra_m)
    tau = {"id": "id"} if at_state else {"id": "id", f"e_{tag}": f"{pre}e_{tag}"}
    pi = {p: p[len(pre):] for p in model["ports"]}
    cand = {"candidate_id": f"cand_{variant}", "cfs_semantics_mode": "strengthened_v1", "model_org": model,
            "transport": {"transport_id": f"tr_{variant}", "tau": tau, "lam": lam, "pi": pi},
            "active_gamma": list(model["components"]), "author_boundary_tag": "inside_beta"}
    return {"target_org": target, "question": question(tag, order, at_state), "candidate": cand}


def orgs_for_rule(tag: str, form: str, base: str, bound: str, kind: str) -> dict:
    """What the footprint rule reads for one target and account: both organizations, both writer assignments and the
    port map (decision 10). The writer assignments are filed as `assignment` inputs; the checker never sees them."""
    o = Org(tag, base, bound, form)
    target, tw = o.build("", "true")
    pre = ("Gm" if kind == "Gm4" else kind) + "_"
    model, mw = o.build(pre, kind)
    return {"target": target, "model": model, "target_writes": tw, "model_writes": mw,
            "port_map": {p: p[len(pre):] for p in model["ports"]}}


def control_spec(tag: str, account: str) -> dict:
    """The control (decision 16): run_v4.build_spec, unchanged, k = 1, X010's base."""
    spec, _ = V4.build_spec(WORLDS[tag], BASE, account, 1)
    return spec


def control_step_spec(tag: str, gm_m_anchors: list[str]) -> dict:
    """The like-for-like control (fix round 1, ruling 3): the control's Gm as run_v4.build_spec writes it, with its
    glossary rewritten as a lam transport and Gm_M anchored to the step (`gm_m_anchors`) instead of to PM. tau is the
    edit glossary, pi the port glossary inverted, lam the component glossary inverted with Gm_M's entry replaced.
    Everything else (PM in the target, real sorts, no bounds, X010's knob edits, auto_exclude_other_edits) is
    run_v4.py's."""
    spec, _ = V4.build_spec(WORLDS[tag], BASE, "Gm", 1)
    g = spec["candidate"]["transport"]["glossary"]
    lam: dict[str, list[str]] = {}
    for t, m in g["comp_glossary"].items():
        lam.setdefault(m, []).append(t)
    lam["Gm_M"] = list(gm_m_anchors)
    spec["candidate"]["transport"] = {"transport_id": "tr_control_step", "tau": dict(g["edit_glossary"]), "lam": lam,
                                      "pi": {v: k for k, v in g["port_glossary"].items()}}
    return spec


# ------------------------------------------------------------------------------------------------ the runner (5.4)

def runner_verdicts(tag: str) -> dict:
    """X010's exact runner at the world's start: (pA) A's next share; (grain) Gh's four haplotype shares."""
    w = WORLDS[tag]
    true_x, true_m = X.step_exact(list(w["start"]), w["wA"], w["wB"], w["r"])
    gh_x, _ = X.step_exact(list(w["start"]), w["wA"], w["wB"], F(0))
    true_p = true_x[0] + true_x[1]
    gl = X.gl_exact(w["start"][0] + w["start"][1], w["wA"])
    pa = {"Gm": true_m == true_p, "Gl": gl == true_p, "Gh": gh_x[0] + gh_x[1] == true_p}
    grain = dict(pa, Gh=gh_x == true_x)
    return {"pA": pa, "grain": grain}


def world_values(tag: str) -> dict[str, F]:
    w = WORLDS[tag] if tag != "base" else BASE
    out = {f"x0_{h}": w["start"][h] for h in range(4)}
    out.update(params_of(w))
    return out


def constants_of(tag: str, base: str) -> dict:
    """The values a target writes in (5.3): B's survivals, and A's where not knobbed."""
    o = Org(tag, base, "box")
    out = {"wB": [str(v) for v in o.w["wB"]]}
    for n in ("sA1", "sA2"):
        if n not in o.K:
            out[n] = str(params_of(o.w)[n])
    return out


def candidates(tag: str, base: str) -> list[str]:
    c = constants_of(tag, base)
    out = []
    for t in TAGS:
        w = WORLDS[t]
        ok = [str(v) for v in w["wB"]] == c["wB"] and all(str(params_of(w)[n]) == c[n] for n in ("sA1", "sA2") if n in c)
        if ok:
            out.append(t)
    return out
