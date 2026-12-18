"""M10's blind operators on sexed worlds (14 specification, section 9.2), in the form of M6 section 7: pure functions
from a world's id, its text and the family's stated arguments to texts, each output headed `world <source id><tag>`.

- mirror_sex: `mother` and `father` swapped in the world's transmit and weight lines; tag `.mirror_sex`.
- drop: for each weight line, the world without it (`.drop_weight_<sex>_<unit>`); for each key of its egg-pass
  lines, the world without that key's lines (`.drop_eggpass_<key>`, `/` written `_`).
- shift: one unit moved from father to mother (`.shift_mother`) and from mother to father (`.shift_father`), each
  where the result is at least 0.

They read only the text and the arguments. An output the parser refuses is filed as a refusal by the driver (M6
7.9), not here. Imports: `__future__` and `re` only (variation.static_check's default allowed list).

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import re

SEXES = ("mother", "father")


def _split(text):
    lines = text.split("\n")
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def _words(line):
    return line.split("#", 1)[0].split()


def _header(lines, source_id, tag):
    out = list(lines)
    for i, ln in enumerate(out):
        w = _words(ln)
        if w and w[0] == "world":
            out[i] = "world " + source_id + tag
            break
    return out


def _join(lines):
    return "\n".join(lines) + "\n"


def mirror_sex(source_id, text, args):
    lines = _split(text)
    out = []
    for ln in lines:
        w = _words(ln)
        if w and w[0] in ("transmit", "weight") and len(w) >= 2 and w[1] in SEXES:
            other = "father" if w[1] == "mother" else "mother"
            lead = ln[:len(ln) - len(ln.lstrip())]
            ln = lead + " ".join([w[0], other] + w[2:])
        out.append(ln)
    return [{"tag": ".mirror_sex", "text": _join(_header(out, source_id, ".mirror_sex"))}]


def drop(source_id, text, args):
    lines = _split(text)
    res = []
    for i, ln in enumerate(lines):
        w = _words(ln)
        if w and w[0] == "weight" and len(w) == 4:
            tag = ".drop_weight_" + w[1] + "_" + w[2]
            rest = lines[:i] + lines[i + 1:]
            res.append({"tag": tag, "text": _join(_header(rest, source_id, tag))})
    keys = []
    for ln in lines:
        w = _words(ln)
        if w and w[0] == "egg-pass" and len(w) == 4 and w[1] not in keys:
            keys.append(w[1])
    for k in keys:
        tag = ".drop_eggpass_" + re.sub(r"/", "_", k)
        rest = [ln for ln in lines if not (_words(ln)[:2] == ["egg-pass", k])]
        res.append({"tag": tag, "text": _join(_header(rest, source_id, tag))})
    return res


def shift(source_id, text, args):
    lines = _split(text)
    a = b = None
    for ln in lines:
        w = _words(ln)
        if len(w) == 3 and w[0] == "transmit" and re.fullmatch(r"\d+", w[2]):
            if w[1] == "mother":
                a = int(w[2])
            elif w[1] == "father":
                b = int(w[2])
    if a is None or b is None:
        return []
    res = []
    for tag, na, nb in ((".shift_mother", a + 1, b - 1), (".shift_father", a - 1, b + 1)):
        if na < 0 or nb < 0:
            continue
        out = []
        for ln in lines:
            w = _words(ln)
            if len(w) == 3 and w[0] == "transmit" and w[1] in SEXES:
                lead = ln[:len(ln) - len(ln.lstrip())]
                ln = lead + "transmit " + w[1] + " " + str(na if w[1] == "mother" else nb)
            out.append(ln)
        res.append({"tag": tag, "text": _join(_header(out, source_id, tag))})
    return res


BLIND = {"mirror_sex": mirror_sex, "drop": drop, "shift": shift}
DIRECTED = {}
OPERATORS = {**BLIND, **DIRECTED}
