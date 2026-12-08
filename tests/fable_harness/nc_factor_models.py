"""Model families T, T-empty, C, G, B and O for the non-circularity factor rule NC-F (spec 03 section 4.3).

Family T is the tide-and-bell circular account (semantics/audit/05_repro/nc_shield3.py), family C its
variant with a source component (semantics/audit/05_repro/v7/nc_both2.py), and family G two genuine
factors (Case D of test_track1_m3_f2_nc_queries.py). Family B holds models whose candidate has
subnetwork_background or assembly_background components (background_cases(), and the random background
generator random_bg_case(seed)). Family O holds models with a port in no
component (orphan_port_cases()). Every port has sort IntRange[0, 1]; there is one boundary b0; D uses the component prefix j_ and E the prefix k_.
"""

from __future__ import annotations

import itertools
import random
from dataclasses import dataclass

from fable_harness.ir import (
    AnchorMapEntry,
    BoundaryMapEntry,
    CandidateAccountIR,
    CompDecl,
    EditCompDeleteTag,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditPortSetTag,
    EditRelationReplaceTag,
    ExprBuilder,
    ExprDAG,
    ExtRel,
    IntRangeSort,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    QProd,
    QuestionIR,
    RelationEntry,
    TransportIR,
    int_val,
)
from fable_harness.kernel import CompiledOrg, validate_static_and_algebra

Row = tuple[int, ...]
Rows = list[Row]

ALL_PAIRS: Rows = [(0, 0), (0, 1), (1, 0), (1, 1)]
EQ_ROWS: Rows = [(0, 0), (1, 1)]


@dataclass(frozen=True)
class NcCase:
    name: str
    d: OrganizationIR
    e: OrganizationIR
    question: QuestionIR
    cand: CandidateAccountIR
    expected: tuple[str, str | None]              # (status, failed_clause)
    expected_factor: tuple[list[str], list[str]]  # (factor_comps, clamping_comps); ([], []) when certified


@dataclass(frozen=True)
class _EditSpec:
    """One non-identity edit: its tag kind, the base component names it replaces, and their new rows."""

    edit_id: str
    kind: str                     # "port_set", "comp_delete" or "rel_replace"
    comps: tuple[str, ...]        # base component names (without prefix)
    rows: tuple[Rows, ...] = ()   # new rows per component (port_set and rel_replace)
    port: str = ""                # port_set only


@dataclass(frozen=True)
class _Family:
    ports: tuple[str, ...]
    comps: tuple[tuple[str, tuple[str, ...]], ...]  # (base name, footprint) in declaration order
    edits: tuple[_EditSpec, ...]


def _ext(rows: Rows) -> ExtRel:
    return ExtRel(kind="ext_rel", rows=[[int_val(v) for v in row] for row in rows])


def _var(port: str) -> ExprDAG:
    b = ExprBuilder()
    b.var(port)
    return b.build()


def _org(org_id: str, prefix: str, fam: _Family, base_rows: dict[str, Rows]) -> OrganizationIR:
    sort = IntRangeSort(kind="int_range", lo=0, hi=1)
    edits = [EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))]
    relations = [
        RelationEntry(comp_id=f"{prefix}{c}", edit_id="1", boundary_id="b0", spec=_ext(base_rows[c]))
        for c, _ in fam.comps
    ]
    for ed in fam.edits:
        repl = [f"{prefix}{c}" for c in ed.comps]
        tag: EditPortSetTag | EditCompDeleteTag | EditRelationReplaceTag
        if ed.kind == "port_set":
            tag = EditPortSetTag(
                kind="port_set",
                port_id=ed.port,
                assigned_comp_id=repl[0],
                target_values=[int_val(ed.rows[0][0][0])],
            )
        elif ed.kind == "comp_delete":
            tag = EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=repl)
        else:
            tag = EditRelationReplaceTag(kind="rel_replace")
        edits.append(EditDecl(edit_id=ed.edit_id, repl=repl, edit_tag=tag))
        for comp, rows in zip(repl, ed.rows):
            relations.append(
                RelationEntry(comp_id=comp, edit_id=ed.edit_id, boundary_id="b0", spec=_ext(rows))
            )
    return OrganizationIR(
        org_id=org_id,
        ports=[PortDecl(port_id=p, sort=sort) for p in fam.ports],
        components=[CompDecl(comp_id=f"{prefix}{c}", footprint=list(fp)) for c, fp in fam.comps],
        boundaries=["b0"],
        identity_edit="1",
        edits=edits,
        compose_table=[],
        relations=relations,
    )


