"""M2: the compile of `update:` and `transport:` lines to the checker's compact format, for two-allele one-locus
copying worlds that are parameter edits of one target (05_m2_language_and_record_specification.md, sections 2.5
and 2.6). Fixture code for a test. It writes the target and each candidate as M1 (b) does (decisions 4 to 7 of
04_m1_fixture_specification.md), from the parsed lines, and calls no checker.
"""
from __future__ import annotations

import ast
from fractions import Fraction

PARAMS = ["p0", "sAA", "sAa", "saa", "t"]          # the port order of section 2.5
COMP = {"p0": "Init", "sAA": "KsAA", "sAa": "KsAa", "saa": "Ksaa", "t": "Kt"}
PORT_SORT = "nonneg_real"                            # lower bounds from sorts (M1, decision 4)


class CompileRefusal(Exception):
    def __init__(self, code: str, reason: str):
        super().__init__(f"{code}: {reason}")
        self.code, self.reason = code, reason


# ------------------------------------------------------------------------------------------- the worlds

def check_world(w: dict) -> None:
    if w.get("heredity") != "copying" or len(w.get("alleles", [])) != 2:
        raise CompileRefusal("not_one_target", "the compile takes two-allele one-locus copying worlds only")


def gamete_share(w: dict, g: str, a: str) -> Fraction:
    if a not in g:
        return Fraction(0)
    if g[0] == g[1]:
        return Fraction(1)
    if g in w["pass"]:
        pa, sh = w["pass"][g]
        return sh if pa == a else 1 - sh
    return Fraction(1, 2)                            # L1's runner: a heterozygote with no pass line passes half


def start_share(w: dict) -> Fraction:
    A1, A2 = w["alleles"]
    if A1 in w["start"]:
        return w["start"][A1]
    return 1 - w["start"][A2]


def state(w: dict) -> dict[str, str]:
    """A world's values of the five parameters, by the naming rule of section 2.5."""
    check_world(w)
    A1 = w["alleles"][0]
    gAA, gAa, gaa = w["genotypes"]
    return {"p0": str(start_share(w)), "sAA": str(w["survive"][gAA]), "sAa": str(w["survive"][gAa]),
            "saa": str(w["survive"][gaa]), "t": str(gamete_share(w, gAa, A1))}


def same_locus(base: dict, worlds: dict[str, dict]) -> None:
    for wid, w in worlds.items():
        check_world(w)
        if w["alleles"] != base["alleles"]:
            raise CompileRefusal("not_one_target", f"world {wid} has other alleles than the base")


# --------------------------------------------------------------------------------------- the update line

def _has_call(node: ast.AST) -> bool:
    return any(isinstance(n, ast.Call) for n in ast.walk(node))


def _fold(node: ast.AST) -> Fraction:
    """An integer subexpression, evaluated exactly; a division by zero is a compile refusal."""
    if isinstance(node, ast.Constant):
        return Fraction(node.value)
    if isinstance(node, ast.UnaryOp):
        return -_fold(node.operand)
    a, b = _fold(node.left), _fold(node.right)
    if isinstance(node.op, ast.Div):
        if b == 0:
            raise CompileRefusal("division_by_zero", f"`{ast.unparse(node)}` divides by zero")
        return a / b
    return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b}[type(node.op)]


def _factors(node: ast.AST, power: int = 1) -> list[tuple[ast.AST, int]]:
    if not _has_call(node):
        v = _fold(node)
        if power < 0 and v == 0:
            raise CompileRefusal("division_by_zero", f"`{ast.unparse(node)}` is a divisor equal to zero")
        return [(ast.Constant(value=v), power)]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
        return _factors(node.left, power) + _factors(node.right, power)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        if _has_call(node.right):                    # the compile divides by integer subexpressions only, at any depth
            raise CompileRefusal("update_not_compiled",
                                 f"`{ast.unparse(node.right)}` divides; the compile divides by integers only")
        return _factors(node.left, power) + _factors(node.right, -power)
    return [(node, power)]


