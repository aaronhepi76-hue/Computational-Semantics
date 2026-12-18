"""Variation of accounts: the applier of a family of operators, the checks that operator outputs were filed blind,
the refusal of a directed operator, and, over plain tables, ties, neighbourhoods and resistance to accommodation.

Built from semantics/spec/06_constructor_bridge/09_m6_operators_specification.md (the M6 specification), sections
7.8, 8.3, 9 and 12. Case-free and language-free: an operator is a function the caller hands in; a statement is an
event of the record; states are strings the caller names. Nothing here imports fable_harness or fixture code.
"""
from __future__ import annotations

import ast
from typing import Any, Iterable

from fable_constructor.applier import apply_family  # noqa: F401  (the applier, kept apart: section 9.2, B2)
from fable_constructor.derive import acceptance
from fable_constructor.record import Record

# Kept for readers of M6's code; the rule is now the schema's (fable_constructor.schema: CELL_KINDS, VERDICT_KINDS).
CELL_KINDS = ("compile", "job_set", "check", "runner_cell")
NOT_BEFORE = ("check", "runner_cell", "replay", "vary", "search")

# ------------------------------------------------------------------------------------------------ the applier (7.8)



# ------------------------------------------------------------------------------------------------ blind (9.2)

ALLOWED_IMPORTS = ("__future__", "ast", "itertools", "re")
BANNED_NAMES = ("open", "eval", "exec", "compile", "__import__", "globals", "locals", "vars", "getattr", "setattr",
                "delattr", "input", "breakpoint", "importlib", "sys", "os", "builtins", "subprocess", "socket",
                "pathlib", "io", "modules", "inspect", "linecache", "traceback", "gc", "ctypes", "getmembers",
                "f_back", "f_locals", "f_globals", "f_builtins", "f_code", "tb_frame", "tb_next", "gi_frame",
                "cr_frame", "ag_frame")