def _query(query: str, answer_ports: tuple[str, str]) -> QProd:
    if query == "single":
        return QProd(kind="production", target_ports=["q"], partition_map=None)
    if query == "plain":
        return QProd(kind="production", target_ports=list(answer_ports), partition_map=None)
    if query == "label":
        return QProd(
            kind="production",
            target_ports=list(answer_ports),
            partition_map=[([int_val(a), int_val(b)], f"{a}{b}") for a in (0, 1) for b in (0, 1)],
        )
    raise ValueError(f"unknown query {query!r}")


def _port_map(port: str, as_table: bool) -> PortMapEntry:
    if as_table:
        return PortMapEntry(
            target_port=port,
            source_ports=[port],
            value_map=[([int_val(0)], int_val(0)), ([int_val(1)], int_val(1))],
            expr_map=None,
        )
    return PortMapEntry(target_port=port, source_ports=[port], value_map=None, expr_map=_var(port))


def _assemble(
    name: str,
    fam: _Family,
    rows_d: dict[str, Rows],
    rows_e: dict[str, Rows],
    query: QProd,
    table_ports: set[str],
    expected: tuple[str, str | None],
    expected_factor: tuple[list[str], list[str]],
    *,
    sub_bg: tuple[str, ...] = (),
    asm_bg: tuple[str, ...] = (),
) -> NcCase:
    d = _org(f"D_{name}", "j_", fam, rows_d)
    e = _org(f"E_{name}", "k_", fam, rows_e)
    edit_ids = ["1", *(ed.edit_id for ed in fam.edits)]
    question = QuestionIR(
        question_id=f"q_{name}",
        org_handle=d.org_id,
        baseline_boundary="b0",
        contract_pairs=[(a, "b0") for a in edit_ids],
        scope_exclusions=[],
        query=query,
        obligations_O=["explain_answer"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    transport = TransportIR(
        transport_id=f"t_{name}",
        src_org_id=d.org_id,
        dst_org_id=e.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in edit_ids],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=f"k_{c}", target_comps=[f"j_{c}"]) for c, _ in fam.comps],
        pi=[_port_map(p, p in table_ports) for p in fam.ports],
    )
    cand = CandidateAccountIR(
        candidate_id=f"cand_{name}",
        question_handle=question.question_id,
        model_org=e,
        transport=transport,
        active_gamma=[f"k_{c}" for c, _ in fam.comps if c not in sub_bg and c not in asm_bg],
        subnetwork_background=[f"k_{c}" for c, _ in fam.comps if c in sub_bg],
        assembly_background=[f"k_{c}" for c, _ in fam.comps if c in asm_bg],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return NcCase(name, d, e, question, cand, expected, expected_factor)


# ---------------------------------------------------------------- family T and T-empty


def _tide_bell_family(kill: bool) -> _Family:
    edits = [
        _EditSpec("pull_0", "port_set", ("rope",), ([(0,)],), port="rope"),
        _EditSpec("del_tide", "comp_delete", ("tide",)),
    ]
    if kill:
        edits.append(_EditSpec("kill", "rel_replace", ("bell",), ([],)))
    return _Family(
        ports=("q", "d", "rope", "bell"),
        comps=(("tide", ("q", "d")), ("rope", ("rope",)), ("bell", ("rope", "bell"))),
        edits=tuple(edits),
    )


def _tide_bell_rows() -> dict[str, Rows]:
    return {"tide": [(1, 0), (1, 1)], "rope": [(1,)], "bell": list(EQ_ROWS)}


def _table_ports(pi_form: str, aux_port: str, queried_port: str) -> set[str]:
    if pi_form == "expr":
        return set()
    if pi_form == "vmap_aux":
        return {aux_port}
    if pi_form == "vmap_queried":
        return {queried_port}
    raise ValueError(f"unknown pi_form {pi_form!r}")


def _tide_bell(
    query: str, pi_form: str, kill: bool, rows_d: dict[str, Rows], rows_e: dict[str, Rows], name: str
) -> NcCase:
    return _assemble(
        name,
        _tide_bell_family(kill),
        rows_d,
        rows_e,
        _query(query, ("q", "bell")),
        _table_ports(pi_form, "rope", "bell"),
        ("refuted", "NC-2b"),
        (["k_tide"], ["k_tide"]),
    )


def tide_bell_case(*, query: str, pi_form: str, kill: bool) -> NcCase:
    name = f"T-{query}-{pi_form}-{'kill' if kill else 'nokill'}"
    return _tide_bell(query, pi_form, kill, _tide_bell_rows(), _tide_bell_rows(), name)


def empty_baseline_case() -> NcCase:
    rows_e = _tide_bell_rows()
    rows_e["bell"] = [(0, 0)]  # contradicts rope = 1: E's own baseline solution set is empty
    return _assemble(
        "T-empty",
        _tide_bell_family(False),
        _tide_bell_rows(),
        rows_e,
        _query("plain", ("q", "bell")),
        set(),
        ("refuted", "NC-2b"),
        (["k_tide"], []),
    )


# ---------------------------------------------------------------- family C


def _source_family() -> _Family:
    return _Family(
        ports=("q", "d", "rope", "bell"),
        comps=(("d", ("d",)), ("tide", ("q", "d")), ("rope", ("rope",)), ("bell", ("rope", "bell"))),
        edits=(
            _EditSpec("combo", "rel_replace", ("d", "rope"), ([(0,)], [(0,)])),
            _EditSpec("del_tide", "comp_delete", ("tide",)),
        ),
    )


def _source_rows() -> dict[str, Rows]:
    return {"d": [(1,)], "tide": [(1, 0), (1, 1)], "rope": [(1,)], "bell": list(EQ_ROWS)}


def _source_tide_bell(
    query: str, pi_form: str, rows_d: dict[str, Rows], rows_e: dict[str, Rows], name: str
) -> NcCase:
    return _assemble(
        name,
        _source_family(),
        rows_d,
        rows_e,
        _query(query, ("q", "bell")),
        _table_ports(pi_form, "rope", "bell"),
        ("refuted", "NC-2b"),
        (["k_d", "k_tide"], ["k_tide"]),
    )


def source_tide_bell_case(*, query: str, pi_form: str) -> NcCase:
    name = f"C-{query}-{pi_form}"
    return _source_tide_bell(query, pi_form, _source_rows(), _source_rows(), name)


# ---------------------------------------------------------------- family G


def _genuine_family(edits: str) -> _Family:
    if edits == "sep":
        specs: tuple[_EditSpec, ...] = (
            _EditSpec("set_u1", "port_set", ("1u",), ([(1,)],), port="u1"),
            _EditSpec("set_u2", "port_set", ("2u",), ([(1,)],), port="u2"),
        )
    elif edits == "joint":
        specs = (_EditSpec("set_both", "rel_replace", ("1u", "2u"), ([(1,)], [(1,)])),)
    else:
        raise ValueError(f"unknown edits {edits!r}")
    return _Family(
        ports=("u1", "y1", "u2", "y2"),
        comps=(("1u", ("u1",)), ("1y", ("u1", "y1")), ("2u", ("u2",)), ("2y", ("u2", "y2"))),
        edits=specs,
    )


def _genuine_rows() -> dict[str, Rows]:
    return {"1u": [(0,)], "1y": list(EQ_ROWS), "2u": [(0,)], "2y": list(EQ_ROWS)}


def _two_genuine(
    edits: str, query: str, pi_form: str, rows_d: dict[str, Rows], rows_e: dict[str, Rows], name: str
) -> NcCase:
    if query not in ("plain", "label"):
        raise ValueError(f"family G takes query 'plain' or 'label', not {query!r}")
    return _assemble(
        name,
        _genuine_family(edits),
        rows_d,
        rows_e,
        _query(query, ("y1", "y2")),
        _table_ports(pi_form, "u1", "y2"),
        ("certified", None),
        ([], []),
    )


def two_genuine_case(*, edits: str, query: str, pi_form: str) -> NcCase:
    name = f"G-{edits}-{query}-{pi_form}"
    return _two_genuine(edits, query, pi_form, _genuine_rows(), _genuine_rows(), name)


# ---------------------------------------------------------------- family B (background components)


def _chain_family() -> _Family:
    return _Family(
        ports=("q", "d", "e", "f"),
        comps=(("tide", ("q", "d")), ("b1", ("d", "e")), ("b2", ("e",)), ("b3", ("e", "f"))),
        edits=(_EditSpec("del_tide", "comp_delete", ("tide",)),),
    )


def _chain_rows() -> dict[str, Rows]:
    return {"tide": list(EQ_ROWS), "b1": list(EQ_ROWS), "b2": [(1,)], "b3": [(1, 0), (1, 1)]}


def background_cases() -> list[NcCase]:
    """Four hand-derived models with background components (see the hand-derivations in the task hand-off)."""
    chain = _chain_family()
    q = _query("single", ("q", "q"))
    frees = _chain_rows()
    frees["b2"] = [(0,), (1,)]
    frees["b3"] = list(ALL_PAIRS)
    direct = _Family(
        ports=("q", "d"),
        comps=(("tide", ("q", "d")), ("b1", ("d",))),
        edits=(_EditSpec("del_tide", "comp_delete", ("tide",)),),
    )
    direct_rows = {"tide": list(EQ_ROWS), "b1": [(1,)]}
    clamp = (["k_tide"], ["k_tide"])
    return [
        _assemble("B-chain-clamp", chain, _chain_rows(), _chain_rows(), q, set(),
                  ("refuted", "NC-2b"), clamp, sub_bg=("b1", "b2", "b3")),
        _assemble("B-direct-clamp", direct, direct_rows, direct_rows, q, set(),
                  ("refuted", "NC-2b"), clamp, sub_bg=("b1",)),
        _assemble("B-chain-frees", chain, frees, _chain_rows(), q, set(),
                  ("certified", None), ([], []), sub_bg=("b1", "b2", "b3")),
        _assemble("B-asm-only", chain, _chain_rows(), _chain_rows(), q, set(),
                  ("certified", None), ([], []), asm_bg=("b1", "b2", "b3")),
    ]


# ---------------------------------------------------------------- family O (a port in no component)


def _orphan_family(orphan: str) -> _Family:
    return _Family(
        ports=("a", "y", orphan),
        comps=(("a", ("a",)), ("y", ("a", "y"))),
        edits=(_EditSpec("set_a", "port_set", ("a",), ([(1,)],), port="a"),),
    )


def orphan_port_cases() -> list[NcCase]:
    """Three hand-derived models with a port that belongs to no component (spec 03 section 4.3, NC-1)."""
    rows = {"a": [(0,)], "y": list(EQ_ROWS)}
    fam = _orphan_family("q")
    fam_o = _orphan_family("o")
    return [
        _assemble("O-orphan-with-genuine", fam, rows, rows, _query("plain", ("q", "y")), set(),
                  ("refuted", "NC-1"), ([], [])),
        _assemble("O-orphan-only", fam, rows, rows, _query("single", ("q", "q")), set(),
                  ("refuted", "NC-1"), ([], [])),
        _assemble("O-unqueried-orphan", fam_o, rows, rows,
                  QProd(kind="production", target_ports=["y"], partition_map=None), set(),
                  ("certified", None), ([], [])),
    ]


# ---------------------------------------------------------------- collections


def all_fixed_cases() -> list[NcCase]:
    cases: list[NcCase] = []
    for query in ("single", "plain", "label"):
        for pi_form in ("expr", "vmap_aux"):
            for kill in (False, True):
                cases.append(tide_bell_case(query=query, pi_form=pi_form, kill=kill))
    for query in ("plain", "label"):
        cases.append(tide_bell_case(query=query, pi_form="vmap_queried", kill=False))
    cases.append(empty_baseline_case())
    for query in ("plain", "label"):
        for pi_form in ("expr", "vmap_aux"):
            cases.append(source_tide_bell_case(query=query, pi_form=pi_form))
    for edits in ("sep", "joint"):
        for query in ("plain", "label"):
            for pi_form in ("expr", "vmap_aux"):
                cases.append(two_genuine_case(edits=edits, query=query, pi_form=pi_form))
    return cases


def _random_rows(rng: random.Random) -> Rows:
    """A random non-empty subset of the four rows over two IntRange[0, 1] ports."""
    k = rng.randint(1, 4)
    return sorted(rng.sample(ALL_PAIRS, k))


def random_case(seed: int) -> NcCase:
    """Random variant of T, C or G; its expected fields are placeholders and are not used."""
    rng = random.Random(seed)
    family = rng.choice(["T", "C", "G"])
    if family == "T":
        query = rng.choice(["single", "plain", "label"])
        forms = ["expr", "vmap_aux"] if query == "single" else ["expr", "vmap_aux", "vmap_queried"]
        pi_form = rng.choice(forms)
        kill = rng.choice([False, True])
        rows_d, rows_e = _tide_bell_rows(), _tide_bell_rows()
        two_port = ("tide", "bell")
    elif family == "C":
        query = rng.choice(["plain", "label"])
        pi_form = rng.choice(["expr", "vmap_aux"])
        rows_d, rows_e = _source_rows(), _source_rows()
        two_port = ("tide", "bell")
    else:
        edits = rng.choice(["sep", "joint"])
        query = rng.choice(["plain", "label"])
        pi_form = rng.choice(["expr", "vmap_aux"])
        rows_d, rows_e = _genuine_rows(), _genuine_rows()
        two_port = ("1y", "2y")
    for comp in two_port:
        rows_d[comp] = _random_rows(rng)
        rows_e[comp] = list(rows_d[comp]) if seed % 2 == 0 else _random_rows(rng)
    name = f"random-{seed}-{family}"
    if family == "T":
        case = _tide_bell(query, pi_form, kill, rows_d, rows_e, name)
    elif family == "C":
        case = _source_tide_bell(query, pi_form, rows_d, rows_e, name)
    else:
        case = _two_genuine(edits, query, pi_form, rows_d, rows_e, name)
    return NcCase(case.name, case.d, case.e, case.question, case.cand, ("unset", None), ([], []))


def _bg_rows(rng: random.Random, arity: int) -> Rows:
    all_rows = list(itertools.product((0, 1), repeat=arity))
    k = rng.randint(1, len(all_rows))
    return sorted(rng.sample(all_rows, k))


def random_bg_case(seed: int) -> NcCase:
    """Random model with subnetwork_background components; its expected fields are placeholders."""
    rng = random.Random(seed)
    ports = [f"p{i}" for i in range(rng.randint(3, 5))]
    n_comps = rng.randint(2, 4)
    names = [f"c{i}" for i in range(n_comps)]
    fps: dict[str, list[str]] = {}
    for c in names:
        fps[c] = sorted(rng.sample(ports, rng.choice([1, 2, 2])), key=ports.index)
    for p in ports:
        if not any(p in fps[c] for c in names):
            c = names[rng.randrange(n_comps)]
            fps[c] = sorted([*fps[c], p], key=ports.index)
    roles = ["gamma", *(rng.choice(["gamma", "sub", "sub", "asm"]) for _ in names[1:])]
    if "sub" not in roles:
        roles[rng.randrange(1, n_comps)] = "sub"
    rows_e = {c: _bg_rows(rng, len(fps[c])) for c in names}
    if seed % 2 == 0:
        rows_d = {c: list(r) for c, r in rows_e.items()}
    else:
        rows_d = {c: _bg_rows(rng, len(fps[c])) for c in names}
    edits: list[_EditSpec] = []
    for j in range(rng.randint(1, 2)):
        comp = rng.choice(names)
        kind = rng.choice(["comp_delete", "rel_replace", "port_set"])
        if kind == "port_set" and len(fps[comp]) > 1:
            kind = "rel_replace"
        if kind == "port_set":
            edits.append(_EditSpec(f"x{j}", "port_set", (comp,), ([(rng.randint(0, 1),)],), port=fps[comp][0]))
        elif kind == "rel_replace":
            edits.append(_EditSpec(f"x{j}", "rel_replace", (comp,), (_bg_rows(rng, len(fps[comp])),)))
        else:
            edits.append(_EditSpec(f"x{j}", "comp_delete", (comp,)))
    family = _Family(tuple(ports), tuple((c, tuple(fps[c])) for c in names), tuple(edits))
    query = QProd(kind="production", target_ports=rng.sample(ports, rng.randint(1, 2)), partition_map=None)
    return _assemble(
        f"random-bg-{seed}", family, rows_d, rows_e, query, set(), ("unset", None), ([], []),
        sub_bg=tuple(c for c, r in zip(names, roles) if r == "sub"),
        asm_bg=tuple(c for c, r in zip(names, roles) if r == "asm"),
    )


def compiled(case: NcCase) -> tuple[CompiledOrg, CompiledOrg]:
    """validate_static_and_algebra on case.d and case.e."""
    return validate_static_and_algebra(case.d), validate_static_and_algebra(case.e)