def _term(body: ast.AST, g: str, genotypes: list[str], alleles: list[str], x, read: set) -> str | None:
    """One genotype's term of a sum: freq(g) written as M1 writes it, then each parameter read, then the constant
    factor if it is not 1; None if the constant factor is 0."""
    A1 = alleles[0]
    i = genotypes.index(g)
    P = x("p0")
    freq_text = [f"{P}*{P}", f"2*{P}*(1-{P})", f"(1-{P})*(1-{P})"][i]
    gname = ["AA", "Aa", "aa"][i]
    head, syms, coef = None, [], Fraction(1)
    for f, pw in _factors(body):
        if isinstance(f, ast.Constant):
            coef *= Fraction(f.value) ** pw
            continue
        if not (isinstance(f, ast.Call) and isinstance(f.func, ast.Name)):
            raise CompileRefusal("update_not_compiled", "inside sum(...) the compile takes a product of primitives and integers")
        name = f.func.id
        if pw != 1:
            raise CompileRefusal("update_not_compiled", f"`{name}` divides; the compile divides by integers only")
        if name == "freq":
            if head is not None:
                raise CompileRefusal("update_not_compiled", "freq(g) appears twice in one product")
            head = freq_text
        elif name == "survive":
            syms.append(x("s" + gname))
            read.add("s" + gname)
        elif name == "share":
            if g[0] == g[1]:
                coef *= Fraction(1) if g[0] == A1 else Fraction(0)
            else:
                syms.append(x("t"))
                read.add("t")
        elif name == "count":
            coef *= g.count(A1)
        elif name == "p":
            syms.append(P)
        else:
            raise CompileRefusal("update_not_compiled", f"`{name}` inside sum(...)")
    if head is None:
        raise CompileRefusal("update_not_compiled", "each product inside sum(...) reads freq(g) once")
    if coef == 0:
        return None
    parts = [head] + syms + ([] if coef == 1 else [f"({coef})"])
    return "*".join(parts)


def expand_update(update: str, w: dict, x) -> tuple[str, str, list[str]]:
    """`next(R) = sum(N) / sum(D)` at R the locus's first allele: the numerator's and the denominator's text and the
    parameters read, in the port order."""
    tree = ast.parse(update, mode="eval").body
    if not (isinstance(tree, ast.BinOp) and isinstance(tree.op, ast.Div)
            and all(isinstance(s, ast.Call) and getattr(s.func, "id", None) == "sum" for s in (tree.left, tree.right))):
        raise CompileRefusal("update_not_compiled", "the compile takes an update of the form sum(...) / sum(...)")
    out, read = [], {"p0"}
    for s in (tree.left, tree.right):
        terms = [_term(s.args[0], g, w["genotypes"], w["alleles"], x, read) for g in w["genotypes"]]
        out.append(" + ".join(t for t in terms if t is not None))
    return out[0], out[1], [k for k in PARAMS if k in read]


def update_relation(update: str, w: dict, x, bound: str, pins: dict | None = None) -> tuple[str, list[str]]:
    """The relation of section 2.5: p1 times the denominator equals the numerator, then the upper bounds on p0
    and each parameter read, then, under `pos`, the positivity of the denominator."""
    num, den, reads = expand_update(update, w, x)
    mean = f"({den})"
    rel = f"{x('p1')} * {mean} == {num}"
    rel = f"({rel}) and " + " and ".join(f"{x(k)} <= 1" for k in reads)
    if bound == "pos":
        rel += f" and {mean} > 0"
    elif bound != "nopos":
        raise CompileRefusal("bound_setting", f"bound setting {bound!r} is not stated")
    if pins:
        rel += "".join(f" and {x(k)} == {pins[k]}" for k in reads)
    return rel, reads


# -------------------------------------------------------------------------------------------- organizations

def organization(update: str, prefix: str, base_world: dict, base: dict, worlds: dict[str, dict], bound: str,
                 assigned: bool, pins: dict | None = None) -> tuple[dict, dict, list[str]]:
    """The organization of a target (prefix '') or a candidate (its prefix), as M1 (b)'s compile_b.Build.org.
    With `pins` (a world's state) and no worlds it is the rebased at-state form of section 2.9."""
    x = lambda n: prefix + n  # noqa: E731
    rel, reads = update_relation(update, base_world, x, bound, pins)
    comp = {k: COMP[k] for k in PARAMS if k in reads}
    ports = {x(k): PORT_SORT for k in reads + ["p1"]}
    rels = {prefix + "Gen": rel}
    for k, c in comp.items():
        rels[prefix + c] = f"{x(k)} == {base[k]}"
    edits: list = ["id"]
    for wid, vals in worlds.items():
        changed = [k for k in comp if vals[k] != base[k]]
        if changed:
            edits.append({"edit_id": x("e" + wid), "kind": "rel_replace", "repl": [prefix + comp[k] for k in changed]})
            for k in changed:
                rels[f"{prefix}{comp[k]}@{x('e' + wid)}"] = f"{x(k)} == {vals[k]}"
        else:
            edits.append({"edit_id": x("e" + wid), "kind": "no_op"})
    comps = {prefix + c: [x(k)] for k, c in comp.items()}
    comps[prefix + "Gen"] = [x(k) for k in reads[:1] + ["p1"] + reads[1:]]
    org = {"org_id": "ORG_" + (prefix or "T"), "identity_edit": "id", "ports": ports, "components": comps,
           "edits": edits, "relations": rels}
    if assigned:
        org["assigns"] = {x("p1"): prefix + "Gen", **{x(k): prefix + c for k, c in comp.items()}}
    return org, comp, reads