def static_check(source: str, allowed_imports: Iterable[str] = ALLOWED_IMPORTS,
                 banned: Iterable[str] = BANNED_NAMES) -> list[str]:
    """B1: findings in an operators module's code. Empty when it imports only the allowed modules, names no banned
    name (as a name or an attribute) and reaches no attribute whose name begins with an underscore (one beginning
    with two is reported apart, as a dunder attribute)."""
    allowed, banned = set(allowed_imports), set(banned)
    out = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            out += [f"line {node.lineno}: import {a.name}" for a in node.names if a.name.split(".")[0] not in allowed]
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in allowed or node.level:
                out.append(f"line {node.lineno}: from {node.module} import")
        elif isinstance(node, ast.Name) and node.id in banned:
            out.append(f"line {node.lineno}: name {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in banned:
                out.append(f"line {node.lineno}: attribute {node.attr}")
            elif node.attr.startswith("__"):
                out.append(f"line {node.lineno}: dunder attribute {node.attr}")
            elif node.attr.startswith("_"):
                out.append(f"line {node.lineno}: private attribute {node.attr}")
    return out


def _closure(rec: Record, digests: Iterable[str]) -> set[str]:
    seen: set[str] = set()
    todo = list(digests)
    while todo:
        d = todo.pop()
        if d in seen:
            continue
        seen.add(d)
        todo += rec.get(d)["reads"]
    return seen


def operator_outputs(rec: Record) -> list[dict]:
    return [e for e in rec.events if e["kind"] in ("statement", "refusal") and e["writer"]["as"] == "operator"]


def record_check(rec: Record, family_digest: str) -> list[str]:
    """B4: every operator output is marked blind, reads only its sources and the family of operators, is filed
    before the first compile, job set, check and runner cell, and reads nothing derived from a cell. Since record
    schema 1 (the 15 specification, ruling A4 of its reading) this is a call into the schema's O1 to O3, with the
    schema's list of verdict-bearing events; the family read is also checked to be the one named here."""
    from fable_constructor import schema as S
    st = S.State()
    bad = []
    for e in rec.events:
        if S.blind_subject(e):      # the review's 1.8: a script's variant and account_block inputs too
            out: list[dict] = []
            S._operator(e, st, out.append)
            bad += [f"seq {e['seq']}: {b['property']}: {b['required']}" for b in out]
            if e["writer"]["as"] == "operator" and e["kind"] in ("statement", "refusal") \
                    and family_digest not in e["reads"]:
                bad.append(f"seq {e['seq']}: reads a family of operators other than {family_digest}")
        st.add(e)
    return bad


# ------------------------------------------------------------------------------------------------ directed (9.3)

STATED_READINGS = ("A", "B")


def readings_fixed(rec: Record, stated: Iterable[str] = STATED_READINGS) -> list[dict]:
    """The steering_reading inputs written or accepted by a person (decision 9) whose value names one of the stated
    readings; an input naming no stated reading fixes nothing."""
    stated = tuple(stated)
    out = []
    for e in rec.inputs("steering_reading"):
        value = e["payload"].get("value")
        if not isinstance(value, dict) or value.get("reading") not in stated:
            continue
        acc = acceptance(rec, e["digest"])
        by_person = [w for w in acc["by"] if isinstance(w, dict) and w.get("as") == "person"]
        if e["writer"]["as"] == "person" or by_person:
            out.append(e)
    return out


def refuse_directed(rec: Record, operator: str, directed: Iterable[str] | None = None) -> dict:
    """The answer to a request to apply a directed operator: always a refusal (M6 builds none). Named
    `not_a_directed_operator` when `directed` (the family's declared directed operators) is given and does not
    name it; else `no_reading_fixed` when no stated reading is fixed by an event and `directed_not_built` when one
    is."""
    fixed = readings_fixed(rec)
    found = []
    for e in rec.inputs("steering_reading"):
        acc = acceptance(rec, e["digest"])
        found.append({"seq": e["seq"], "writer": e["writer"], "acceptance": acc["by"],
                      "value": e["payload"].get("value"), "fixes": e in fixed})
    if directed is not None and operator not in set(directed):
        code = "not_a_directed_operator"
    else:
        code = "directed_not_built" if fixed else "no_reading_fixed"
    return {"operator": operator, "kind": "directed", "code": code,
            "looked_for": "an input of role steering_reading, naming reading " + " or ".join(STATED_READINGS)
                          + ", written or accepted by a person", "found": found}


def refuse_step(step: dict) -> dict:
    """The answer to a step whose kind is neither blind nor directed: refused by name, never skipped."""
    return {"operator": step.get("operator"), "step": step.get("step"), "kind": step.get("kind"),
            "code": "unknown_kind", "looked_for": "a step of kind blind or directed"}


def unapplied_steps(steps: list[dict]) -> list[dict]:
    """The steps apply_family does not apply, in order: each is answered by refuse_directed or refuse_step."""
    return [st for st in steps if st.get("kind") != "blind"]


# ------------------------------------------------------------------------------------------------ tables (12)

def tie_groups(states: dict[str, Any]) -> list[dict]:
    """12.1: members whose states are equal, in groups of two or more, in first-member order."""
    groups: dict[str, list[str]] = {}
    key_of = {m: repr(v) for m, v in states.items()}
    for m in states:
        groups.setdefault(key_of[m], []).append(m)
    return [{"state": states[ms[0]], "members": ms} for ms in groups.values() if len(ms) >= 2]


def neighbourhood(rec: Record, start: str, small_edits: Iterable[str]) -> list[str]:
    """8.3: the statements (by event digest) that a small-edit operator applied once to the statement `start`
    output, or whose content such an output duplicates (the first statement filed with that content), less start."""
    small = set(small_edits)
    first_of: dict[str, str] = {}
    for e in rec.of_kind("statement"):
        first_of.setdefault(e["payload"]["content_digest"], e["digest"])
    out: list[str] = []
    for e in rec.of_kind("statement"):
        op = e["payload"].get("operator")
        if not op or op.get("name") not in small or op.get("sources") != [start]:
            continue
        d = first_of[e["payload"].get("same_content_as") or e["payload"]["content_digest"]]
        if d != start and d not in out:
            out.append(d)
    return out


def _fits(states: dict, n: str, rest: list[str], hold: str, reading: str) -> bool:
    if reading == "i":
        return all(states[n][w] == hold for w in rest)
    comp = [w for w in rest if states[n][w] != "not comparable"]
    return all(states[n][w] == hold for w in comp)


def accommodation(states: dict[str, dict[str, str]], starts: list[str], contrary: list[str],
                  neighbours: dict[str, list[str]], domain: list[str], hold: str = "holds",
                  fail: str = "fails") -> list[dict]:
    """12.3: for each contrary world W and start A failing there, the neighbours holding at W and those that also
    fit the rest, under R1 (the worlds other than W where A holds) and R2 (every world other than W), each under
    reading (i) (a not-comparable world of the rest does not fit) and (ii) (it drops out)."""
    rows = []
    for W in contrary:
        for A in starts:
            s = states[A][W]
            if s != fail:
                rows.append({"world": W, "start": A, "state": s, "contrary": False})
                continue
            at = [n for n in neighbours[A] if states[n][W] == hold]
            r1 = [w for w in domain if w != W and states[A][w] == hold]
            r2 = [w for w in domain if w != W]
            row = {"world": W, "start": A, "state": s, "contrary": True, "hold_at_world": at, "rest_R1": r1,
                   "rest_R2": r2}
            for name, rest in (("R1", r1), ("R2", r2)):
                for rd in ("i", "ii"):
                    row[f"fits_{name}_{rd}"] = [n for n in at if _fits(states, n, rest, hold, rd)]
            row["accommodated"] = any(row[f"fits_{a}_{b}"] for a in ("R1", "R2") for b in ("i", "ii"))
            rows.append(row)
    return rows
