"""An independent check of M7's compiled relation texts (fix round 1, ruling 5; review 1.4).

It does not import compile_m7. Each compiled relation is compared with:
- the text X010's brought-in scripts write: `run.py`'s `build_spec` for the main form, and `run_v4.py`'s for X010's form;
- decision 6's conjuncts, written out again here from the specification's text (3.3);
- the at-state pins (5.3);
- the knob and edit values, read from the worlds of `run.py`.

The test hands it the compiled organizations.

Writer: the second agent who re-ran M7 (LLM-assisted) wrote the comparison of cores and conjuncts, in
`.superpowers/bridge/m7_build/rerun/scratch/indep_text.py`. The M7 build agent (LLM-assisted) brought it in on
2026-12-17 and extended it to the knob, edit and pin relations and to the base that is a world (A2).
"""
from __future__ import annotations

import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
X010_DIR = os.path.join(HERE, "..", "brought_in", "x010")


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, os.path.join(X010_DIR, file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


X = _load("indep_x010_run", "run.py")
V4 = _load("indep_x010_run_v4", "run_v4.py")
BASE, _WS = X.worlds()
TAGS = ["E0", "L0", "L001", "L01", "L05", "H0", "H001", "H01", "H05", "N"]
WORLDS = dict(zip(TAGS, _WS))
SH = [f"x0_{h}" for h in range(4)] + [f"x1_{h}" for h in range(4)] + ["pA0", "pA1"]
PARAMS = ("r", "sA1", "sA2")
PIN_ORDER = ("x0_0", "x0_1", "x0_2", "x0_3", "pA0", "r", "sA1", "sA2")


def base_world(tag: str, base: str):
    """X010's base, or the specification's world base (3.7): the family member with r = 0, or r = 1/2 for that member."""
    if base == "x010":
        return BASE
    fam = tag[0]
    return WORLDS[fam + ("05" if tag == fam + "0" else "0")]


def params(w) -> dict:
    return {"r": w["r"], "sA1": w["wA"][1], "sA2": w["wA"][2]}


def ports_in(text: str, pre: str) -> list[str]:
    toks = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", text))
    return [t[len(pre):] for t in toks if pre == "" or t.startswith(pre)]


def expect_bounds(core: str, ports: list[str], bound: str, pre: str, mean: str | None, pins: dict | None) -> str:
    x = lambda n: pre + n  # noqa: E731
    parts = [f"({core})"] + [f"{x(p)} <= 1" for p in SH if p in ports]
    if "r" in ports:
        parts.append(f'{x("r")} <= 1/2')
    parts += [f"{x(p)} <= 1" for p in ("sA1", "sA2") if p in ports]
    if bound == "state":
        if all(f"x0_{h}" in ports for h in range(4)):
            parts.append(" + ".join(x(f"x0_{h}") for h in range(4)) + " == 1")
        if mean:
            parts.append(f"({mean}) > 0")
    if pins:
        parts += [f"{x(p)} == {pins[p]}" for p in PIN_ORDER if p in ports and p in pins]
    return " and ".join(parts)


def pins_of(w) -> dict:
    out = {f"x0_{h}": X.s(w["start"][h]) for h in range(4)}
    out["pA0"] = X.s(w["start"][0] + w["start"][1])
    out.update({n: X.s(v) for n, v in params(w).items()})
    return out


def differences(org: dict, tag: str, form: str, base: str, bound: str, kind: str, at_state: bool,
                extra_m: list[str] | None = None) -> list[tuple]:
    """Every relation of the compiled organization `org` that is not what the scripts' text and the specification
    give; [] when all agree. `kind` is "true" for the target, else the account (Gm, Gm4, Gl, Gh)."""
    pre = "" if kind == "true" else ("Gm" if kind == "Gm4" else kind) + "_"
    w = WORLDS[tag]
    b = BASE if at_state else base_world(tag, base)
    mod = X if form == "spec" else V4
    acc = {"true": "Gh", "Gm": "Gm", "Gm4": "Gm", "Gl": "Gl", "Gh": "Gh"}[kind]
    ref, knobbed = mod.build_spec(w, b, acc, 1)
    rrel = (ref["target_org"] if kind == "true" else ref["candidate"]["model_org"])["relations"]
    pw, pb = params(w), params(b)
    pins = pins_of(w) if at_state else None
    out = []
    names = set(org["relations"])
    for n in knobbed:   # the knob component and, outside the at-state form, its value at the world's edit
        k = f"K{pre}{n}"
        want = f"{pre}{n} == {X.s(pw[n] if at_state else pb[n])}"
        if org["relations"].get(k) != want:
            out.append((tag, form, kind, bound, k, "knob"))
        names.discard(k)
        if not at_state:
            ke = f"{k}@{pre}e_{tag}"
            if org["relations"].get(ke) != f"{pre}{n} == {X.s(pw[n])}":
                out.append((tag, form, kind, bound, ke, "edit"))
            names.discard(ke)
    for name in sorted(names):
        text = org["relations"][name]
        core = rrel.get(name)
        if core is None:
            out.append((tag, form, kind, bound, name, "no reference"))
            continue
        if text == core:   # a parameter component (I_h, Gl_I): no bounds
            if not re.match(rf"^{re.escape(pre)}I(_\d)?$", name):
                out.append((tag, form, kind, bound, name, "bare"))
            continue
        m = re.match(r"^\S+ \* \((.*)\) == ", core)
        mean = m.group(1) if m else None
        ports = [p for p in ports_in(core, pre) if p in SH + list(PARAMS)]
        want = expect_bounds(core, ports, bound, pre, mean, pins)
        if extra_m and name == f"{pre}M":
            want = want + " and " + " and ".join(extra_m)
        if text != want:
            out.append((tag, form, kind, bound, name, "text"))
    return out