# ------------------------------------------------------------------------------------------ the transport

def target_component(term: str, alleles: list[str], target_comp: dict) -> str:
    """A world-parameter term of a transport line, as the target's component that holds it (section 2.6)."""
    A1, A2 = alleles
    letter = {A1: "A", A2: "a"}
    if term == "update":
        return "Gen"
    kind, arg = term[:-1].split("(", 1)
    args = [a.strip() for a in arg.split(",")]
    if kind == "start" and args == [A1]:
        k = "p0"
    elif kind == "survive" and len(args[0]) == 2 and set(args[0]) <= set(alleles):
        k = "s" + "".join(sorted((letter[c] for c in args[0]), key="Aa".index))
    elif (kind == "pass" and len(args) == 2 and args[1] == A1 and len(args[0]) == 2
          and set(args[0]) == set(alleles)):
        k = "t"
    else:
        raise CompileRefusal("anchor_not_in_target", f"`{term}` is not a parameter this target holds")
    if k not in target_comp:
        raise CompileRefusal("anchor_not_in_target", f"`{term}` is not a parameter this target holds")
    return target_comp[k]


def transport(tr: dict, prefix: str, comp: dict, reads: list[str], worlds: dict, alleles: list[str],
              target_comp: dict) -> dict:
    keys = reads + ["p1"]
    edit_map = {"id": "id", **{"e" + w: prefix + "e" + w for w in worlds}}
    if tr["kind"] == "glossary":
        return {"glossary": {"port_glossary": {n: prefix + n for n in keys},
                             "comp_glossary": {c: prefix + c for c in list(comp.values()) + ["Gen"]},
                             "edit_glossary": edit_map}}
    lam: dict[str, list[str]] = {}
    for e in tr["entries"]:
        src = target_component(e["from"], alleles, target_comp)
        if src != "Gen" and src not in comp.values():
            raise CompileRefusal("anchor_not_in_account", f"`{e['from']}` is not a component of this account")
        lam[prefix + src] = [target_component(t, alleles, target_comp) for t in e["to"]]
    if tr["parameters_same"]:
        for c in comp.values():
            lam.setdefault(prefix + c, [c])
    missing = [prefix + c for c in list(comp.values()) + ["Gen"] if prefix + c not in lam]
    if missing:
        raise CompileRefusal("anchors_incomplete", f"no anchors are stated for {missing}")
    return {"transport_id": "tr_" + prefix.rstrip("_"), "tau": edit_map,
            "lam": lam, "pi": {prefix + k: k for k in keys}}


def candidate(account_id: str, account: dict, prefix: str, mode: str, assigned: bool, judgment: dict | None,
              boundary_tag: str, base_world: dict, base: dict, worlds: dict[str, dict], bound: str,
              target_comp: dict, pins: dict | None = None) -> dict:
    """The candidate of section 2.6. `boundary_tag` is stated by the compile's caller, never defaulted."""
    if account.get("update") is None or account.get("transport") is None:
        raise CompileRefusal("no_route", f"account {account_id} has no update and transport lines")
    if boundary_tag not in ("inside_beta", "outside_beta"):
        raise CompileRefusal("boundary_tag", "the compile states the boundary tag: inside_beta or outside_beta")
    mo, comp, reads = organization(account["update"], prefix, base_world, base, worlds, bound, assigned, pins)
    cand = {"candidate_id": "cand_" + account_id, "cfs_semantics_mode": mode, "model_org": mo,
            "transport": transport(account["transport"], prefix, comp, reads, worlds, base_world["alleles"],
                                   target_comp),
            "active_gamma": [prefix + c for c in comp.values()] + [prefix + "Gen"],
            "author_boundary_tag": boundary_tag}
    if assigned:
        cand["restatement_judgment"] = [{"judgment": judgment["judgment"], "stated_by": judgment["stated_by"],
                                         "statement": judgment["statement"], "restating_components": []}]
    return cand


# ------------------------------------------------------------------------------------------- the question

QUERY = {"kind": "production", "target_ports": ["p1"]}   # an input (role `query`): the next share is asked about


def question(job: str | None, worlds: dict, mode: str, excl: dict | None, provenance: str = "declared") -> dict:
    """Section 2.9. A job of the one target: `q_<world>`, contract {id, e<world>}, every other world's edit excluded
    with the stated reason kind and a rationale from the stated template. `job` None: the at-state form, contract
    {id}, no exclusions."""
    if job is None:
        return {"question_id": "q_at_state", "cfs_semantics_mode": mode, "query": QUERY,
                "contract_pairs": ["id"], "contract_provenance": provenance}
    if job not in worlds:
        raise CompileRefusal("not_one_target", f"job {job} is not a world of the target")
    return {"question_id": "q_" + job, "cfs_semantics_mode": mode, "query": QUERY,
            "contract_pairs": ["id", "e" + job], "contract_provenance": provenance,
            "scope_exclusions": [{"edit_id": "e" + w, "reason_kind": excl["reason_kind"],
                                  "rationale": excl["rationale_template"].format(edit="e" + w, world=w, job=job)}
                                 for w in worlds if w != job]}


def compile_spec(target_update: str, account_id: str, account: dict, prefix: str, mode: str, assigned: bool,
                 judgment: dict | None, boundary_tag: str, base_world: dict, base: dict, worlds: dict[str, dict],
                 bound: str, job: str | None, excl: dict | None) -> dict:
    """The whole spec passed to the loader for one cell. `job` None: the at-state form at `base` (worlds empty,
    every parameter pinned at base)."""
    pins = base if job is None else None
    ws = {} if job is None else worlds
    target, target_comp, _ = organization(target_update, "", base_world, base, ws, bound, assigned, pins)
    cand = candidate(account_id, account, prefix, mode, assigned, judgment, boundary_tag, base_world, base, ws, bound,
                     target_comp, pins)
    return {"target_org": target, "question": question(job, worlds, mode, excl), "candidate": cand}


# ------------------------------------------------------------------------------- what the loader fills (S7)

def _has(d: dict, path: str) -> bool:
    cur: object = d
    for k in path.split("."):
        if not isinstance(cur, dict) or k not in cur:
            return False
        cur = cur[k]
    return True


def loader_record(spec: dict) -> dict:
    """Load the spec as the checker's caller would, and write down everything the loader built: the loaded objects
    (canonical JSON) and, by path, every value the loader filled that the spec did not state. The compile is the
    writer of both (S7). Calls no checker."""
    from fable_harness.ir import load_compact_spec
    b = load_compact_spec(spec)
    cand = b.candidate.model_dump(mode="json")
    loaded = {"target_org": b.target_org.model_dump(mode="json"), "question": b.question.model_dump(mode="json"),
              "candidate": cand, "indices": b.indices.model_dump(mode="json")}
    c, q, t = spec["candidate"], spec["question"], spec["candidate"]["transport"]
    glossary = "glossary" in t
    filled: dict[str, object] = {}

    def fill(path: str, stated: bool, value: object) -> None:
        if not stated:
            filled[path] = value

    for side, org, dumped in (("target_org", spec["target_org"], loaded["target_org"]),
                              ("model_org", c["model_org"], cand["model_org"])):
        fill(f"{side}.boundaries", "boundaries" in org, dumped["boundaries"])
        fill(f"{side}.compose_table", "compose_table" in org, dumped["compose_table"])
    for k in ("org_handle", "baseline_boundary", "obligations_O", "inferred_respect", "contract_provenance",
              "cfs_semantics_mode"):
        fill(f"question.{k}", k in q, loaded["question"][k])
    fill("question.contract_pairs.boundary", all(not isinstance(x, str) for x in q.get("contract_pairs", [])),
         loaded["question"]["contract_pairs"])
    for k in ("question_handle", "subnetwork_background", "assembly_background", "boundary_ans_ports_e",
              "author_boundary_tag", "restatement_judgment", "candidate_id", "cfs_semantics_mode"):
        fill(f"candidate.{k}", k in c, cand[k])
    fill("transport.sigma", "sigma" in t, cand["transport"]["sigma"])
    fill("transport.transport_id", "transport_id" in t, cand["transport"]["transport_id"])
    if glossary:
        fill("transport.direction", "direction" in t, "obf_to_canon")
    fill("indices", "indices" in spec, loaded["indices"])
    return {"loaded": loaded, "loader_filled": filled}
