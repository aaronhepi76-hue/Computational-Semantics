"""Regression and verification suite for the four CFS-IR / kernel structural changes."""

from __future__ import annotations

import json
import time

from pydantic import ValidationError
import pytest

from fable_harness.ir import (
    AnchorMapEntry,
    BoolSort,
    BoundaryMapEntry,
    CFSIRError,
    CandidateAccountIR,
    CompDecl,
    CompactVerificationSpec,
    DeclaredIndices,
    DefineOrganizationInput,
    EditCompDeleteTag,
    EditCompositeTag,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditNoOpTag,
    EditPortSetTag,
    EditRelationReplaceTag,
    EnumSort,
    ExposureDefect,
    ExprBuilder,
    ExprDAG,
    ExprUnOp,
    ExprVar,
    ExtRel,
    F1Counterexample,
    F2TauCounterexample,
    FiniteSetSort,
    FragmentViolationError,
    FullRel,
    GroundBitSet,
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundReal,
    GroundTuple,
    IntRangeSort,
    NonCircularityDefect,
    NonVacuityDefect,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    PortSetCylinderError,
    QAttribute,
    QConsistent,
    QId,
    QObs,
    QProd,
    QueryPushforwardCounterexample,
    QuestionIR,
    RealSort,
    RelationEntry,
    SMTRel,
    ScopeExclusion,
    SymFiniteRel,
    SymbolicParamSort,
    TimeoutDiagnostic,
    TransportIR,
    TupleSort,
    UnstatedRel,
    algebraic_reparam,
    bitset_val,
    bool_sort,
    bool_val,
    build_glossary_bijection_transport,
    coerce_ground_val_for_sort,
    comp_decl,
    comp_delete_edit_decl,
    compute_ir_handle,
    default_indices,
    enum_sort,
    enum_val,
    ext_rel,
    finite_set_sort,
    full_rel,
    identity_edit_decl,
    infer_smt_fragment,
    int_range_sort,
    int_sort,
    int_val,
    load_compact_organization,
    load_compact_spec,
    make_candidate_account,
    make_organization,
    make_port_set_knob,
    make_qid,
    make_qobs,
    make_question,
    make_transport,
    noop_edit_decl,
    parse_expr,
    parse_sort,
    partition_candidate_background,
    port_decl,
    port_map,
    port_set_edit_decl,
    real_sort,
    real_val,
    rel_entry,
    rel_replace_edit_decl,
    reporting_edit_decl,
    scope_exclusion,
    smt_rel,
    sym_finite_rel,
    symbolic_param_sort,
    tuple_sort,
    tuple_val,
    unstated_rel,
    validate_ground_val_against_sort,
)
from fable_harness.kernel import (
    CompiledOrg,
    IdentifiabilityReport,
    KernelResourceCaps,
    check_account,
    check_dual_metamorphic,
    check_f2_and_tau,
    check_identifiability,
    check_query_fidelity,
    compute_qrange,
    derive_roles,
    diagnose_background_placement,
    eval_noncircular,
    eval_nonvacuous,
    extract_minimal_unsat_core,
    infer_respect,
    resolve_axiom_bridge_comps,
    validate_and_echo_organization,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from fable_harness.kernel.finite_eval import (
    _eval_finite_expr_dag,
    can_use_finite_single_org,
    can_use_finite_table_eval,
    try_finite_eval_noncircular_answers,
    try_finite_f2_pairs,
    try_finite_query_fidelity,
)


def _bool_iff_dag(p1: str, p2: str):
    eb = ExprBuilder()
    eb.iff(eb.var(p1), eb.var(p2))
    return eb.build()


def _bool_eq_const_dag(p: str, val: bool):
    eb = ExprBuilder()
    eb.eq(eb.var(p), eb.bool_const(val))
    return eb.build()


# ---------------------------------------------------------------------------
# Milestone 1 (Change 1A - IR): UnstatedRel & EditNoOpTag
# ---------------------------------------------------------------------------


def test_m1_unstated_rel_and_edit_noop_roundtrip_and_handle_determinism() -> None:
    """JSON round-trip and SHA-256 handle determinism for UnstatedRel & EditNoOpTag."""
    org = OrganizationIR(
        org_id="org_m1_rt",
        ports=[
            PortDecl(port_id="x", sort=BoolSort(kind="bool")),
            PortDecl(port_id="y", sort=BoolSort(kind="bool")),
        ],
        components=[
            CompDecl(comp_id="cx", footprint=["x"]),
            CompDecl(comp_id="cxy", footprint=["x", "y"]),
        ],
        edits=[
            EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
            EditDecl(edit_id="noop_e", edit_tag=EditNoOpTag(kind="no_op"), repl=[]),
            EditDecl(
                edit_id="repl_unstated",
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                repl=["cxy"],
            ),
        ],
        identity_edit="id",
        compose_table=[],
        boundaries=["b0"],
        relations=[
            RelationEntry(
                comp_id="cx",
                edit_id="id",
                boundary_id="b0",
                spec=UnstatedRel(kind="unstated_rel", reason="upstream rule omitted"),
            ),
            RelationEntry(
                comp_id="cxy",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_iff_dag("x", "y")),
            ),
            RelationEntry(
                comp_id="cxy",
                edit_id="repl_unstated",
                boundary_id="b0",
                spec=UnstatedRel(kind="unstated_rel", reason="post-edit law omitted"),
            ),
        ],
    )

    raw_json = org.model_dump_json()
    reloaded = OrganizationIR.model_validate_json(raw_json)
    assert reloaded == org
    h1 = compute_ir_handle("org", org)
    h2 = compute_ir_handle("org", reloaded)
    assert h1 == h2
    assert h1.startswith("org_sha256:") and len(h1) == len("org_sha256:") + 64

    # Modifying UnstatedRel reason must deterministically alter the SHA-256 handle.
    org_alt = OrganizationIR.model_validate_json(
        raw_json.replace("upstream rule omitted", "different reason text")
    )
    assert compute_ir_handle("org", org_alt) != h1

    # Empty UnstatedRel.reason is rejected at validation time.
    with pytest.raises(ValidationError):
        UnstatedRel(kind="unstated_rel", reason="")


def test_m1_edit_noop_inheritance_and_override_rejection() -> None:
    """EditNoOpTag inherits baseline relations, has empty port-setting, and rejects overrides."""
    org = OrganizationIR(
        org_id="org_m1_noop",
        ports=[
            PortDecl(port_id="x", sort=BoolSort(kind="bool")),
            PortDecl(port_id="y", sort=BoolSort(kind="bool")),
        ],
        components=[
            CompDecl(comp_id="cx", footprint=["x"]),
            CompDecl(comp_id="cxy", footprint=["x", "y"]),
        ],
        edits=[
            EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
            EditDecl(edit_id="noop_e", edit_tag=EditNoOpTag(kind="no_op"), repl=[]),
            EditDecl(edit_id="noop_with_repl", edit_tag=EditNoOpTag(kind="no_op"), repl=["cx"]),
            EditDecl(
                edit_id="comp_noop",
                edit_tag=EditCompositeTag(
                    kind="composite",
                    sub_tags=[
                        EditPortSetTag(
                            kind="port_set",
                            port_id="x",
                            assigned_comp_id="cx",
                            target_values=[GroundBool(kind="bool", value=True)],
                        ),
                        EditNoOpTag(kind="no_op"),
                    ],
                ),
                repl=["cx", "cxy"],
            ),
        ],
        identity_edit="id",
        compose_table=[],
        boundaries=["b0"],
        relations=[
            RelationEntry(
                comp_id="cx",
                edit_id="id",
                boundary_id="b0",
                spec=FullRel(kind="full_rel"),
            ),
            RelationEntry(
                comp_id="cxy",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_iff_dag("x", "y")),
            ),
            RelationEntry(
                comp_id="cx",
                edit_id="comp_noop",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_eq_const_dag("x", True)),
            ),
        ],
    )

    co = validate_static_and_algebra(org)
    # Even when repl lists cx without a RelationEntry, EditNoOpTag inherits baseline instead of FullRel.
    assert co.get_effective_rel_spec("cx", "noop_with_repl", "b0") == FullRel(kind="full_rel")
    assert isinstance(co.get_effective_rel_spec("cxy", "noop_e", "b0"), SymFiniteRel)
    assert isinstance(co.get_effective_rel_spec("cxy", "comp_noop", "b0"), SymFiniteRel)
    assert str(co.compile_component_rel("cxy", "noop_e", "b0")) == str(
        co.compile_component_rel("cxy", "id", "b0")
    )
    assert str(co.sol_formula("noop_e", "b0")) == str(co.sol_formula("id", "b0"))

    # Overriding a RelationEntry on an EditNoOpTag edit is forbidden.
    with pytest.raises((CFSIRError, ValidationError), match="EditNoOpTag"):
        OrganizationIR(
            org_id="org_m1_bad_noop",
            ports=[PortDecl(port_id="x", sort=BoolSort(kind="bool"))],
            components=[CompDecl(comp_id="cx", footprint=["x"])],
            edits=[
                EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
                EditDecl(edit_id="noop_e", edit_tag=EditNoOpTag(kind="no_op"), repl=["cx"]),
            ],
            identity_edit="id",
            compose_table=[],
            boundaries=["b0"],
            relations=[
                RelationEntry(
                    comp_id="cx", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")
                ),
                RelationEntry(
                    comp_id="cx",
                    edit_id="noop_e",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_eq_const_dag("x", True)),
                ),
            ],
        )


def test_m1_unstated_triples_for_and_raw_sol_formula_guard() -> None:
    """CompiledOrg reports canonical unstated_triples_for and blocks unchecked raw Z3 compilation."""
    org = OrganizationIR(
        org_id="org_m1_un",
        ports=[
            PortDecl(port_id="a", sort=BoolSort(kind="bool")),
            PortDecl(port_id="b", sort=EnumSort(kind="enum", symbols=["u", "v"])),
        ],
        components=[
            CompDecl(comp_id="c1", footprint=["a"]),
            CompDecl(comp_id="c2", footprint=["a", "b"]),
        ],
        edits=[
            EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
            EditDecl(edit_id="noop_e", edit_tag=EditNoOpTag(kind="no_op"), repl=[]),
            EditDecl(
                edit_id="replace_c2",
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                repl=["c2"],
            ),
        ],
        identity_edit="id",
        compose_table=[],
        boundaries=["b0"],
        relations=[
            RelationEntry(
                comp_id="c1",
                edit_id="id",
                boundary_id="b0",
                spec=UnstatedRel(kind="unstated_rel", reason="missing c1 law"),
            ),
            RelationEntry(
                comp_id="c2",
                edit_id="id",
                boundary_id="b0",
                spec=FullRel(kind="full_rel"),
            ),
            RelationEntry(
                comp_id="c2",
                edit_id="replace_c2",
                boundary_id="b0",
                spec=UnstatedRel(kind="unstated_rel", reason="missing replaced c2"),
            ),
        ],
    )

    co = validate_static_and_algebra(org)
    assert co.is_unstated_rel("c1", "id", "b0") is True
    assert co.is_unstated_rel("c1", "noop_e", "b0") is True
    assert co.is_unstated_rel("c2", "id", "b0") is False
    assert co.is_unstated_rel("c2", "replace_c2", "b0") is True

    # Stated subnetwork + stated pair returns [] and compiles via sol_formula normally.
    assert co.unstated_triples_for(["c2"], [("id", "b0")]) == []
    assert co.sol_formula("id", "b0", comp_subset=["c2"]) is not None

    # Exact canonical format across comps x pairs (with deduplication & sorting).
    tags = co.unstated_triples_for(
        ["c1", "c2", "c1"],
        [("id", "b0"), ("noop_e", "b0"), ("replace_c2", "b0")],
    )
    assert tags == [
        "unstated_rel:org_m1_un:c1@id,b0:missing c1 law",
        "unstated_rel:org_m1_un:c1@noop_e,b0:missing c1 law",
        "unstated_rel:org_m1_un:c1@replace_c2,b0:missing c1 law",
        "unstated_rel:org_m1_un:c2@replace_c2,b0:missing replaced c2",
    ]

    # Raw sol_formula or compile_relation_spec on an UnstatedRel triple must raise CFSIRError.
    with pytest.raises(CFSIRError, match="UnstatedRel"):
        co.sol_formula("id", "b0")
    with pytest.raises(CFSIRError, match="UnstatedRel"):
        co.compile_relation_spec("c1", UnstatedRel(kind="unstated_rel", reason="missing c1 law"))

    # validate_and_echo_organization succeeds without crashing and reports unstated_triples.
    echo = validate_and_echo_organization(DefineOrganizationInput(organization=org, reparameterizations=[]))
    assert not echo.is_error
    payload = json.loads(echo.echo_json)
    assert payload["sol_d_1_b0_satisfiable"] is None
    assert payload["unstated_triples"] == ["unstated_rel:org_m1_un:c1@id,b0:missing c1 law"]


# ---------------------------------------------------------------------------
# Milestone 2 (Change 1B - Kernel): Unsettled Verdict Propagation & Priority
# ---------------------------------------------------------------------------


def _identity_port_maps(ports: list[PortDecl]) -> list[PortMapEntry]:
    pms: list[PortMapEntry] = []
    for p in ports:
        eb = ExprBuilder()
        eb.var(p.port_id)
        pms.append(
            PortMapEntry(
                target_port=p.port_id,
                source_ports=[p.port_id],
                value_map=None,
                expr_map=eb.build(),
            )
        )
    return pms


def _build_p4_mimo_with_unstated() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """Mirror Audit 06/notation-probe P4 (Q2-G-mimo-v2.6-flash-3) with explicit UnstatedRel."""
    ports = [
        PortDecl(port_id="interval", sort=EnumSort(kind="enum", symbols=["inside_ab", "other"])),
        PortDecl(port_id="inp", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
        PortDecl(port_id="enc", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
        PortDecl(port_id="env", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
        PortDecl(port_id="out", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
        PortDecl(port_id="mu_ok", sort=BoolSort(kind="bool")),
        PortDecl(port_id="v_ok", sort=BoolSort(kind="bool")),
    ]
    comp_specs = [
        ("inputs", ["interval", "inp"]),
        ("encoding", ["inp", "enc"]),
        ("environment", ["env"]),
        ("implementation", ["enc", "env", "out"]),
        ("measurement", ["out", "mu_ok"]),
        ("verifier", ["inp", "out", "v_ok"]),
    ]
    edit_specs = [
        ("T1_equivalent_impl", "implementation"),
        ("T2_vary_environment", "environment"),
        ("T4_shift_boundaries", "inputs"),
        ("T5_vary_representation", "encoding"),
        ("T6_extend_domain", "inputs"),
        ("T7_independent_verifier", "verifier"),
    ]

    def _make_org(org_id: str, prefix: str) -> OrganizationIR:
        comps = [CompDecl(comp_id=prefix + cid, footprint=fp) for cid, fp in comp_specs]
        edits = [EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[])] + [
            EditDecl(
                edit_id=eid,
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                repl=[prefix + target],
            )
            for eid, target in edit_specs
        ]
        rels = [
            RelationEntry(
                comp_id=prefix + cid,
                edit_id="id",
                boundary_id="b0",
                spec=UnstatedRel(kind="unstated_rel", reason=f"{cid}_baseline_law_unstated"),
            )
            for cid, _ in comp_specs
        ] + [
            RelationEntry(
                comp_id=prefix + target,
                edit_id=eid,
                boundary_id="b0",
                spec=UnstatedRel(kind="unstated_rel", reason=f"{eid}_{target}_law_unstated"),
            )
            for eid, target in edit_specs
        ]
        return OrganizationIR(
            org_id=org_id,
            ports=ports,
            components=comps,
            edits=edits,
            identity_edit="id",
            compose_table=[],
            boundaries=["b0"],
            relations=rels,
        )

    d_org = _make_org("D_Q2mimo", "")
    e_org = _make_org("E_Q2mimo", "k_")
    edit_ids = ["id"] + [eid for eid, _ in edit_specs]
    question = QuestionIR(
        question_id="q_Q2mimo",
        org_handle=d_org.org_id,
        baseline_boundary="b0",
        contract_pairs=[(eid, "b0") for eid in edit_ids],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["interval", "mu_ok"], partition_map=None),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    transport = TransportIR(
        transport_id="t_Q2mimo",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit=eid, dst_edit=eid) for eid in edit_ids],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k_" + cid, target_comps=[cid]) for cid, _ in comp_specs],
        pi=_identity_port_maps(ports),
    )
    cand = CandidateAccountIR(
        candidate_id="cand_Q2mimo",
        question_handle=question.question_id,
        model_org=e_org,
        transport=transport,
        active_gamma=["k_encoding", "k_implementation"],
        subnetwork_background=["k_inputs", "k_environment", "k_measurement", "k_verifier"],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d_org, e_org, question, cand


def test_m2_p4_unstated_rel_returns_unsettled_not_nc2b() -> None:
    """Probe P4 with UnstatedRel returns status='unsettled' listing missing laws instead of NC-2b."""
    d_org, e_org, question, cand = _build_p4_mimo_with_unstated()
    co_d = validate_static_and_algebra(d_org)
    co_e = validate_static_and_algebra(e_org)

    # indices=None alongside unsettled input appends "missing_declared_indices".
    v_no_idx = check_account(co_d, co_e, question, cand)
    assert v_no_idx.status == "unsettled"
    assert v_no_idx.counterexample is None
    assert "missing_declared_indices" in v_no_idx.unsettled_reasons
    assert any(r.startswith("unstated_rel:D_Q2mimo:") for r in v_no_idx.unsettled_reasons)
    assert any(r.startswith("unstated_rel:E_Q2mimo:") for r in v_no_idx.unsettled_reasons)

    det = json.loads(v_no_idx.details_json)
    assert det["Account"] == "unsettled"
    assert det["nc_failed_clause"] is None
    assert det["conjunct_status"] == {
        "Account": "unsettled",
        "ExposureComplete": "true",
        "F1": "unsettled",
        "F2": "unsettled",
        "A": "unsettled",
        "NonCircular": "unsettled",
        "NonVacuous": "unsettled",
    }

    # Explicit indices omits "missing_declared_indices" while preserving all unstated_rel manifests.
    explicit_idx = DeclaredIndices(
        grain_l="declared_default",
        boundary_beta="declared_default",
        continuity_omega="declared_default",
        contract_id="p4_contract",
        standard_or_metric=None,
    )
    v_with_idx = check_account(co_d, co_e, question, cand, indices=explicit_idx)
    assert v_with_idx.status == "unsettled"
    assert v_with_idx.counterexample is None
    assert "missing_declared_indices" not in v_with_idx.unsettled_reasons
    assert len(v_with_idx.unsettled_reasons) >= 12


def test_m2_definite_refutation_priority_over_unstated() -> None:
    """Stated F1 failure and structural defects still return status='refuted' despite UnstatedRel."""
    ports = [
        PortDecl(port_id="x", sort=BoolSort(kind="bool")),
        PortDecl(port_id="y", sort=BoolSort(kind="bool")),
        PortDecl(port_id="u", sort=BoolSort(kind="bool")),
        PortDecl(port_id="v", sort=BoolSort(kind="bool")),
    ]
    eb_neq = ExprBuilder()
    eb_neq.neq(eb_neq.var("x"), eb_neq.var("y"))

    d_org = OrganizationIR(
        org_id="D_prio",
        ports=ports,
        components=[
            CompDecl(comp_id="c_in", footprint=["x"]),
            CompDecl(comp_id="c_broken", footprint=["x", "y"]),
            CompDecl(comp_id="c_un", footprint=["u", "v"]),
        ],
        edits=[
            EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
            EditDecl(
                edit_id="set_x_t",
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="x",
                    assigned_comp_id="c_in",
                    target_values=[GroundBool(kind="bool", value=True)],
                ),
                repl=["c_in"],
            ),
            EditDecl(
                edit_id="repl_broken",
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                repl=["c_broken"],
            ),
            EditDecl(
                edit_id="excluded_edit",
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                repl=["c_un"],
            ),
        ],
        identity_edit="id",
        compose_table=[],
        boundaries=["b0"],
        relations=[
            RelationEntry(comp_id="c_in", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="c_broken",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_iff_dag("x", "y")),
            ),
            RelationEntry(
                comp_id="c_un",
                edit_id="id",
                boundary_id="b0",
                spec=UnstatedRel(kind="unstated_rel", reason="unrelated_d_unstated"),
            ),
            RelationEntry(
                comp_id="c_in",
                edit_id="set_x_t",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_eq_const_dag("x", True)),
            ),
            RelationEntry(
                comp_id="c_broken",
                edit_id="repl_broken",
                boundary_id="b0",
                spec=FullRel(kind="full_rel"),
            ),
            RelationEntry(
                comp_id="c_un",
                edit_id="excluded_edit",
                boundary_id="b0",
                spec=UnstatedRel(kind="unstated_rel", reason="excluded_edit_unstated"),
            ),
        ],
    )
    e_rels = [
        RelationEntry(comp_id="k_in", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
        # k_broken disagrees with D's c_broken at identity (x != y vs x <-> y).
        RelationEntry(
            comp_id="k_broken",
            edit_id="id",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_neq.build()),
        ),
        RelationEntry(
            comp_id="k_un",
            edit_id="id",
            boundary_id="b0",
            spec=UnstatedRel(kind="unstated_rel", reason="unrelated_e_unstated"),
        ),
        RelationEntry(
            comp_id="k_in",
            edit_id="set_x_t",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_eq_const_dag("x", True)),
        ),
        RelationEntry(
            comp_id="k_broken",
            edit_id="repl_broken",
            boundary_id="b0",
            spec=FullRel(kind="full_rel"),
        ),
        RelationEntry(
            comp_id="k_un",
            edit_id="excluded_edit",
            boundary_id="b0",
            spec=UnstatedRel(kind="unstated_rel", reason="excluded_edit_e_unstated"),
        ),
    ]
    e_org = OrganizationIR(
        org_id="E_prio",
        ports=ports,
        components=[
            CompDecl(comp_id="k_in", footprint=["x"]),
            CompDecl(comp_id="k_broken", footprint=["x", "y"]),
            CompDecl(comp_id="k_un", footprint=["u", "v"]),
        ],
        edits=[
            EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
            EditDecl(
                edit_id="set_x_t",
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="x",
                    assigned_comp_id="k_in",
                    target_values=[GroundBool(kind="bool", value=True)],
                ),
                repl=["k_in"],
            ),
            EditDecl(
                edit_id="repl_broken",
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                repl=["k_broken"],
            ),
            EditDecl(
                edit_id="excluded_edit",
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                repl=["k_un"],
            ),
        ],
        identity_edit="id",
        compose_table=[],
        boundaries=["b0"],
        relations=e_rels,
    )

    co_d = validate_static_and_algebra(d_org)
    co_e = validate_static_and_algebra(e_org)
    transport = TransportIR(
        transport_id="t_prio",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[
            EditMapEntry(src_edit="id", dst_edit="id"),
            EditMapEntry(src_edit="set_x_t", dst_edit="set_x_t"),
            EditMapEntry(src_edit="repl_broken", dst_edit="repl_broken"),
        ],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_in", target_comps=["c_in"]),
            AnchorMapEntry(model_comp="k_broken", target_comps=["c_broken"]),
            AnchorMapEntry(model_comp="k_un", target_comps=["c_un"]),
        ],
        pi=_identity_port_maps(ports),
    )
    q_excl = QuestionIR(
        question_id="q_prio",
        org_handle=d_org.org_id,
        baseline_boundary="b0",
        contract_pairs=[("id", "b0"), ("set_x_t", "b0"), ("repl_broken", "b0")],
        scope_exclusions=[
            ScopeExclusion(edit_id="excluded_edit", reason_kind="formal_scope", rationale="out of scope")
        ],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    assert infer_respect(q_excl.query, co_d, q_excl.contract_pairs)[0] == "production"

    cand = CandidateAccountIR(
        candidate_id="cand_prio",
        question_handle=q_excl.question_id,
        model_org=e_org,
        transport=transport,
        active_gamma=["k_broken", "k_un"],
        subnetwork_background=[],
        assembly_background=["k_in"],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )

    # 1. Broken stated singleton returns status="refuted" with F1Counterexample despite UnstatedRel.
    vf1 = verify_f1_portfolio(
        co_d, co_e, transport, cand.active_gamma, q_excl.contract_pairs, subnetwork_background=[]
    )
    assert vf1.status == "refuted"
    assert isinstance(vf1.counterexample, F1Counterexample)
    assert vf1.counterexample.subset_U == ["k_broken"]

    vacc = check_account(co_d, co_e, q_excl, cand)
    assert vacc.status == "refuted"
    assert isinstance(vacc.counterexample, F1Counterexample)

    # 2. Structural defects also still refute alongside UnstatedRel.
    cand_bad_bnd = cand.model_copy(update={"boundary_ans_ports_e": ["y"]})
    vnc = eval_noncircular(co_d, co_e, q_excl, cand_bad_bnd)
    assert vnc.status == "refuted"
    assert isinstance(vnc.counterexample, NonCircularityDefect)
    assert vnc.counterexample.failed_clause == "NC-2a"

    q_silent = q_excl.model_copy(update={"scope_exclusions": []})
    vacc_nv = check_account(co_d, co_e, q_silent, cand, require_scope_exclusions=True)
    assert vacc_nv.status == "refuted"


# ---------------------------------------------------------------------------
# Milestone 3 (Change 2): Background Diagnostics & Auto-Routing
# ---------------------------------------------------------------------------


def test_m3_reduced_p2_background_diagnostic_and_autoroute() -> None:
    """Audit 07 reduced P2: diagnose_background_placement warns; partition_candidate_background certifies."""
    ports = [
        PortDecl(port_id="z", sort=BoolSort(kind="bool")),
        PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
        PortDecl(port_id="kx", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
    ]

    def _make_p2_org(org_id: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=org_id,
            ports=ports,
            components=[
                CompDecl(comp_id="z_in", footprint=["z"]),
                CompDecl(comp_id="method_X", footprint=["z", "k", "kx"]),
            ],
            edits=[
                EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
                EditDecl(
                    edit_id="do_z0",
                    edit_tag=EditPortSetTag(
                        kind="port_set",
                        port_id="z",
                        assigned_comp_id="z_in",
                        target_values=[GroundBool(kind="bool", value=False)],
                    ),
                    repl=["z_in"],
                ),
            ],
            identity_edit="id",
            compose_table=[],
            boundaries=["b0"],
            relations=[
                RelationEntry(comp_id="z_in", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(
                    comp_id="method_X", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")
                ),
                RelationEntry(
                    comp_id="z_in",
                    edit_id="do_z0",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_eq_const_dag("z", False)),
                ),
            ],
        )

    d_org = _make_p2_org("D_p2_red")
    e_org = _make_p2_org("E_p2_red")
    co_d = validate_static_and_algebra(d_org)
    co_e = validate_static_and_algebra(e_org)
    pairs = [("id", "b0"), ("do_z0", "b0")]
    transport = TransportIR(
        transport_id="t_p2_red",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="id", dst_edit="id"), EditMapEntry(src_edit="do_z0", dst_edit="do_z0")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="z_in", target_comps=["z_in"]),
            AnchorMapEntry(model_comp="method_X", target_comps=["method_X"]),
        ],
        pi=_identity_port_maps(ports),
    )
    q = QuestionIR(
        question_id="q_p2_red",
        org_handle=d_org.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["kx"], partition_map=None),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )

    cand_bad = CandidateAccountIR(
        candidate_id="cand_p2_bad",
        question_handle=q.question_id,
        model_org=e_org,
        transport=transport,
        active_gamma=["method_X"],
        subnetwork_background=["z_in"],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    vf1_bad = verify_f1_portfolio(
        co_d, co_e, transport, cand_bad.active_gamma, pairs, subnetwork_background=cand_bad.subnetwork_background
    )
    assert vf1_bad.status == "refuted"
    bg_warns = diagnose_background_placement(co_d, co_e, cand_bad, ["kx"])
    assert any("z_in" in w and "EditPortSetTag" in w for w in bg_warns)

    vacc_bad = check_account(co_d, co_e, q, cand_bad)
    assert vacc_bad.status == "refuted"
    det_bad = json.loads(vacc_bad.details_json)
    assert any("z_in" in w for w in det_bad["background_warnings"])

    eff_gamma, sub_bg, asm_bg = partition_candidate_background(e_org, transport, ["method_X"], ["kx"])
    assert eff_gamma == ["method_X"]
    assert sub_bg == []
    assert asm_bg == ["z_in"]

    vf1_fixed = verify_f1_portfolio(co_d, co_e, transport, eff_gamma, pairs, subnetwork_background=sub_bg)
    assert vf1_fixed.status == "certified"
    cand_fixed = cand_bad.model_copy(
        update={
            "active_gamma": eff_gamma,
            "subnetwork_background": sub_bg,
            "assembly_background": asm_bg,
        }
    )
    assert diagnose_background_placement(co_d, co_e, cand_fixed, ["kx"]) == []


def test_m3_reduced_p6_and_anchored_promotion() -> None:
    """Audit 07 reduced P6: omega_P warning + routing to assembly_background certifies (F1); anchored promotion works."""
    ports = [
        PortDecl(port_id="x_edge", sort=EnumSort(kind="enum", symbols=["necessitate", "probabilify", "silent"])),
        PortDecl(port_id="x_settles", sort=BoolSort(kind="bool")),
        PortDecl(port_id="omega_single", sort=BoolSort(kind="bool")),
        PortDecl(
            port_id="y_cond",
            sort=EnumSort(kind="enum", symbols=["leeway", "sourcehood", "reasons_responsiveness"]),
        ),
        PortDecl(port_id="free_ok", sort=BoolSort(kind="bool")),
    ]

    def _make_p6_org(org_id: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=org_id,
            ports=ports,
            components=[
                CompDecl(comp_id="causal_C", footprint=["x_edge", "x_settles"]),
                CompDecl(comp_id="omega_P", footprint=["x_settles", "omega_single"]),
                CompDecl(comp_id="freedom_Y", footprint=["y_cond", "omega_single", "free_ok"]),
            ],
            edits=[
                EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
                EditDecl(
                    edit_id="repl_c",
                    edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                    repl=["causal_C"],
                ),
            ],
            identity_edit="id",
            compose_table=[],
            boundaries=["b0"],
            relations=[
                RelationEntry(comp_id="causal_C", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(
                    comp_id="omega_P",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_iff_dag("omega_single", "x_settles")),
                ),
                RelationEntry(comp_id="freedom_Y", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(
                    comp_id="causal_C",
                    edit_id="repl_c",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_eq_const_dag("x_settles", False)),
                ),
            ],
        )

    d_org = _make_p6_org("D_p6_red")
    e_org = _make_p6_org("E_p6_red")
    co_d = validate_static_and_algebra(d_org)
    co_e = validate_static_and_algebra(e_org)
    pairs = [("id", "b0"), ("repl_c", "b0")]
    transport = TransportIR(
        transport_id="t_p6_red",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="id", dst_edit="id"), EditMapEntry(src_edit="repl_c", dst_edit="repl_c")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="causal_C", target_comps=["causal_C"]),
            AnchorMapEntry(model_comp="omega_P", target_comps=["omega_P"]),
            AnchorMapEntry(model_comp="freedom_Y", target_comps=["freedom_Y"]),
        ],
        pi=_identity_port_maps(ports),
    )
    q = QuestionIR(
        question_id="q_p6_red",
        org_handle=d_org.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["free_ok"], partition_map=None),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )

    cand_bad = CandidateAccountIR(
        candidate_id="cand_p6_bad",
        question_handle=q.question_id,
        model_org=e_org,
        transport=transport,
        active_gamma=["causal_C", "freedom_Y"],
        subnetwork_background=["omega_P"],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    vf1_bad = verify_f1_portfolio(
        co_d, co_e, transport, cand_bad.active_gamma, pairs, subnetwork_background=cand_bad.subnetwork_background
    )
    assert vf1_bad.status == "refuted"
    warns = diagnose_background_placement(co_d, co_e, cand_bad, ["free_ok"])
    assert any("omega_P" in w for w in warns)

    eff_gamma, sub_bg, asm_bg = partition_candidate_background(
        e_org, transport, ["causal_C", "freedom_Y"], ["free_ok"]
    )
    assert eff_gamma == ["causal_C", "freedom_Y"]
    assert sub_bg == []
    assert asm_bg == ["omega_P"]

    vf1_fixed = verify_f1_portfolio(co_d, co_e, transport, eff_gamma, pairs, subnetwork_background=sub_bg)
    assert vf1_fixed.status == "certified"

    # Anchored component intersecting queried_e_ports is promoted into effective_gamma;
    # internal FullRel connector stays in subnetwork_background.
    e_promo = OrganizationIR(
        org_id="E_promo",
        ports=[
            PortDecl(port_id="a", sort=BoolSort(kind="bool")),
            PortDecl(port_id="b", sort=BoolSort(kind="bool")),
            PortDecl(port_id="q", sort=BoolSort(kind="bool")),
        ],
        components=[
            CompDecl(comp_id="g_core", footprint=["a", "b"]),
            CompDecl(comp_id="conn_full", footprint=["a", "b"]),
            CompDecl(comp_id="q_rule", footprint=["b", "q"]),
            CompDecl(comp_id="unanc_q", footprint=["q"]),
        ],
        edits=[EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[])],
        identity_edit="id",
        compose_table=[],
        boundaries=["b0"],
        relations=[
            RelationEntry(comp_id="g_core", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="conn_full", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="q_rule",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_iff_dag("b", "q")),
            ),
            RelationEntry(comp_id="unanc_q", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    t_promo = TransportIR(
        transport_id="t_promo",
        src_org_id=e_promo.org_id,
        dst_org_id=e_promo.org_id,
        tau=[EditMapEntry(src_edit="id", dst_edit="id")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="g_core", target_comps=["g_core"]),
            AnchorMapEntry(model_comp="q_rule", target_comps=["q_rule"]),
        ],
        pi=_identity_port_maps(e_promo.ports),
    )
    eg, sbg, abg = partition_candidate_background(e_promo, t_promo, ["g_core"], ["q"])
    assert eg == ["g_core", "q_rule"]
    assert sbg == ["conn_full"]
    assert abg == ["unanc_q"]


# ---------------------------------------------------------------------------
# Milestone 4 (Change 3): Footprint-Touch Narrowing of NC-2b Clamps (D-touch)
# ---------------------------------------------------------------------------


def _ext_ints(rows: list[tuple[int, ...]]) -> ExtRel:
    return ExtRel(kind="ext_rel", rows=[[int_val(v) for v in row] for row in rows])


def test_m4_dtouch_certifies_2d_and_exp4_v2_v5() -> None:
    """Whole-codomain chain cases (2d, Exp4 V2, Exp4 V5) certify in strengthened_v1 under D-touch."""
    # 1. Case 2d (fallback, all 5 components in active_gamma; cf unconstrained at baseline).
    ports_2d = ["u", "m", "y", "w", "v"]
    comps_2d = [("cu", ["u"]), ("cf", ["u", "m"]), ("ch", ["m", "y"]), ("cw", ["m", "w"]), ("cv", ["w", "v"])]
    eq_rows = [(0, 0), (1, 1)]
    sort_01 = IntRangeSort(kind="int_range", lo=0, hi=1)

    def _org_2d(org_id: str, prefix: str) -> OrganizationIR:
        edits = [
            EditDecl(edit_id="1", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
            EditDecl(
                edit_id="set_u1",
                edit_tag=EditPortSetTag(
                    kind="port_set", port_id="u", assigned_comp_id=prefix + "cu", target_values=[int_val(1)]
                ),
                repl=[prefix + "cu"],
            ),
            EditDecl(edit_id="rep_f", edit_tag=EditRelationReplaceTag(kind="rel_replace"), repl=[prefix + "cf"]),
            EditDecl(
                edit_id="del_w",
                edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=[prefix + "cw"]),
                repl=[prefix + "cw"],
            ),
        ]
        rels = [
            RelationEntry(comp_id=prefix + "cu", edit_id="1", boundary_id="b0", spec=_ext_ints([(0,)])),
            RelationEntry(comp_id=prefix + "cf", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id=prefix + "ch", edit_id="1", boundary_id="b0", spec=_ext_ints(eq_rows)),
            RelationEntry(comp_id=prefix + "cw", edit_id="1", boundary_id="b0", spec=_ext_ints(eq_rows)),
            RelationEntry(comp_id=prefix + "cv", edit_id="1", boundary_id="b0", spec=_ext_ints(eq_rows)),
            RelationEntry(comp_id=prefix + "cu", edit_id="set_u1", boundary_id="b0", spec=_ext_ints([(1,)])),
            RelationEntry(comp_id=prefix + "cf", edit_id="rep_f", boundary_id="b0", spec=_ext_ints([(0, 1), (1, 1)])),
        ]
        return OrganizationIR(
            org_id=org_id,
            ports=[PortDecl(port_id=p, sort=sort_01) for p in ports_2d],
            components=[CompDecl(comp_id=prefix + c, footprint=fp) for c, fp in comps_2d],
            edits=edits,
            identity_edit="1",
            compose_table=[],
            boundaries=["b0"],
            relations=rels,
        )

    d_2d = _org_2d("D_2d", "")
    e_2d = _org_2d("E_2d", "k_")
    pairs_2d = [("1", "b0"), ("set_u1", "b0"), ("rep_f", "b0"), ("del_w", "b0")]
    q_2d = QuestionIR(
        question_id="q_2d",
        org_handle=d_2d.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs_2d,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=["explain_answer"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_2d = TransportIR(
        transport_id="t_2d",
        src_org_id=d_2d.org_id,
        dst_org_id=e_2d.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a, _ in pairs_2d],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k_" + c, target_comps=[c]) for c, _ in comps_2d],
        pi=_identity_port_maps(d_2d.ports),
    )
    cand_2d = CandidateAccountIR(
        candidate_id="cand_2d",
        question_handle=q_2d.question_id,
        model_org=e_2d,
        transport=t_2d,
        active_gamma=["k_cu", "k_cf", "k_ch", "k_cw", "k_cv"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_2d = check_account(
        validate_static_and_algebra(d_2d),
        validate_static_and_algebra(e_2d),
        q_2d,
        cand_2d,
        cfs_semantics_mode="strengthened_v1",
    )
    assert v_2d.status == "certified"

    # 2. Exp4 V2 (hi=1, cu=[0, 1]) and V5 (hi=2, cu=[0, 1, 2]).
    for name, hi, cu_vals in [("V2", 1, [0, 1]), ("V5", 2, [0, 1, 2])]:
        s_rng = IntRangeSort(kind="int_range", lo=0, hi=hi)
        dom = list(range(hi + 1))
        eq = [(v, v) for v in dom]
        rep = [(v, 1) for v in dom]
        p_decl = [PortDecl(port_id=p, sort=s_rng) for p in ("u", "m", "y")]

        def _org_exp4(org_id: str, prefix: str) -> OrganizationIR:
            return OrganizationIR(
                org_id=org_id,
                ports=p_decl,
                components=[
                    CompDecl(comp_id=prefix + "cu", footprint=["u"]),
                    CompDecl(comp_id=prefix + "cf", footprint=["u", "m"]),
                    CompDecl(comp_id=prefix + "ch", footprint=["m", "y"]),
                ],
                edits=[
                    EditDecl(edit_id="1", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
                    EditDecl(
                        edit_id="rep_f",
                        edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                        repl=[prefix + "cf"],
                    ),
                ],
                identity_edit="1",
                compose_table=[],
                boundaries=["b0"],
                relations=[
                    RelationEntry(
                        comp_id=prefix + "cu", edit_id="1", boundary_id="b0", spec=_ext_ints([(v,) for v in cu_vals])
                    ),
                    RelationEntry(comp_id=prefix + "cf", edit_id="1", boundary_id="b0", spec=_ext_ints(eq)),
                    RelationEntry(comp_id=prefix + "ch", edit_id="1", boundary_id="b0", spec=_ext_ints(eq)),
                    RelationEntry(comp_id=prefix + "cf", edit_id="rep_f", boundary_id="b0", spec=_ext_ints(rep)),
                ],
            )

        d_exp = _org_exp4(f"D_{name}", "")
        e_exp = _org_exp4(f"E_{name}", "k_")
        pairs_e = [("1", "b0"), ("rep_f", "b0")]
        q_exp = QuestionIR(
            question_id=f"q_{name}",
            org_handle=d_exp.org_id,
            baseline_boundary="b0",
            contract_pairs=pairs_e,
            scope_exclusions=[],
            query=QProd(kind="production", target_ports=["y"], partition_map=None),
            obligations_O=["explain_answer"],
            contract_provenance="declared",
            inferred_respect="production",
            cfs_semantics_mode="strengthened_v1",
        )
        t_exp = TransportIR(
            transport_id=f"t_{name}",
            src_org_id=d_exp.org_id,
            dst_org_id=e_exp.org_id,
            tau=[EditMapEntry(src_edit=a, dst_edit=a) for a, _ in pairs_e],
            sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
            lam=[AnchorMapEntry(model_comp="k_" + c, target_comps=[c]) for c in ("cu", "cf", "ch")],
            pi=_identity_port_maps(p_decl),
        )
        cand_exp = CandidateAccountIR(
            candidate_id=f"cand_{name}",
            question_handle=q_exp.question_id,
            model_org=e_exp,
            transport=t_exp,
            active_gamma=["k_cu", "k_cf", "k_ch"],
            subnetwork_background=[],
            assembly_background=[],
            boundary_ans_ports_e=[],
            author_boundary_tag="inside_beta",
            cfs_semantics_mode="strengthened_v1",
        )
        v_exp = check_account(
            validate_static_and_algebra(d_exp),
            validate_static_and_algebra(e_exp),
            q_exp,
            cand_exp,
            cfs_semantics_mode="strengthened_v1",
        )
        assert v_exp.status == "certified", f"{name} unexpectedly failed: {v_exp.details_json}"


def test_m4_dtouch_still_refutes_j1_whole_codomain_restaters() -> None:
    """Audit 07 j1 whole-codomain restaters (unpadded and padded) remain refuted NC-2b."""
    sort_01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    for name, padded in [("free_restater_unpadded", False), ("free_restater_padded", True)]:
        ports_j1 = ["y", "d"] if padded else ["y"]
        p_decls = [PortDecl(port_id=p, sort=sort_01) for p in ports_j1]
        rep_rows: list[tuple[int, ...]] = [(1, 0), (1, 1)] if padded else [(1,)]

        def _org_j1(org_id: str, prefix: str) -> OrganizationIR:
            return OrganizationIR(
                org_id=org_id,
                ports=p_decls,
                components=[CompDecl(comp_id=prefix + "ky", footprint=ports_j1)],
                edits=[
                    EditDecl(edit_id="1", edit_tag=EditIdentityTag(kind="identity"), repl=[]),
                    EditDecl(
                        edit_id="rep_k",
                        edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                        repl=[prefix + "ky"],
                    ),
                ],
                identity_edit="1",
                compose_table=[],
                boundaries=["b0"],
                relations=[
                    RelationEntry(comp_id=prefix + "ky", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                    RelationEntry(comp_id=prefix + "ky", edit_id="rep_k", boundary_id="b0", spec=_ext_ints(rep_rows)),
                ],
            )

        d_j1 = _org_j1(f"D_{name}", "")
        e_j1 = _org_j1(f"E_{name}", "k_")
        pairs_j1 = [("1", "b0"), ("rep_k", "b0")]
        q_j1 = QuestionIR(
            question_id=f"q_{name}",
            org_handle=d_j1.org_id,
            baseline_boundary="b0",
            contract_pairs=pairs_j1,
            scope_exclusions=[],
            query=QProd(kind="production", target_ports=["y"], partition_map=None),
            obligations_O=["explain_answer"],
            contract_provenance="declared",
            inferred_respect="production",
            cfs_semantics_mode="strengthened_v1",
        )
        t_j1 = TransportIR(
            transport_id=f"t_{name}",
            src_org_id=d_j1.org_id,
            dst_org_id=e_j1.org_id,
            tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="rep_k", dst_edit="rep_k")],
            sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
            lam=[AnchorMapEntry(model_comp="k_ky", target_comps=["ky"])],
            pi=_identity_port_maps(p_decls),
        )
        cand_j1 = CandidateAccountIR(
            candidate_id=f"cand_{name}",
            question_handle=q_j1.question_id,
            model_org=e_j1,
            transport=t_j1,
            active_gamma=["k_ky"],
            subnetwork_background=[],
            assembly_background=[],
            boundary_ans_ports_e=[],
            author_boundary_tag="inside_beta",
            cfs_semantics_mode="strengthened_v1",
        )
        v_j1 = check_account(
            validate_static_and_algebra(d_j1),
            validate_static_and_algebra(e_j1),
            q_j1,
            cand_j1,
            cfs_semantics_mode="strengthened_v1",
        )
        assert v_j1.status == "refuted"
        assert isinstance(v_j1.counterexample, NonCircularityDefect)
        assert v_j1.counterexample.failed_clause == "NC-2b"


def test_m4_exp6_stated_p5_certifies_in_both_modes() -> None:
    """Audit 07 Exp6 (6a stated P5 with assembly_background) certifies in strengthened_v1 and strict_baseline."""
    ports_p5 = [
        PortDecl(port_id=pid, sort=BoolSort(kind="bool"))
        for pid in ("x_nec", "a_det", "alt", "src", "rsn", "free_f", "consistent")
    ]
    eb_sx = ExprBuilder()
    eb_sx.and_(eb_sx.var("x_nec"), eb_sx.iff(eb_sx.var("a_det"), eb_sx.var("x_nec")))
    eb_nn = ExprBuilder()
    eb_nn.iff(eb_nn.var("alt"), eb_nn.not_(eb_nn.var("a_det")))

    comp_specs = [
        ("spec_X", ["x_nec", "a_det"]),
        ("node_n", ["a_det", "alt"]),
        ("spec_Y", ["alt", "src", "rsn", "free_f"]),
        ("verdict", ["a_det", "free_f", "consistent"]),
    ]
    edit_specs = [
        ("T2_inject_chance", "node_n"),
        ("T5_rewire_cause", "spec_X"),
        ("T6_restrict_F", "spec_Y"),
    ]

    def _org_p5(org_id: str, prefix: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=org_id,
            ports=ports_p5,
            components=[CompDecl(comp_id=prefix + cid, footprint=fp) for cid, fp in comp_specs],
            edits=[EditDecl(edit_id="id", edit_tag=EditIdentityTag(kind="identity"), repl=[])]
            + [
                EditDecl(
                    edit_id=eid, edit_tag=EditRelationReplaceTag(kind="rel_replace"), repl=[prefix + tgt]
                )
                for eid, tgt in edit_specs
            ],
            identity_edit="id",
            compose_table=[],
            boundaries=["b0"],
            relations=[
                RelationEntry(
                    comp_id=prefix + "spec_X",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_sx.build()),
                ),
                RelationEntry(
                    comp_id=prefix + "node_n",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_nn.build()),
                ),
                RelationEntry(
                    comp_id=prefix + "spec_Y",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_iff_dag("free_f", "alt")),
                ),
                RelationEntry(
                    comp_id=prefix + "verdict",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_iff_dag("consistent", "free_f")),
                ),
                RelationEntry(
                    comp_id=prefix + "node_n",
                    edit_id="T2_inject_chance",
                    boundary_id="b0",
                    spec=FullRel(kind="full_rel"),
                ),
                RelationEntry(
                    comp_id=prefix + "spec_X",
                    edit_id="T5_rewire_cause",
                    boundary_id="b0",
                    spec=FullRel(kind="full_rel"),
                ),
                RelationEntry(
                    comp_id=prefix + "spec_Y",
                    edit_id="T6_restrict_F",
                    boundary_id="b0",
                    spec=FullRel(kind="full_rel"),
                ),
            ],
        )

    d_p5 = _org_p5("D_P5_stated", "")
    e_p5 = _org_p5("E_P5_stated", "k_")
    co_d = validate_static_and_algebra(d_p5)
    co_e = validate_static_and_algebra(e_p5)
    edit_ids = ["id"] + [eid for eid, _ in edit_specs]
    pairs_p5 = [(eid, "b0") for eid in edit_ids]
    transport = TransportIR(
        transport_id="t_P5_stated",
        src_org_id=d_p5.org_id,
        dst_org_id=e_p5.org_id,
        tau=[EditMapEntry(src_edit=eid, dst_edit=eid) for eid in edit_ids],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k_" + cid, target_comps=[cid]) for cid, _ in comp_specs],
        pi=_identity_port_maps(ports_p5),
    )

    for mode in ("strengthened_v1", "strict_baseline"):
        q_p5 = QuestionIR(
            question_id=f"q_P5_{mode}",
            org_handle=d_p5.org_id,
            baseline_boundary="b0",
            contract_pairs=pairs_p5,
            scope_exclusions=[],
            query=QProd(kind="production", target_ports=["consistent"], partition_map=None),
            obligations_O=[],
            contract_provenance="declared",
            inferred_respect="production",
            cfs_semantics_mode=mode,
        )
        cand_p5 = CandidateAccountIR(
            candidate_id=f"cand_P5_{mode}",
            question_handle=q_p5.question_id,
            model_org=e_p5,
            transport=transport,
            active_gamma=["k_spec_X", "k_spec_Y"],
            subnetwork_background=[],
            assembly_background=["k_node_n", "k_verdict"],
            boundary_ans_ports_e=[],
            author_boundary_tag="inside_beta",
            cfs_semantics_mode=mode,
        )
        v_p5 = check_account(co_d, co_e, q_p5, cand_p5, cfs_semantics_mode=mode)
        assert v_p5.status == "certified", f"{mode} P5 failed: {v_p5.details_json}"


# ---------------------------------------------------------------------------
# Milestone 5 (Change 4): SymbolicParamSort, QConsistent+MUS, QAttribute, fairness_criterion
# ---------------------------------------------------------------------------


def test_m5_symbolic_param_sort_validation_and_compilation() -> None:
    """SymbolicParamSort validates bounded integer values and compiles on both finite and Z3 paths."""
    sym_small = SymbolicParamSort(kind="symbolic_param", param_name="alpha", domain_card_bound=4)
    sym_large = SymbolicParamSort(kind="symbolic_param", param_name="k_width", domain_card_bound=32)

    for ok_v in (0, 3):
        validate_ground_val_against_sort(GroundInt(kind="int", value=ok_v), sym_small, port_id="a")
    for bad_v in (-1, 4):
        with pytest.raises(FragmentViolationError):
            validate_ground_val_against_sort(
                GroundInt(kind="int", value=bad_v), sym_small, port_id="a"
            )
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(
            GroundBool(kind="bool", value=True), sym_small, port_id="a"
        )
    with pytest.raises(ValidationError):
        SymbolicParamSort(kind="symbolic_param", param_name="bad_lo", domain_card_bound=1)
    with pytest.raises(ValidationError):
        SymbolicParamSort(kind="symbolic_param", param_name="bad_hi", domain_card_bound=65)

    def _build_sym_pair(sort_p: SymbolicParamSort, tag: str):
        ports = [
            PortDecl(port_id="x", sort=sort_p),
            PortDecl(port_id="m", sort=sort_p),
            PortDecl(port_id="y", sort=sort_p),
        ]
        if sort_p.domain_card_bound <= 16:
            spec_id = ExtRel(
                kind="ext_rel",
                rows=[[int_val(v), int_val(v)] for v in range(sort_p.domain_card_bound)],
            )
            spec_fix = ExtRel(
                kind="ext_rel",
                rows=[[int_val(v), int_val(1)] for v in range(sort_p.domain_card_bound)],
            )
            spec_out = ExtRel(
                kind="ext_rel",
                rows=[[int_val(v), int_val(v)] for v in range(sort_p.domain_card_bound)],
            )
        else:
            eb_eq = ExprBuilder()
            eb_eq.eq(eb_eq.var("m"), eb_eq.var("x"))
            eb_shift = ExprBuilder()
            eb_shift.eq(eb_shift.var("m"), eb_shift.int_const(1))
            eb_out = ExprBuilder()
            eb_out.eq(eb_out.var("y"), eb_out.var("m"))
            spec_id = SymFiniteRel(kind="sym_finite_rel", expr=eb_eq.build())
            spec_fix = SymFiniteRel(kind="sym_finite_rel", expr=eb_shift.build())
            spec_out = SymFiniteRel(kind="sym_finite_rel", expr=eb_out.build())

        def _mk_org(oid: str, pref: str) -> OrganizationIR:
            return OrganizationIR(
                org_id=oid,
                ports=ports,
                components=[
                    CompDecl(comp_id=pref + "c_in", footprint=["x"]),
                    CompDecl(comp_id=pref + "c_mid", footprint=["x", "m"]),
                    CompDecl(comp_id=pref + "c_map", footprint=["m", "y"]),
                ],
                boundaries=["b0"],
                identity_edit="id",
                edits=[
                    EditDecl(edit_id="id", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                    EditDecl(
                        edit_id="T_fix",
                        repl=[pref + "c_mid"],
                        edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                    ),
                ],
                compose_table=[],
                relations=[
                    RelationEntry(
                        comp_id=pref + "c_in",
                        edit_id="id",
                        boundary_id="b0",
                        spec=FullRel(kind="full_rel"),
                    ),
                    RelationEntry(
                        comp_id=pref + "c_mid",
                        edit_id="id",
                        boundary_id="b0",
                        spec=spec_id,
                    ),
                    RelationEntry(
                        comp_id=pref + "c_map",
                        edit_id="id",
                        boundary_id="b0",
                        spec=spec_out,
                    ),
                    RelationEntry(
                        comp_id=pref + "c_mid",
                        edit_id="T_fix",
                        boundary_id="b0",
                        spec=spec_fix,
                    ),
                ],
            )

        d_org = _mk_org(f"D_sym_{tag}", "")
        e_org = _mk_org(f"E_sym_{tag}", "k_")
        tr = TransportIR(
            transport_id=f"tr_sym_{tag}",
            src_org_id=d_org.org_id,
            dst_org_id=e_org.org_id,
            tau=[
                EditMapEntry(src_edit="id", dst_edit="id"),
                EditMapEntry(src_edit="T_fix", dst_edit="T_fix"),
            ],
            sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
            lam=[
                AnchorMapEntry(model_comp="k_c_in", target_comps=["c_in"]),
                AnchorMapEntry(model_comp="k_c_mid", target_comps=["c_mid"]),
                AnchorMapEntry(model_comp="k_c_map", target_comps=["c_map"]),
            ],
            pi=_identity_port_maps(ports),
        )
        q = QuestionIR(
            question_id=f"q_sym_{tag}",
            org_handle=d_org.org_id,
            baseline_boundary="b0",
            contract_pairs=[("id", "b0"), ("T_fix", "b0")],
            scope_exclusions=[],
            query=QProd(kind="production", target_ports=["y"], partition_map=None),
            obligations_O=[],
            contract_provenance="declared",
            inferred_respect="production",
            cfs_semantics_mode="strengthened_v1",
        )
        cand = CandidateAccountIR(
            candidate_id=f"cand_sym_{tag}",
            question_handle=q.question_id,
            model_org=e_org,
            transport=tr,
            active_gamma=["k_c_mid", "k_c_map"],
            subnetwork_background=[],
            assembly_background=["k_c_in"],
            boundary_ans_ports_e=[],
            author_boundary_tag="inside_beta",
            cfs_semantics_mode="strengthened_v1",
        )
        co_d = validate_static_and_algebra(d_org)
        co_e = validate_static_and_algebra(e_org)
        return co_d, co_e, q, cand

    # Finite path (bound <= 16)
    co_ds, co_es, qs, cs = _build_sym_pair(sym_small, "small")
    assert can_use_finite_single_org(co_ds, KernelResourceCaps()) is True
    assert check_account(co_ds, co_es, qs, cs, cfs_semantics_mode="strengthened_v1").status == "certified"

    # Z3 path (bound > 16)
    co_dl, co_el, ql, cl = _build_sym_pair(sym_large, "large")
    assert can_use_finite_single_org(co_dl, KernelResourceCaps()) is False
    assert check_account(co_dl, co_el, ql, cl, cfs_semantics_mode="strengthened_v1").status == "certified"

    # QF_LRA must reject SymbolicParamSort
    eb_x = ExprBuilder()
    eb_x.ge(eb_x.var("x"), eb_x.int_const(0))
    bad_lra_org = OrganizationIR(
        org_id="D_sym_bad_lra",
        ports=[PortDecl(port_id="x", sort=sym_small)],
        components=[CompDecl(comp_id="c", footprint=["x"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[EditDecl(edit_id="id", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="c",
                edit_id="id",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=eb_x.build()),
            )
        ],
    )
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(bad_lra_org)


def test_m5_q3_native_qconsistent_and_minimal_unsat_core() -> None:
    """Q3 with QConsistent returns SAT on compatibilism and UNSAT with exact MUS ['causal_C', 'freedom_Y']."""
    ports_q3 = [
        PortDecl(
            port_id="y_cond",
            sort=EnumSort(kind="enum", symbols=["leeway", "sourcehood"]),
        ),
        PortDecl(port_id="x_settles", sort=BoolSort(kind="bool")),
        PortDecl(port_id="free_ok", sort=BoolSort(kind="bool")),
    ]

    # causal_C baseline: not x_settles (open future compatibilist)
    eb_c_open = ExprBuilder()
    eb_c_open.eq(eb_c_open.var("x_settles"), eb_c_open.bool_const(False))
    # causal_C deterministic replacement: x_settles == True
    eb_c_det = ExprBuilder()
    eb_c_det.eq(eb_c_det.var("x_settles"), eb_c_det.bool_const(True))
    # freedom_Y: (y_cond == "leeway" => not x_settles) and free_ok
    eb_f_law = ExprBuilder()
    is_leeway = eb_f_law.eq(eb_f_law.var("y_cond"), eb_f_law.enum_const("leeway"))
    eb_f_law.and_(
        eb_f_law.implies(is_leeway, eb_f_law.not_(eb_f_law.var("x_settles"))),
        eb_f_law.var("free_ok"),
    )
    # y_cond = "leeway" / "sourcehood"
    eb_y_lee = ExprBuilder()
    eb_y_lee.eq(eb_y_lee.var("y_cond"), eb_y_lee.enum_const("leeway"))
    eb_y_src = ExprBuilder()
    eb_y_src.eq(eb_y_src.var("y_cond"), eb_y_lee.enum_const("sourcehood") if False else eb_y_src.enum_const("sourcehood"))

    def _build_q3_org(oid: str, pref: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=oid,
            ports=ports_q3,
            components=[
                CompDecl(comp_id=pref + "ycond_in", footprint=["y_cond"]),
                CompDecl(comp_id=pref + "causal_C", footprint=["x_settles"]),
                CompDecl(comp_id=pref + "freedom_Y", footprint=["y_cond", "x_settles", "free_ok"]),
                CompDecl(comp_id=pref + "volition_d", footprint=["y_cond", "free_ok"]),
            ],
            boundaries=["b0"],
            identity_edit="id",
            edits=[
                EditDecl(edit_id="id", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(
                    edit_id="T_compat_det",
                    repl=[pref + "ycond_in", pref + "causal_C"],
                    edit_tag=EditCompositeTag(
                        kind="composite",
                        sub_tags=[
                            EditPortSetTag(
                                kind="port_set",
                                port_id="y_cond",
                                assigned_comp_id=pref + "ycond_in",
                                target_values=[GroundEnum(kind="enum", value="sourcehood")],
                            ),
                            EditRelationReplaceTag(kind="rel_replace"),
                        ],
                    ),
                ),
                EditDecl(
                    edit_id="T_det_leeway",
                    repl=[pref + "ycond_in", pref + "causal_C"],
                    edit_tag=EditCompositeTag(
                        kind="composite",
                        sub_tags=[
                            EditPortSetTag(
                                kind="port_set",
                                port_id="y_cond",
                                assigned_comp_id=pref + "ycond_in",
                                target_values=[GroundEnum(kind="enum", value="leeway")],
                            ),
                            EditRelationReplaceTag(kind="rel_replace"),
                        ],
                    ),
                ),
            ],
            compose_table=[],
            relations=[
                RelationEntry(
                    comp_id=pref + "ycond_in",
                    edit_id="id",
                    boundary_id="b0",
                    spec=FullRel(kind="full_rel"),
                ),
                RelationEntry(
                    comp_id=pref + "causal_C",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_c_open.build()),
                ),
                RelationEntry(
                    comp_id=pref + "freedom_Y",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_f_law.build()),
                ),
                RelationEntry(
                    comp_id=pref + "volition_d",
                    edit_id="id",
                    boundary_id="b0",
                    spec=FullRel(kind="full_rel"),
                ),
                RelationEntry(
                    comp_id=pref + "ycond_in",
                    edit_id="T_compat_det",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_y_src.build()),
                ),
                RelationEntry(
                    comp_id=pref + "causal_C",
                    edit_id="T_compat_det",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_c_det.build()),
                ),
                RelationEntry(
                    comp_id=pref + "ycond_in",
                    edit_id="T_det_leeway",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_y_lee.build()),
                ),
                RelationEntry(
                    comp_id=pref + "causal_C",
                    edit_id="T_det_leeway",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_c_det.build()),
                ),
            ],
        )

    d_q3 = _build_q3_org("D_Q3_consistent", "")
    e_q3 = _build_q3_org("E_Q3_consistent", "k_")
    co_d = validate_static_and_algebra(d_q3)
    co_e = validate_static_and_algebra(e_q3)

    # Minimal UNSAT core checks: SAT under baseline & T_compat_det, UNSAT under T_det_leeway shrinking volition_d.
    assert extract_minimal_unsat_core(co_d, "id", "b0", ["causal_C", "freedom_Y", "volition_d"]) == []
    assert (
        extract_minimal_unsat_core(
            co_d, "T_compat_det", "b0", ["causal_C", "freedom_Y", "volition_d"]
        )
        == []
    )
    mus = extract_minimal_unsat_core(
        co_d, "T_det_leeway", "b0", ["causal_C", "freedom_Y", "volition_d"]
    )
    assert mus == ["causal_C", "freedom_Y"], f"Unexpected minimal unsat core: {mus}"

    query_q3 = QConsistent(kind="consistency", axiom_comps=["causal_C", "freedom_Y", "volition_d"])
    pairs_q3 = [("id", "b0"), ("T_compat_det", "b0"), ("T_det_leeway", "b0")]
    respect_kind, _ = infer_respect(query_q3, co_d, pairs_q3)
    assert respect_kind == "consistency"

    q_q3 = QuestionIR(
        question_id="q_Q3_native",
        org_handle=d_q3.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs_q3,
        scope_exclusions=[],
        query=query_q3,
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="consistency",
        cfs_semantics_mode="strengthened_v1",
    )
    tr_genuine = TransportIR(
        transport_id="tr_q3_genuine",
        src_org_id=d_q3.org_id,
        dst_org_id=e_q3.org_id,
        tau=[EditMapEntry(src_edit=e_id, dst_edit=e_id) for e_id, _ in pairs_q3],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_" + c, target_comps=[c])
            for c in ("ycond_in", "causal_C", "freedom_Y", "volition_d")
        ],
        pi=_identity_port_maps(ports_q3),
    )
    cand_genuine = CandidateAccountIR(
        candidate_id="cand_q3_genuine",
        question_handle=q_q3.question_id,
        model_org=e_q3,
        transport=tr_genuine,
        active_gamma=["k_causal_C", "k_freedom_Y", "k_volition_d"],
        subnetwork_background=[],
        assembly_background=["k_ycond_in"],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_gen = check_account(
        co_d, co_e, q_q3, cand_genuine, cfs_semantics_mode="strengthened_v1", enforce_respect=True
    )
    assert v_gen.status == "certified", f"Q3 check_account failed: {v_gen.details_json}"
    det_gen = json.loads(v_gen.details_json)
    assert det_gen["unsat_cores"] == {"T_det_leeway,b0": ["causal_C", "freedom_Y"]}

    # 1-component circular restater anchoring all axioms via EditRelationReplaceTag -> NC-2b refutation.
    eb_unsat = ExprBuilder()
    eb_unsat.and_(eb_unsat.var("free_ok"), eb_unsat.not_(eb_unsat.var("free_ok")))
    eb_sat = ExprBuilder()
    eb_sat.eq(eb_sat.var("free_ok"), eb_sat.bool_const(True))
    e_rest = OrganizationIR(
        org_id="E_Q3_restater",
        ports=ports_q3,
        components=[CompDecl(comp_id="ans_restater", footprint=["y_cond", "x_settles", "free_ok"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[
            EditDecl(edit_id="id", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="T_compat_det",
                repl=["ans_restater"],
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
            ),
            EditDecl(
                edit_id="T_det_leeway",
                repl=["ans_restater"],
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="ans_restater",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_sat.build()),
            ),
            RelationEntry(
                comp_id="ans_restater",
                edit_id="T_compat_det",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_sat.build()),
            ),
            RelationEntry(
                comp_id="ans_restater",
                edit_id="T_det_leeway",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_unsat.build()),
            ),
        ],
    )
    co_er = validate_static_and_algebra(e_rest)
    tr_rest = TransportIR(
        transport_id="tr_q3_restater",
        src_org_id=d_q3.org_id,
        dst_org_id=e_rest.org_id,
        tau=[EditMapEntry(src_edit=e_id, dst_edit=e_id) for e_id, _ in pairs_q3],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="ans_restater", target_comps=["causal_C", "freedom_Y", "volition_d"])],
        pi=_identity_port_maps(ports_q3),
    )
    cand_rest = CandidateAccountIR(
        candidate_id="cand_q3_restater",
        question_handle=q_q3.question_id,
        model_org=e_rest,
        transport=tr_rest,
        active_gamma=["ans_restater"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_rest = eval_noncircular(co_d, co_er, q_q3, cand_rest, cfs_semantics_mode="strengthened_v1")
    assert v_rest.status == "refuted"
    assert isinstance(v_rest.counterexample, NonCircularityDefect)
    assert v_rest.counterexample.failed_clause == "NC-2b"


def test_m5_q1_native_qattribute_symbolic_param_and_fairness_exclusion() -> None:
    """Q1 with QAttribute, SymbolicParamSort, and ScopeExclusion(reason_kind='fairness_criterion')."""
    ports_q1 = [
        PortDecl(port_id="sys", sort=EnumSort(kind="enum", symbols=["A", "B"])),
        PortDecl(port_id="data", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
        PortDecl(
            port_id="obj",
            sort=SymbolicParamSort(
                kind="symbolic_param", param_name="objective_regime", domain_card_bound=4
            ),
        ),
        PortDecl(port_id="perf", sort=IntRangeSort(kind="int_range", lo=0, hi=4)),
        PortDecl(port_id="works", sort=BoolSort(kind="bool")),
    ]
    # data_src: (sys == "A" => data == 1) and (sys == "B" => data == 0)
    eb_ds = ExprBuilder()
    eb_ds.and_(
        eb_ds.implies(eb_ds.eq(eb_ds.var("sys"), eb_ds.enum_const("A")), eb_ds.eq(eb_ds.var("data"), eb_ds.int_const(1))),
        eb_ds.implies(eb_ds.eq(eb_ds.var("sys"), eb_ds.enum_const("B")), eb_ds.eq(eb_ds.var("data"), eb_ds.int_const(0))),
    )
    # optimizer baseline: perf == data + obj
    eb_opt_base = ExprBuilder()
    eb_opt_base.eq(eb_opt_base.var("perf"), eb_opt_base.add(eb_opt_base.var("data"), eb_opt_base.var("obj")))
    # optimizer ceiling edit: perf == 0
    eb_opt_ceil = ExprBuilder()
    eb_opt_ceil.eq(eb_opt_ceil.var("perf"), eb_opt_ceil.int_const(0))
    # data_src tweak that keeps works in {False, True} unchanged: data == 1
    eb_ds_tweak = ExprBuilder()
    eb_ds_tweak.eq(eb_ds_tweak.var("data"), eb_ds_tweak.int_const(1))
    # works_def: works iff perf >= 2
    eb_wk = ExprBuilder()
    eb_wk.iff(eb_wk.var("works"), eb_wk.ge(eb_wk.var("perf"), eb_wk.int_const(2)))

    def _build_q1_org(oid: str, pref: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=oid,
            ports=ports_q1,
            components=[
                CompDecl(comp_id=pref + "sys_in", footprint=["sys"]),
                CompDecl(comp_id=pref + "data_src", footprint=["sys", "data"]),
                CompDecl(comp_id=pref + "optimizer", footprint=["obj", "data", "perf"]),
                CompDecl(comp_id=pref + "works_def", footprint=["perf", "works"]),
            ],
            boundaries=["b0"],
            identity_edit="id",
            edits=[
                EditDecl(edit_id="id", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(
                    edit_id="T_ceiling",
                    repl=[pref + "optimizer"],
                    edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                ),
                EditDecl(
                    edit_id="T_data_noeffect",
                    repl=[pref + "data_src"],
                    edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                ),
                EditDecl(
                    edit_id="T_excluded_unfair",
                    repl=[pref + "optimizer"],
                    edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                ),
            ],
            compose_table=[],
            relations=[
                RelationEntry(
                    comp_id=pref + "sys_in",
                    edit_id="id",
                    boundary_id="b0",
                    spec=FullRel(kind="full_rel"),
                ),
                RelationEntry(
                    comp_id=pref + "data_src",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_ds.build()),
                ),
                RelationEntry(
                    comp_id=pref + "optimizer",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_opt_base.build()),
                ),
                RelationEntry(
                    comp_id=pref + "works_def",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_wk.build()),
                ),
                RelationEntry(
                    comp_id=pref + "optimizer",
                    edit_id="T_ceiling",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_opt_ceil.build()),
                ),
                RelationEntry(
                    comp_id=pref + "data_src",
                    edit_id="T_data_noeffect",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_ds_tweak.build()),
                ),
                RelationEntry(
                    comp_id=pref + "optimizer",
                    edit_id="T_excluded_unfair",
                    boundary_id="b0",
                    spec=FullRel(kind="full_rel"),
                ),
            ],
        )

    d_q1 = _build_q1_org("D_Q1_attr", "")
    e_q1 = _build_q1_org("E_Q1_attr", "k_")
    co_d = validate_static_and_algebra(d_q1)
    co_e = validate_static_and_algebra(e_q1)

    query_q1 = QAttribute(
        kind="attribution",
        candidate_comps=["optimizer", "data_src"],
        outcome_ports=["works"],
    )
    pairs_q1 = [("id", "b0"), ("T_ceiling", "b0"), ("T_data_noeffect", "b0")]
    respect_q1, _ = infer_respect(query_q1, co_d, pairs_q1)
    assert respect_q1 == "attribution"

    q_q1 = QuestionIR(
        question_id="q_Q1_native",
        org_handle=d_q1.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs_q1,
        scope_exclusions=[
            ScopeExclusion(
                edit_id="T_excluded_unfair",
                reason_kind="fairness_criterion",
                rationale="Symmetry protocol excludes one-factor mix restarts.",
            )
        ],
        query=query_q1,
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="attribution",
        cfs_semantics_mode="strengthened_v1",
    )
    tr_q1 = TransportIR(
        transport_id="tr_q1_attr",
        src_org_id=d_q1.org_id,
        dst_org_id=e_q1.org_id,
        tau=[EditMapEntry(src_edit=e_id, dst_edit=e_id) for e_id, _ in pairs_q1],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_" + c, target_comps=[c])
            for c in ("sys_in", "data_src", "optimizer", "works_def")
        ],
        pi=_identity_port_maps(ports_q1),
    )
    cand_q1 = CandidateAccountIR(
        candidate_id="cand_q1_attr",
        question_handle=q_q1.question_id,
        model_org=e_q1,
        transport=tr_q1,
        active_gamma=["k_optimizer", "k_data_src", "k_works_def"],
        subnetwork_background=["k_sys_in"],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_q1 = check_account(
        co_d, co_e, q_q1, cand_q1, cfs_semantics_mode="strengthened_v1", enforce_respect=True
    )
    assert v_q1.status == "certified", f"Q1 QAttribute failed: {v_q1.details_json}"
    det_q1 = json.loads(v_q1.details_json)
    assert det_q1["attributed_components"] == ["optimizer"]

    # Misattributing candidate routing tau(T_ceiling) to k_data_src instead of k_optimizer -> refuted.
    tr_misattr = TransportIR(
        transport_id="tr_q1_misattr",
        src_org_id=d_q1.org_id,
        dst_org_id=e_q1.org_id,
        tau=[
            EditMapEntry(src_edit="id", dst_edit="id"),
            EditMapEntry(src_edit="T_ceiling", dst_edit="T_data_noeffect"),
            EditMapEntry(src_edit="T_data_noeffect", dst_edit="T_data_noeffect"),
        ],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=tr_q1.lam,
        pi=tr_q1.pi,
    )
    cand_misattr = CandidateAccountIR(
        candidate_id="cand_q1_misattr",
        question_handle=q_q1.question_id,
        model_org=e_q1,
        transport=tr_misattr,
        active_gamma=["k_optimizer", "k_data_src", "k_works_def"],
        subnetwork_background=["k_sys_in"],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_mis = check_query_fidelity(co_d, co_e, q_q1, cand_misattr, cfs_semantics_mode="strengthened_v1")
    assert v_mis.status == "refuted"
    v_mis_acc = check_account(co_d, co_e, q_q1, cand_misattr, cfs_semantics_mode="strengthened_v1")
    assert v_mis_acc.status == "refuted"

    # Swapped anchor candidate preserving outcome tables -> check_query_fidelity catches misattribution.
    tr_swapped = TransportIR(
        transport_id="tr_q1_swapped_lam",
        src_org_id=d_q1.org_id,
        dst_org_id=e_q1.org_id,
        tau=tr_q1.tau,
        sigma=tr_q1.sigma,
        lam=[
            AnchorMapEntry(model_comp="k_sys_in", target_comps=["sys_in"]),
            AnchorMapEntry(model_comp="k_data_src", target_comps=["optimizer"]),
            AnchorMapEntry(model_comp="k_optimizer", target_comps=["data_src"]),
            AnchorMapEntry(model_comp="k_works_def", target_comps=["works_def"]),
        ],
        pi=tr_q1.pi,
    )
    cand_swapped = CandidateAccountIR(
        candidate_id="cand_q1_swapped",
        question_handle=q_q1.question_id,
        model_org=e_q1,
        transport=tr_swapped,
        active_gamma=["k_optimizer", "k_data_src", "k_works_def"],
        subnetwork_background=["k_sys_in"],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_sw = check_query_fidelity(co_d, co_e, q_q1, cand_swapped, cfs_semantics_mode="strengthened_v1")
    assert v_sw.status == "refuted"
    assert v_sw.counterexample is not None
    assert v_sw.counterexample.psi_z1 == "attributed=['optimizer']"
    assert v_sw.counterexample.psi_z2 == "attributed=['data_src']"


# ---------------------------------------------------------------------------
# Milestone 6: End-to-End Integration Lifecycle Test
# ---------------------------------------------------------------------------


def test_m6_end_to_end_llm_formalisation_lifecycle() -> None:
    """E2E lifecycle: partial draft (unsettled) -> completed + auto-routed + D-touch (certified) -> seeded pathologies (refuted)."""
    ports_e2e = [
        PortDecl(port_id="z", sort=BoolSort(kind="bool")),
        PortDecl(port_id="data", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
        PortDecl(
            port_id="theta",
            sort=SymbolicParamSort(kind="symbolic_param", param_name="lr_tier", domain_card_bound=4),
        ),
        PortDecl(port_id="m", sort=IntRangeSort(kind="int_range", lo=0, hi=4)),
        PortDecl(port_id="kx", sort=IntRangeSort(kind="int_range", lo=0, hi=4)),
        PortDecl(port_id="works", sort=BoolSort(kind="bool")),
    ]

    eb_z1 = ExprBuilder()
    eb_z1.eq(eb_z1.var("z"), eb_z1.bool_const(True))
    eb_ds = ExprBuilder()
    eb_ds.and_(
        eb_ds.implies(eb_ds.var("z"), eb_ds.eq(eb_ds.var("data"), eb_ds.int_const(1))),
        eb_ds.implies(eb_ds.not_(eb_ds.var("z")), eb_ds.eq(eb_ds.var("data"), eb_ds.int_const(0))),
    )
    eb_mx = ExprBuilder()
    eb_mx.and_(
        eb_mx.implies(
            eb_mx.var("z"),
            eb_mx.eq(eb_mx.var("m"), eb_mx.add(eb_mx.var("data"), eb_mx.var("theta"))),
        ),
        eb_mx.implies(eb_mx.not_(eb_mx.var("z")), eb_mx.eq(eb_mx.var("m"), eb_mx.var("theta"))),
    )
    eb_mx_over = ExprBuilder()
    eb_mx_over.eq(eb_mx_over.var("m"), eb_mx_over.int_const(0))
    eb_down = ExprBuilder()
    eb_down.eq(eb_down.var("kx"), eb_down.var("m"))
    eb_read = ExprBuilder()
    eb_read.iff(eb_read.var("works"), eb_read.ge(eb_read.var("kx"), eb_read.int_const(3)))

    def _build_lifecycle_org(oid: str, pref: str, *, partial: bool, extra_bg_couple: bool = False) -> OrganizationIR:
        comps = [
            CompDecl(comp_id=pref + "z_in", footprint=["z"]),
            CompDecl(comp_id=pref + "data_src", footprint=["z", "data"]),
            CompDecl(comp_id=pref + "method_X", footprint=["z", "theta", "data", "m"]),
            CompDecl(comp_id=pref + "downstream", footprint=["m", "kx"]),
            CompDecl(comp_id=pref + "readout", footprint=["kx", "works"]),
        ]
        if extra_bg_couple:
            comps.append(CompDecl(comp_id=pref + "bg_couple", footprint=["data", "theta"]))
        mx_base_spec = (
            UnstatedRel(kind="unstated_rel", reason="unformalised_internal_chain_rule")
            if partial
            else SymFiniteRel(kind="sym_finite_rel", expr=eb_mx.build())
        )
        rels = [
            RelationEntry(comp_id=pref + "z_in", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id=pref + "data_src",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_ds.build()),
            ),
            RelationEntry(comp_id=pref + "method_X", edit_id="id", boundary_id="b0", spec=mx_base_spec),
            RelationEntry(
                comp_id=pref + "downstream",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_down.build()),
            ),
            RelationEntry(
                comp_id=pref + "readout",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_read.build()),
            ),
            RelationEntry(
                comp_id=pref + "z_in",
                edit_id="do_z1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_z1.build()),
            ),
            RelationEntry(
                comp_id=pref + "method_X",
                edit_id="T_method_override",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_mx_over.build()),
            ),
            RelationEntry(
                comp_id=pref + "method_X",
                edit_id="T_excluded_unfair",
                boundary_id="b0",
                spec=FullRel(kind="full_rel"),
            ),
        ]
        if extra_bg_couple:
            eb_bg = ExprBuilder()
            eb_bg.eq(eb_bg.var("data"), eb_bg.var("theta"))
            rels.append(
                RelationEntry(
                    comp_id=pref + "bg_couple",
                    edit_id="id",
                    boundary_id="b0",
                    spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_bg.build()),
                )
            )
        return OrganizationIR(
            org_id=oid,
            ports=ports_e2e,
            components=comps,
            boundaries=["b0"],
            identity_edit="id",
            edits=[
                EditDecl(edit_id="id", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(
                    edit_id="do_z1",
                    repl=[pref + "z_in"],
                    edit_tag=EditPortSetTag(
                        kind="port_set",
                        port_id="z",
                        assigned_comp_id=pref + "z_in",
                        target_values=[GroundBool(kind="bool", value=True)],
                    ),
                ),
                EditDecl(
                    edit_id="T_method_override",
                    repl=[pref + "method_X"],
                    edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                ),
                EditDecl(edit_id="T_noop_sensitivity", repl=[], edit_tag=EditNoOpTag(kind="no_op")),
                EditDecl(
                    edit_id="T_excluded_unfair",
                    repl=[pref + "method_X"],
                    edit_tag=EditRelationReplaceTag(kind="rel_replace"),
                ),
            ],
            compose_table=[],
            relations=rels,
        )

    pairs_e2e = [("id", "b0"), ("do_z1", "b0"), ("T_method_override", "b0"), ("T_noop_sensitivity", "b0")]

    # Stage 1: Partial draft with UnstatedRel -> status="unsettled" (never false-refuted).
    d_draft = _build_lifecycle_org("D_e2e_draft", "", partial=True)
    e_draft = _build_lifecycle_org("E_e2e_draft", "k_", partial=True)
    co_d_draft = validate_static_and_algebra(d_draft)
    co_e_draft = validate_static_and_algebra(e_draft)
    q_e2e = QuestionIR(
        question_id="q_e2e_attr",
        org_handle=d_draft.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs_e2e,
        scope_exclusions=[
            ScopeExclusion(
                edit_id="T_excluded_unfair",
                reason_kind="fairness_criterion",
                rationale="Requires symmetric ablation protocol.",
            )
        ],
        query=QAttribute(kind="attribution", candidate_comps=["method_X", "data_src"], outcome_ports=["works"]),
        obligations_O=["explain_answer"],
        contract_provenance="declared",
        inferred_respect="attribution",
        cfs_semantics_mode="strengthened_v1",
    )
    assert infer_respect(q_e2e.query, co_d_draft, pairs_e2e)[0] == "attribution"

    tr_draft = TransportIR(
        transport_id="tr_e2e_draft",
        src_org_id=d_draft.org_id,
        dst_org_id=e_draft.org_id,
        tau=[EditMapEntry(src_edit=e_id, dst_edit=e_id) for e_id, _ in pairs_e2e],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_" + c, target_comps=[c])
            for c in ("z_in", "data_src", "method_X", "downstream", "readout")
        ],
        pi=_identity_port_maps(ports_e2e),
    )
    cand_draft = CandidateAccountIR(
        candidate_id="cand_e2e_draft",
        question_handle=q_e2e.question_id,
        model_org=e_draft,
        transport=tr_draft,
        active_gamma=["k_data_src", "k_method_X", "k_downstream", "k_readout"],
        subnetwork_background=[],
        assembly_background=["k_z_in"],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_draft = check_account(co_d_draft, co_e_draft, q_e2e, cand_draft, cfs_semantics_mode="strengthened_v1")
    assert v_draft.status == "unsettled"
    assert any("method_X" in r for r in v_draft.unsettled_reasons)

    # Stage 2: Completed rules + naive background warning -> partition_candidate_background -> certified.
    d_done = _build_lifecycle_org("D_e2e_done", "", partial=False)
    e_done = _build_lifecycle_org("E_e2e_done", "k_", partial=False)
    co_d_done = validate_static_and_algebra(d_done)
    co_e_done = validate_static_and_algebra(e_done)
    q_done = q_e2e.model_copy(update={"org_handle": d_done.org_id})
    tr_done = tr_draft.model_copy(update={"src_org_id": d_done.org_id, "dst_org_id": e_done.org_id})

    cand_naive = CandidateAccountIR(
        candidate_id="cand_e2e_naive",
        question_handle=q_done.question_id,
        model_org=e_done,
        transport=tr_done,
        active_gamma=["k_data_src", "k_method_X", "k_downstream"],
        subnetwork_background=["k_z_in", "k_readout"],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    warns_naive = diagnose_background_placement(co_d_done, co_e_done, cand_naive, ["works"])
    assert any("k_z_in" in w for w in warns_naive)
    assert any("k_readout" in w for w in warns_naive)

    eff_gamma, sub_bg, asm_bg = partition_candidate_background(
        e_done, tr_done, ["k_data_src", "k_method_X", "k_downstream"], ["works"]
    )
    assert eff_gamma == ["k_data_src", "k_method_X", "k_downstream", "k_readout"]
    assert sub_bg == []
    assert asm_bg == ["k_z_in"]

    cand_routed = cand_naive.model_copy(
        update={
            "candidate_id": "cand_e2e_routed",
            "active_gamma": eff_gamma,
            "subnetwork_background": sub_bg,
            "assembly_background": asm_bg,
        }
    )
    v_cert = check_account(
        co_d_done, co_e_done, q_done, cand_routed, cfs_semantics_mode="strengthened_v1", enforce_respect=True
    )
    assert v_cert.status == "certified", f"E2E certified stage failed: {v_cert.details_json}"
    det_cert = json.loads(v_cert.details_json)
    assert det_cert["background_warnings"] == []
    assert det_cert["attributed_components"] == ["method_X"]

    # Stage 3a: Seeded circular restater on same target D -> status="refuted" (NC-2b).
    eb_rest_base = ExprBuilder()
    eb_rest_base.iff(eb_rest_base.var("works"), eb_rest_base.ge(eb_rest_base.var("kx"), eb_rest_base.int_const(3)))
    eb_rest_over = ExprBuilder()
    eb_rest_over.and_(
        eb_rest_over.eq(eb_rest_over.var("kx"), eb_rest_over.int_const(0)),
        eb_rest_over.eq(eb_rest_over.var("works"), eb_rest_over.bool_const(False)),
    )
    e_rest = OrganizationIR(
        org_id="E_e2e_restater",
        ports=ports_e2e,
        components=[
            CompDecl(comp_id="k_z_in", footprint=["z"]),
            CompDecl(comp_id="ans_restater", footprint=["kx", "works"]),
        ],
        boundaries=["b0"],
        identity_edit="id",
        edits=[
            EditDecl(edit_id="id", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="do_z1",
                repl=["k_z_in"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="z",
                    assigned_comp_id="k_z_in",
                    target_values=[GroundBool(kind="bool", value=True)],
                ),
            ),
            EditDecl(
                edit_id="T_method_override",
                repl=["ans_restater"],
                edit_tag=EditRelationReplaceTag(kind="rel_replace"),
            ),
            EditDecl(edit_id="T_noop_sensitivity", repl=[], edit_tag=EditNoOpTag(kind="no_op")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k_z_in", edit_id="id", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="ans_restater",
                edit_id="id",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_rest_base.build()),
            ),
            RelationEntry(
                comp_id="k_z_in",
                edit_id="do_z1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_z1.build()),
            ),
            RelationEntry(
                comp_id="ans_restater",
                edit_id="T_method_override",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eb_rest_over.build()),
            ),
        ],
    )
    co_e_rest = validate_static_and_algebra(e_rest)
    tr_rest = TransportIR(
        transport_id="tr_e2e_restater",
        src_org_id=d_done.org_id,
        dst_org_id=e_rest.org_id,
        tau=tr_done.tau,
        sigma=tr_done.sigma,
        lam=[
            AnchorMapEntry(model_comp="k_z_in", target_comps=["z_in"]),
            AnchorMapEntry(model_comp="ans_restater", target_comps=["data_src", "method_X", "downstream", "readout"]),
        ],
        pi=_identity_port_maps(ports_e2e),
    )
    cand_rest = CandidateAccountIR(
        candidate_id="cand_e2e_restater",
        question_handle=q_done.question_id,
        model_org=e_rest,
        transport=tr_rest,
        active_gamma=["ans_restater"],
        subnetwork_background=[],
        assembly_background=["k_z_in"],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_rest = check_account(co_d_done, co_e_rest, q_done, cand_rest, cfs_semantics_mode="strengthened_v1")
    assert v_rest.status == "refuted"
    det_rest = json.loads(v_rest.details_json)
    assert det_rest["NonCircular"] is False
    assert det_rest["nc_failed_clause"] == "NC-2b"
    v_nc_rest = eval_noncircular(
        co_d_done, co_e_rest, q_done, cand_rest, cfs_semantics_mode="strengthened_v1"
    )
    assert v_nc_rest.status == "refuted"
    assert isinstance(v_nc_rest.counterexample, NonCircularityDefect)
    assert v_nc_rest.counterexample.failed_clause == "NC-2b"

    # Stage 3b: Seeded bg_cex-style subnetwork_background coupling -> status="refuted" (F1Counterexample).
    e_bg = _build_lifecycle_org("E_e2e_bgcex", "k_", partial=False, extra_bg_couple=True)
    co_e_bg = validate_static_and_algebra(e_bg)
    tr_bg = tr_done.model_copy(update={"dst_org_id": e_bg.org_id})
    cand_bg = CandidateAccountIR(
        candidate_id="cand_e2e_bgcex",
        question_handle=q_done.question_id,
        model_org=e_bg,
        transport=tr_bg,
        active_gamma=eff_gamma,
        subnetwork_background=["k_bg_couple"],
        assembly_background=["k_z_in"],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_bg = check_account(co_d_done, co_e_bg, q_done, cand_bg, cfs_semantics_mode="strengthened_v1")
    assert v_bg.status == "refuted"
    assert isinstance(v_bg.counterexample, F1Counterexample)


# ---------------------------------------------------------------------------
# Post-Audit Milestone 1 & Milestone 2 Regressions & Ergonomic Builders
# ---------------------------------------------------------------------------


def test_post_m1_qattribute_unstated_does_not_mask_refutation() -> None:
    """QAttribute refutations on stated pairs are never masked by UnstatedRel elsewhere."""
    ports = [
        port_decl("a", bool_sort()),
        port_decl("b", bool_sort()),
        port_decl("d_aux", bool_sort()),
        port_decl("y", bool_sort()),
    ]
    pis = [port_map(p.port_id) for p in ports]

    eb_a0 = ExprBuilder()
    eb_a0.eq(eb_a0.var("a"), eb_a0.bool_const(False))
    eb_a1 = ExprBuilder()
    eb_a1.eq(eb_a1.var("a"), eb_a1.bool_const(True))
    eb_b0 = ExprBuilder()
    eb_b0.eq(eb_b0.var("b"), eb_b0.bool_const(False))
    eb_b1 = ExprBuilder()
    eb_b1.eq(eb_b1.var("b"), eb_b1.bool_const(True))
    eb_d0 = ExprBuilder()
    eb_d0.eq(eb_d0.var("d_aux"), eb_d0.bool_const(False))
    eb_y_or = ExprBuilder()
    eb_y_or.iff(
        eb_y_or.var("y"),
        eb_y_or.or_(eb_y_or.var("a"), eb_y_or.var("b"), eb_y_or.var("d_aux")),
    )
    eb_y_a_only = ExprBuilder()
    eb_y_a_only.iff(eb_y_a_only.var("y"), eb_y_a_only.or_(eb_y_a_only.var("a"), eb_y_a_only.var("d_aux")))

    def _mk_attr_org(oid: str, pref: str, *, b_inert: bool = False) -> OrganizationIR:
        return OrganizationIR(
            org_id=oid,
            ports=ports,
            components=[
                comp_decl(pref + "c_a", ["a"]),
                comp_decl(pref + "c_b", ["b"]),
                comp_decl(pref + "c_draft", ["d_aux"]),
                comp_decl(pref + "y_gate", ["a", "b", "d_aux", "y"]),
            ],
            boundaries=["b0"],
            identity_edit="id",
            edits=[
                identity_edit_decl("id"),
                rel_replace_edit_decl("T_a", [pref + "c_a"]),
                rel_replace_edit_decl("T_b", [pref + "c_b"]),
                rel_replace_edit_decl("T_draft", [pref + "c_draft"]),
            ],
            compose_table=[],
            relations=[
                rel_entry(pref + "c_a", sym_finite_rel(eb_a0.build())),
                rel_entry(pref + "c_a", sym_finite_rel(eb_a1.build()), edit_id="T_a"),
                rel_entry(pref + "c_b", sym_finite_rel(eb_b0.build())),
                rel_entry(pref + "c_b", sym_finite_rel(eb_b1.build()), edit_id="T_b"),
                rel_entry(pref + "c_draft", sym_finite_rel(eb_d0.build())),
                rel_entry(
                    pref + "c_draft",
                    unstated_rel("draft third mechanism"),
                    edit_id="T_draft",
                ),
                rel_entry(
                    pref + "y_gate",
                    sym_finite_rel(eb_y_a_only.build() if b_inert else eb_y_or.build()),
                ),
            ],
        )

    d_active = _mk_attr_org("D_attr_active", "", b_inert=False)
    e_active = _mk_attr_org("E_attr_active", "k_", b_inert=False)
    co_d = validate_static_and_algebra(d_active)
    co_e = validate_static_and_algebra(e_active)
    pairs = [("id", "b0"), ("T_a", "b0"), ("T_b", "b0"), ("T_draft", "b0")]
    q = QuestionIR(
        question_id="q_attr_unstated",
        org_handle=d_active.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QAttribute(kind="attribution", candidate_comps=["c_a", "c_b"], outcome_ports=["y"]),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="attribution",
        cfs_semantics_mode="strengthened_v1",
    )

    # Case A: Swapped lam where global attr_d == attr_e == ["c_a", "c_b"], while T_draft is UnstatedRel.
    tr_swap = TransportIR(
        transport_id="tr_attr_swap",
        src_org_id=d_active.org_id,
        dst_org_id=e_active.org_id,
        tau=[EditMapEntry(src_edit=eid, dst_edit=eid) for eid, _ in pairs],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_c_a", target_comps=["c_b"]),
            AnchorMapEntry(model_comp="k_c_b", target_comps=["c_a"]),
            AnchorMapEntry(model_comp="k_c_draft", target_comps=["c_draft"]),
            AnchorMapEntry(model_comp="k_y_gate", target_comps=["y_gate"]),
        ],
        pi=pis,
    )
    cand_swap = CandidateAccountIR(
        candidate_id="cand_attr_swap",
        question_handle=q.question_id,
        model_org=e_active,
        transport=tr_swap,
        active_gamma=["k_c_a", "k_c_b", "k_c_draft", "k_y_gate"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_qf_swap = check_query_fidelity(co_d, co_e, q, cand_swap)
    assert v_qf_swap.status == "refuted"
    assert isinstance(v_qf_swap.counterexample, QueryPushforwardCounterexample)
    v_acc_swap = check_account(co_d, co_e, q, cand_swap)
    assert v_acc_swap.status == "refuted"

    # Case B: Coarse lumped k_agg anchoring both c_a and c_b while c_b is inert on y -> refuted (not unsettled).
    d_inert = _mk_attr_org("D_attr_inert", "", b_inert=True)
    co_di = validate_static_and_algebra(d_inert)
    eb_ab0 = ExprBuilder()
    eb_ab0.and_(
        eb_ab0.eq(eb_ab0.var("a"), eb_ab0.bool_const(False)),
        eb_ab0.eq(eb_ab0.var("b"), eb_ab0.bool_const(False)),
    )
    eb_ab_a = ExprBuilder()
    eb_ab_a.and_(
        eb_ab_a.eq(eb_ab_a.var("a"), eb_ab_a.bool_const(True)),
        eb_ab_a.eq(eb_ab_a.var("b"), eb_ab_a.bool_const(False)),
    )
    eb_ab_b = ExprBuilder()
    eb_ab_b.and_(
        eb_ab_b.eq(eb_ab_b.var("a"), eb_ab_b.bool_const(False)),
        eb_ab_b.eq(eb_ab_b.var("b"), eb_ab_b.bool_const(True)),
    )
    e_lump = OrganizationIR(
        org_id="E_attr_lumped",
        ports=ports,
        components=[
            comp_decl("k_agg", ["a", "b"]),
            comp_decl("k_c_draft", ["d_aux"]),
            comp_decl("k_y_gate", ["a", "b", "d_aux", "y"]),
        ],
        boundaries=["b0"],
        identity_edit="id",
        edits=[
            identity_edit_decl("id"),
            rel_replace_edit_decl("T_a", ["k_agg"]),
            rel_replace_edit_decl("T_b", ["k_agg"]),
            rel_replace_edit_decl("T_draft", ["k_c_draft"]),
        ],
        compose_table=[],
        relations=[
            rel_entry("k_agg", sym_finite_rel(eb_ab0.build())),
            rel_entry("k_agg", sym_finite_rel(eb_ab_a.build()), edit_id="T_a"),
            rel_entry("k_agg", sym_finite_rel(eb_ab_b.build()), edit_id="T_b"),
            rel_entry("k_c_draft", sym_finite_rel(eb_d0.build())),
            rel_entry("k_c_draft", unstated_rel("draft third mechanism"), edit_id="T_draft"),
            rel_entry("k_y_gate", sym_finite_rel(eb_y_a_only.build())),
        ],
    )
    co_el = validate_static_and_algebra(e_lump)
    q_inert = q.model_copy(update={"question_id": "q_attr_inert", "org_handle": d_inert.org_id})
    tr_lump = TransportIR(
        transport_id="tr_attr_lump",
        src_org_id=d_inert.org_id,
        dst_org_id=e_lump.org_id,
        tau=[EditMapEntry(src_edit=eid, dst_edit=eid) for eid, _ in pairs],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_agg", target_comps=["c_a", "c_b"]),
            AnchorMapEntry(model_comp="k_c_draft", target_comps=["c_draft"]),
            AnchorMapEntry(model_comp="k_y_gate", target_comps=["y_gate"]),
        ],
        pi=pis,
    )
    cand_lump = CandidateAccountIR(
        candidate_id="cand_attr_lump",
        question_handle=q_inert.question_id,
        model_org=e_lump,
        transport=tr_lump,
        active_gamma=["k_agg", "k_c_draft", "k_y_gate"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_qf_lump = check_query_fidelity(co_di, co_el, q_inert, cand_lump)
    assert v_qf_lump.status == "refuted"
    assert isinstance(v_qf_lump.counterexample, QueryPushforwardCounterexample)
    v_acc_lump = check_account(co_di, co_el, q_inert, cand_lump)
    assert v_acc_lump.status == "refuted"

    # Case C: Faithful partial draft (same D/E with unstated T_draft, faithful lam) -> "unsettled".
    tr_good = TransportIR(
        transport_id="tr_attr_good",
        src_org_id=d_active.org_id,
        dst_org_id=e_active.org_id,
        tau=tr_swap.tau,
        sigma=tr_swap.sigma,
        lam=[
            AnchorMapEntry(model_comp="k_" + cid, target_comps=[cid])
            for cid in ("c_a", "c_b", "c_draft", "y_gate")
        ],
        pi=pis,
    )
    cand_good = cand_swap.model_copy(update={"candidate_id": "cand_attr_good", "transport": tr_good})
    assert check_query_fidelity(co_d, co_e, q, cand_good).status == "unsettled"
    assert check_account(co_d, co_e, q, cand_good).status == "unsettled"


def test_post_m1_qconsistent_definitional_bridge_and_dangling_leaf_isolation() -> None:
    """QConsistent and extract_minimal_unsat_core resolve 1/2-hop bridges while excluding dangling leaves."""
    ports_1 = [port_decl("p", bool_sort()), port_decl("not_p", bool_sort())]
    pis_1 = [port_map("p"), port_map("not_p")]

    eb_p0 = ExprBuilder()
    eb_p0.eq(eb_p0.var("p"), eb_p0.bool_const(False))
    eb_p1 = ExprBuilder()
    eb_p1.eq(eb_p1.var("p"), eb_p1.bool_const(True))
    eb_not = ExprBuilder()
    eb_not.iff(eb_not.var("not_p"), eb_not.not_(eb_not.var("p")))
    eb_np1 = ExprBuilder()
    eb_np1.eq(eb_np1.var("not_p"), eb_np1.bool_const(True))
    eb_np0 = ExprBuilder()
    eb_np0.eq(eb_np0.var("not_p"), eb_np0.bool_const(False))

    def _mk_bridge1_org(oid: str, pref: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=oid,
            ports=ports_1,
            components=[
                comp_decl(pref + "spec_A", ["p"]),
                comp_decl(pref + "omega_P", ["p", "not_p"]),
                comp_decl(pref + "spec_B", ["not_p"]),
            ],
            boundaries=["b0", "b_strict"],
            identity_edit="id",
            edits=[identity_edit_decl("id"), rel_replace_edit_decl("T_act", [pref + "spec_A"])],
            compose_table=[],
            relations=[
                rel_entry(pref + "spec_A", full_rel(), boundary_id="b0"),
                rel_entry(pref + "spec_A", sym_finite_rel(eb_p0.build()), boundary_id="b_strict"),
                rel_entry(pref + "spec_A", sym_finite_rel(eb_p1.build()), edit_id="T_act", boundary_id="b0"),
                rel_entry(pref + "spec_A", sym_finite_rel(eb_p1.build()), edit_id="T_act", boundary_id="b_strict"),
                rel_entry(pref + "omega_P", sym_finite_rel(eb_not.build()), boundary_id="b0"),
                rel_entry(pref + "omega_P", sym_finite_rel(eb_not.build()), boundary_id="b_strict"),
                rel_entry(pref + "spec_B", full_rel(), boundary_id="b0"),
                rel_entry(pref + "spec_B", sym_finite_rel(eb_np1.build()), boundary_id="b_strict"),
            ],
        )

    d_1 = _mk_bridge1_org("D_b1", "")
    e_1 = _mk_bridge1_org("E_b1", "k_")
    co_d1 = validate_static_and_algebra(d_1)
    co_e1 = validate_static_and_algebra(e_1)
    assert resolve_axiom_bridge_comps(co_d1, ["spec_A", "spec_B"]) == ["omega_P"]
    assert extract_minimal_unsat_core(co_d1, "id", "b_strict", ["spec_A", "spec_B"]) == []
    assert extract_minimal_unsat_core(co_d1, "T_act", "b_strict", ["spec_A", "spec_B"]) == [
        "spec_A",
        "spec_B",
    ]

    pairs = [("id", "b0"), ("id", "b_strict"), ("T_act", "b_strict")]
    q_1 = QuestionIR(
        question_id="q_b1",
        org_handle=d_1.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QConsistent(kind="consistency", axiom_comps=["spec_A", "spec_B"]),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="consistency",
        cfs_semantics_mode="strengthened_v1",
    )
    tr_1 = TransportIR(
        transport_id="tr_b1",
        src_org_id=d_1.org_id,
        dst_org_id=e_1.org_id,
        tau=[EditMapEntry(src_edit="id", dst_edit="id"), EditMapEntry(src_edit="T_act", dst_edit="T_act")],
        sigma=[
            BoundaryMapEntry(src_boundary="b0", dst_boundary="b0"),
            BoundaryMapEntry(src_boundary="b_strict", dst_boundary="b_strict"),
        ],
        lam=[
            AnchorMapEntry(model_comp="k_" + cid, target_comps=[cid])
            for cid in ("spec_A", "omega_P", "spec_B")
        ],
        pi=pis_1,
    )
    placements = [
        (["k_spec_A", "k_omega_P", "k_spec_B"], [], []),
        (["k_spec_A", "k_spec_B"], ["k_omega_P"], []),
        (["k_spec_A", "k_spec_B"], [], ["k_omega_P"]),
    ]
    for idx_pl, (act_g, sub_bg, asm_bg) in enumerate(placements):
        cand_pl = CandidateAccountIR(
            candidate_id=f"cand_b1_{idx_pl}",
            question_handle=q_1.question_id,
            model_org=e_1,
            transport=tr_1,
            active_gamma=act_g,
            subnetwork_background=sub_bg,
            assembly_background=asm_bg,
            boundary_ans_ports_e=[],
            author_boundary_tag="inside_beta",
            cfs_semantics_mode="strengthened_v1",
        )
        v_qf = check_query_fidelity(co_d1, co_e1, q_1, cand_pl)
        assert v_qf.status == "certified", f"placement {idx_pl} failed: {v_qf.details_json}"
        assert json.loads(v_qf.details_json)["unsat_cores"] == {"T_act,b_strict": ["spec_A", "spec_B"]}
        if not sub_bg and not asm_bg:
            v_acc = check_account(co_d1, co_e1, q_1, cand_pl)
            assert v_acc.status == "certified", f"account {idx_pl} failed: {v_acc.details_json}"
            assert json.loads(v_acc.details_json)["unsat_cores"] == {
                "T_act,b_strict": ["spec_A", "spec_B"]
            }

    # Subnetwork-background placement also certifies check_account when the twin is anchored in lam(active_gamma).
    tr_1_bg = tr_1.model_copy(
        update={
            "transport_id": "tr_b1_bg",
            "lam": [
                AnchorMapEntry(model_comp="k_spec_A", target_comps=["spec_A", "omega_P"]),
                AnchorMapEntry(model_comp="k_omega_P", target_comps=["omega_P"]),
                AnchorMapEntry(model_comp="k_spec_B", target_comps=["spec_B"]),
            ],
        }
    )
    cand_b1_bg = CandidateAccountIR(
        candidate_id="cand_b1_sub_bg",
        question_handle=q_1.question_id,
        model_org=e_1,
        transport=tr_1_bg,
        active_gamma=["k_spec_A", "k_spec_B"],
        subnetwork_background=["k_omega_P"],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_acc_bg = check_account(co_d1, co_e1, q_1, cand_b1_bg)
    assert v_acc_bg.status == "certified", f"sub_bg bridge account failed: {v_acc_bg.details_json}"
    assert json.loads(v_acc_bg.details_json)["unsat_cores"] == {
        "T_act,b_strict": ["spec_A", "spec_B"]
    }

    # Case B: 2-hop chain spec_A -> bridge_1 -> bridge_2 -> spec_B omitted from axiom_comps.
    ports_2 = [*ports_1, port_decl("mid", bool_sort())]
    eb_b1 = ExprBuilder()
    eb_b1.iff(eb_b1.var("mid"), eb_b1.var("p"))
    eb_b2 = ExprBuilder()
    eb_b2.iff(eb_b2.var("not_p"), eb_b2.not_(eb_b2.var("mid")))

    def _mk_bridge2_org(oid: str, pref: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=oid,
            ports=ports_2,
            components=[
                comp_decl(pref + "spec_A", ["p"]),
                comp_decl(pref + "bridge_1", ["p", "mid"]),
                comp_decl(pref + "bridge_2", ["mid", "not_p"]),
                comp_decl(pref + "spec_B", ["not_p"]),
            ],
            boundaries=["b0", "b_strict"],
            identity_edit="id",
            edits=[identity_edit_decl("id"), rel_replace_edit_decl("T_act", [pref + "spec_A"])],
            compose_table=[],
            relations=[
                rel_entry(pref + "spec_A", full_rel(), boundary_id="b0"),
                rel_entry(pref + "spec_A", sym_finite_rel(eb_p0.build()), boundary_id="b_strict"),
                rel_entry(pref + "spec_A", sym_finite_rel(eb_p1.build()), edit_id="T_act", boundary_id="b0"),
                rel_entry(pref + "spec_A", sym_finite_rel(eb_p1.build()), edit_id="T_act", boundary_id="b_strict"),
                rel_entry(pref + "bridge_1", sym_finite_rel(eb_b1.build()), boundary_id="b0"),
                rel_entry(pref + "bridge_1", sym_finite_rel(eb_b1.build()), boundary_id="b_strict"),
                rel_entry(pref + "bridge_2", sym_finite_rel(eb_b2.build()), boundary_id="b0"),
                rel_entry(pref + "bridge_2", sym_finite_rel(eb_b2.build()), boundary_id="b_strict"),
                rel_entry(pref + "spec_B", full_rel(), boundary_id="b0"),
                rel_entry(pref + "spec_B", sym_finite_rel(eb_np1.build()), boundary_id="b_strict"),
            ],
        )

    d_2 = _mk_bridge2_org("D_b2", "")
    e_2 = _mk_bridge2_org("E_b2", "k_")
    co_d2 = validate_static_and_algebra(d_2)
    co_e2 = validate_static_and_algebra(e_2)
    assert resolve_axiom_bridge_comps(co_d2, ["spec_A", "spec_B"]) == ["bridge_1", "bridge_2"]
    assert extract_minimal_unsat_core(co_d2, "T_act", "b_strict", ["spec_A", "spec_B"]) == [
        "spec_A",
        "spec_B",
    ]
    tr_2 = TransportIR(
        transport_id="tr_b2",
        src_org_id=d_2.org_id,
        dst_org_id=e_2.org_id,
        tau=tr_1.tau,
        sigma=tr_1.sigma,
        lam=[
            AnchorMapEntry(model_comp="k_" + cid, target_comps=[cid])
            for cid in ("spec_A", "bridge_1", "bridge_2", "spec_B")
        ],
        pi=[*pis_1, port_map("mid")],
    )
    cand_2 = CandidateAccountIR(
        candidate_id="cand_b2",
        question_handle="q_b2",
        model_org=e_2,
        transport=tr_2,
        active_gamma=["k_spec_A", "k_bridge_1", "k_bridge_2", "k_spec_B"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    q_2 = q_1.model_copy(update={"question_id": "q_b2", "org_handle": d_2.org_id})
    v_2 = check_account(co_d2, co_e2, q_2, cand_2)
    assert v_2.status == "certified", f"2-hop bridge check_account failed: {v_2.details_json}"
    assert json.loads(v_2.details_json)["unsat_cores"] == {"T_act,b_strict": ["spec_A", "spec_B"]}

    # Case C (negative): Dangling leaf contradicting ONLY spec_A must NEVER be pulled in as a bridge.
    eb_dan = ExprBuilder()
    eb_dan.and_(
        eb_dan.eq(eb_dan.var("p"), eb_dan.bool_const(False)),
        eb_dan.eq(eb_dan.var("extra"), eb_dan.bool_const(True)),
    )
    d_dan = OrganizationIR(
        org_id="D_dangling",
        ports=[*ports_1, port_decl("extra", bool_sort())],
        components=[
            comp_decl("spec_A", ["p"]),
            comp_decl("omega_P", ["p", "not_p"]),
            comp_decl("spec_B", ["not_p"]),
            comp_decl("dangling_conflict", ["p", "extra"]),
        ],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=[
            rel_entry("spec_A", sym_finite_rel(eb_p1.build())),
            rel_entry("omega_P", sym_finite_rel(eb_not.build())),
            rel_entry("spec_B", sym_finite_rel(eb_np0.build())),
            rel_entry("dangling_conflict", sym_finite_rel(eb_dan.build())),
        ],
    )
    co_dan = validate_static_and_algebra(d_dan)
    assert resolve_axiom_bridge_comps(co_dan, ["spec_A", "spec_B"]) == ["omega_P"]
    assert extract_minimal_unsat_core(co_dan, "id", "b0", ["spec_A", "spec_B"]) == []


def test_post_m1_semantics_mode_mismatch_rejected() -> None:
    """QuestionIR.cfs_semantics_mode != CandidateAccountIR.cfs_semantics_mode raises CFSIRError everywhere."""
    ports = [port_decl("x", bool_sort()), port_decl("y", bool_sort())]
    eb_x0 = ExprBuilder()
    eb_x0.eq(eb_x0.var("x"), eb_x0.bool_const(False))
    eb_x1 = ExprBuilder()
    eb_x1.eq(eb_x1.var("x"), eb_x1.bool_const(True))
    eb_y = ExprBuilder()
    eb_y.iff(eb_y.var("y"), eb_y.var("x"))

    def _mk_m_org(oid: str, pref: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=oid,
            ports=ports,
            components=[comp_decl(pref + "cx", ["x"]), comp_decl(pref + "cy", ["x", "y"])],
            boundaries=["b0"],
            identity_edit="id",
            edits=[identity_edit_decl("id"), rel_replace_edit_decl("T1", [pref + "cx"])],
            compose_table=[],
            relations=[
                rel_entry(pref + "cx", sym_finite_rel(eb_x0.build())),
                rel_entry(pref + "cx", sym_finite_rel(eb_x1.build()), edit_id="T1"),
                rel_entry(pref + "cy", sym_finite_rel(eb_y.build())),
            ],
        )

    co_d = validate_static_and_algebra(_mk_m_org("D_mm", ""))
    co_e = validate_static_and_algebra(_mk_m_org("E_mm", "k_"))
    pairs = [("id", "b0"), ("T1", "b0")]
    q = QuestionIR(
        question_id="q_mm",
        org_handle="D_mm",
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    tr = TransportIR(
        transport_id="tr_mm",
        src_org_id="D_mm",
        dst_org_id="E_mm",
        tau=[EditMapEntry(src_edit=eid, dst_edit=eid) for eid, _ in pairs],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_cx", target_comps=["cx"]),
            AnchorMapEntry(model_comp="k_cy", target_comps=["cy"]),
        ],
        pi=[port_map("x"), port_map("y")],
    )
    cand_bad = CandidateAccountIR(
        candidate_id="cand_mm_bad",
        question_handle="q_mm",
        model_org=co_e.org,
        transport=tr,
        active_gamma=["k_cx", "k_cy"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strict_baseline",
    )
    for fn in (check_account, check_query_fidelity, eval_noncircular, eval_nonvacuous):
        with pytest.raises(CFSIRError, match="Semantics mode mismatch"):
            fn(co_d, co_e, q, cand_bad)

    # Matching question & cand modes still allow explicit cfs_semantics_mode override.
    cand_ok = cand_bad.model_copy(update={"cfs_semantics_mode": "strengthened_v1"})
    v_ovr = check_account(co_d, co_e, q, cand_ok, cfs_semantics_mode="strict_baseline")
    assert v_ovr.status == "certified"
    assert v_ovr.cfs_semantics_mode == "strict_baseline"


def test_post_m1_master_deadline_enforced_across_pairs_and_stages(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Shared master countdown bounds multi-pair F1 portfolio and check_account across F1->F2->A->NC->NV."""
    ports = [port_decl("x", int_sort(0, 10)), port_decl("y", int_sort(0, 10))]
    eb_x0 = ExprBuilder()
    eb_x0.eq(eb_x0.var("x"), eb_x0.int_const(0))
    eb_x1 = ExprBuilder()
    eb_x1.eq(eb_x1.var("x"), eb_x1.int_const(1))
    eb_x2 = ExprBuilder()
    eb_x2.eq(eb_x2.var("x"), eb_x2.int_const(2))
    eb_x3 = ExprBuilder()
    eb_x3.eq(eb_x3.var("x"), eb_x3.int_const(3))
    eb_y = ExprBuilder()
    eb_y.eq(eb_y.var("y"), eb_y.var("x"))

    def _mk_int_org(oid: str, pref: str) -> OrganizationIR:
        return OrganizationIR(
            org_id=oid,
            ports=ports,
            components=[comp_decl(pref + "cx", ["x"]), comp_decl(pref + "cy", ["x", "y"])],
            boundaries=["b0"],
            identity_edit="id",
            edits=[
                identity_edit_decl("id"),
                rel_replace_edit_decl("T1", [pref + "cx"]),
                rel_replace_edit_decl("T2", [pref + "cx"]),
                rel_replace_edit_decl("T3", [pref + "cx"]),
            ],
            compose_table=[],
            relations=[
                rel_entry(pref + "cx", smt_rel(eb_x0.build())),
                rel_entry(pref + "cx", smt_rel(eb_x1.build()), edit_id="T1"),
                rel_entry(pref + "cx", smt_rel(eb_x2.build()), edit_id="T2"),
                rel_entry(pref + "cx", smt_rel(eb_x3.build()), edit_id="T3"),
                rel_entry(pref + "cy", smt_rel(eb_y.build())),
            ],
        )

    co_d = validate_static_and_algebra(_mk_int_org("D_to", ""))
    co_e = validate_static_and_algebra(_mk_int_org("E_to", "k_"))
    pairs = [("id", "b0"), ("T1", "b0"), ("T2", "b0"), ("T3", "b0")]
    q = QuestionIR(
        question_id="q_to",
        org_handle="D_to",
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    tr = TransportIR(
        transport_id="tr_to",
        src_org_id="D_to",
        dst_org_id="E_to",
        tau=[EditMapEntry(src_edit=eid, dst_edit=eid) for eid, _ in pairs],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_cx", target_comps=["cx"]),
            AnchorMapEntry(model_comp="k_cy", target_comps=["cy"]),
        ],
        pi=[port_map("x"), port_map("y")],
    )
    cand = CandidateAccountIR(
        candidate_id="cand_to",
        question_handle="q_to",
        model_org=co_e.org,
        transport=tr,
        active_gamma=["k_cx", "k_cy"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )

    # 1. verify_f1_portfolio honors overall_timeout_ms cumulatively across pairs even when per_loop_timeout_ms is larger per pair.
    t_step = [10.0]

    def _steady_clock() -> float:
        t_step[0] += 0.015
        return t_step[0]

    with monkeypatch.context() as mp:
        mp.setattr(time, "perf_counter", _steady_clock)
        v_f1_ov = verify_f1_portfolio(
            co_d,
            co_e,
            tr,
            ["k_cx", "k_cy"],
            pairs,
            caps=KernelResourceCaps(per_call_timeout_ms=50, per_loop_timeout_ms=80, overall_timeout_ms=90),
        )
        assert v_f1_ov.status == "timeout"
        assert isinstance(v_f1_ov.counterexample, TimeoutDiagnostic)

    # 2. check_account shares a single master countdown across F1 pairs AND across F1 -> F2 -> A -> NC -> NV.
    calls = [0]

    def _stage_jump_clock() -> float:
        calls[0] += 1
        # Advance cleanly by 1ms inside F1, then jump past 100ms once F1 finishes so F2 sees expired budget.
        return 100.0 + (0.001 * calls[0] if calls[0] <= 18 else 0.120 + 0.001 * calls[0])

    with monkeypatch.context() as mp:
        mp.setattr(time, "perf_counter", _stage_jump_clock)
        v_acc_to = check_account(
            co_d,
            co_e,
            q,
            cand,
            caps=KernelResourceCaps(per_call_timeout_ms=50, per_loop_timeout_ms=100),
        )
        assert v_acc_to.status == "timeout"
        det = json.loads(v_acc_to.details_json)
        assert det["timed_out_stage"] in ("F1", "F2")


def test_post_m2_expr_ite_untyped_literals_and_ergonomic_builders() -> None:
    """Deferred ExprIte literal resolution, ergonomic builders, auto-fragment, and diagnostic hints."""
    # 1. Deferred ExprIte over enum_const, bitset_const, and tuple_val (flat and nested) + finite_eval parity.
    e_s = enum_sort(["LOW", "MID", "HIGH"])
    fs_s = finite_set_sort(3)
    tp_s = tuple_sort([enum_sort(["A", "B"]), int_range_sort(0, 5)])
    lit_org = OrganizationIR(
        org_id="Org_ite_lits",
        ports=[
            port_decl("c1", bool_sort()),
            port_decl("c2", bool_sort()),
            port_decl("mode", e_s),
            port_decl("flags", fs_s),
            port_decl("pair_p", tp_s),
        ],
        components=[comp_decl("c_all", ["c1", "c2", "mode", "flags", "pair_p"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=[rel_entry("c_all", full_rel())],
    )
    co_lit = validate_static_and_algebra(lit_org)

    eb_enum = ExprBuilder()
    nested_ite = eb_enum.ite(
        eb_enum.var("c1"),
        eb_enum.ite(eb_enum.var("c2"), eb_enum.enum_const("LOW"), eb_enum.enum_const("MID")),
        eb_enum.enum_const("HIGH"),
    )
    eb_enum.eq(eb_enum.var("mode"), nested_ite)
    dag_enum = eb_enum.build()
    env_lit, _, _ = co_lit.make_fresh_port_env("lit")
    z3_enum = co_lit.compile_expr(dag_enum, {"c1", "c2", "mode"}, env=env_lit, require_bool=True)
    assert z3_enum is not None

    # Finite evaluator matches compiled Z3 truth on all (c1, c2, mode) assignments.
    d_idx = {"c1": 0, "c2": 1, "mode": 2}
    res_t_t = _eval_finite_expr_dag(co_lit, dag_enum, d_idx, (("b", True), ("b", True), ("e", "LOW")))
    res_t_f = _eval_finite_expr_dag(co_lit, dag_enum, d_idx, (("b", True), ("b", True), ("e", "HIGH")))
    res_f_t = _eval_finite_expr_dag(co_lit, dag_enum, d_idx, (("b", False), ("b", True), ("e", "HIGH")))
    assert res_t_t is not None and res_t_t[0] == ("b", True)
    assert res_t_f is not None and res_t_f[0] == ("b", False)
    assert res_f_t is not None and res_f_t[0] == ("b", True)

    eb_bv = ExprBuilder()
    eb_bv.neq(
        eb_bv.ite(eb_bv.var("c1"), eb_bv.bitset_const([0, 2]), eb_bv.bitset_const([1])),
        eb_bv.var("flags"),
    )
    assert co_lit.compile_expr(eb_bv.build(), {"c1", "flags"}, env=env_lit, fragment="QF_BV", require_bool=True) is not None

    eb_tp = ExprBuilder()
    eb_tp.eq(
        eb_tp.ite(
            eb_tp.var("c1"),
            eb_tp.const(tuple_val(enum_val("A"), int_val(1))),
            eb_tp.const(tuple_val(enum_val("B"), int_val(2))),
        ),
        eb_tp.var("pair_p"),
    )
    assert co_lit.compile_expr(eb_tp.build(), {"c1", "pair_p"}, env=env_lit, require_bool=True) is not None

    # Invalid unchosen enum branch must still raise FragmentViolationError (and return None in finite_eval).
    eb_bad_branch = ExprBuilder()
    eb_bad_branch.eq(
        eb_bad_branch.var("mode"),
        eb_bad_branch.ite(eb_bad_branch.var("c1"), eb_bad_branch.enum_const("LOW"), eb_bad_branch.enum_const("BOGUS")),
    )
    dag_bad_branch = eb_bad_branch.build()
    with pytest.raises(FragmentViolationError):
        co_lit.compile_expr(dag_bad_branch, {"c1", "mode"}, env=env_lit, require_bool=True)
    assert _eval_finite_expr_dag(co_lit, dag_bad_branch, d_idx, (("b", True), ("b", True), ("e", "LOW"))) is None

    # Untyped ExprIte at root without expected_sort_tag must fail cleanly.
    eb_root_ite = ExprBuilder()
    eb_root_ite.ite(eb_root_ite.var("c1"), eb_root_ite.enum_const("LOW"), eb_root_ite.enum_const("HIGH"))
    dag_root_ite = eb_root_ite.build()
    with pytest.raises(FragmentViolationError):
        co_lit.compile_expr(dag_root_ite, {"c1"}, env=env_lit, require_bool=False)
    assert _eval_finite_expr_dag(co_lit, dag_root_ite, d_idx, (("b", True), ("b", True), ("e", "LOW"))) is None

    # 2. infer_smt_fragment & full ergonomic builders end-to-end (P = I * R + enum ExprIte + make_port_set_knob).
    ports_phys = [
        port_decl("i", real_sort(nonnegative=True)),
        port_decl("r", real_sort(strictly_positive=True)),
        port_decl("p", real_sort(nonnegative=True)),
        port_decl("high", bool_sort()),
        port_decl("regime", enum_sort(["SAFE", "OVERLOAD"])),
    ]
    eb_pow = ExprBuilder()
    eb_pow.eq(eb_pow.var("p"), eb_pow.mul(eb_pow.var("i"), eb_pow.var("r")))
    dag_pow = eb_pow.build()
    assert infer_smt_fragment(dag_pow, ports_phys) == "QF_NRA"

    eb_lin_r = ExprBuilder()
    eb_lin_r.eq(eb_lin_r.var("p"), eb_lin_r.add(eb_lin_r.var("i"), eb_lin_r.real_const(1)))
    assert infer_smt_fragment(eb_lin_r.build(), ports_phys) == "QF_LRA"

    eb_bv_frag = ExprBuilder()
    eb_bv_frag.eq(eb_bv_frag.var("flags"), eb_bv_frag.bitset_const([1]))
    assert infer_smt_fragment(eb_bv_frag.build()) == "QF_BV"

    eb_reg = ExprBuilder()
    eb_reg.iff(eb_reg.var("high"), eb_reg.gt(eb_reg.var("p"), eb_reg.real_const(10)))
    dag_hi = eb_reg.build()

    eb_mode = ExprBuilder()
    eb_mode.eq(
        eb_mode.var("regime"),
        eb_mode.ite(eb_mode.var("high"), eb_mode.enum_const("OVERLOAD"), eb_mode.enum_const("SAFE")),
    )
    dag_mode = eb_mode.build()

    # Also exercise helper constructors noop_edit_decl, comp_delete_edit_decl, reporting_edit_decl, ext_rel, port_set_edit_decl.
    _ = (
        int_sort(0, 5),
        symbolic_param_sort("sym_k", 3),
        noop_edit_decl("no_op_helper"),
        comp_delete_edit_decl("del_helper", ["k_pow"]),
        reporting_edit_decl("rep_helper", ["k_mode"], reported_port_id="regime", source_port_id="high"),
        ext_rel([[True, "SAFE"]]),
        port_set_edit_decl("ps_helper", "k_in_i", "i", [real_val(2)]),
    )

    def _mk_phys_org(oid: str, pref: str) -> OrganizationIR:
        c_i, ed_i_hi, rel_i_hi = make_port_set_knob(
            pref + "in_i",
            "i",
            "set_i_hi",
            [real_val(5)],
            baseline_values=[real_val(1)],
            smt_fragment="QF_LRA",
        )
        c_r = comp_decl(pref + "in_r", ["r"])
        c_pow = comp_decl(pref + "pow_law", ["i", "r", "p"])
        c_hi = comp_decl(pref + "hi_det", ["p", "high"])
        c_mode = comp_decl(pref + "mode_sel", ["high", "regime"])
        return OrganizationIR(
            org_id=oid,
            ports=ports_phys,
            components=[c_i, c_r, c_pow, c_hi, c_mode],
            boundaries=["b0"],
            identity_edit="id",
            edits=[identity_edit_decl("id"), ed_i_hi],
            compose_table=[],
            relations=[
                *rel_i_hi,
                rel_entry(pref + "in_r", ext_rel([[real_val(3)]])),
                rel_entry(pref + "pow_law", smt_rel(dag_pow, port_sorts=ports_phys)),
                rel_entry(pref + "hi_det", smt_rel(dag_hi, port_sorts=ports_phys)),
                rel_entry(pref + "mode_sel", smt_rel(dag_mode, port_sorts=ports_phys)),
            ],
        )

    co_pd = validate_static_and_algebra(_mk_phys_org("D_phys", ""))
    co_pe = validate_static_and_algebra(_mk_phys_org("E_phys", "k_"))
    pairs_phys = [("id", "b0"), ("set_i_hi", "b0")]
    q_phys = QuestionIR(
        question_id="q_phys",
        org_handle="D_phys",
        baseline_boundary="b0",
        contract_pairs=pairs_phys,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["regime"], partition_map=None),
        obligations_O=[],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    tr_phys = TransportIR(
        transport_id="tr_phys",
        src_org_id="D_phys",
        dst_org_id="E_phys",
        tau=[EditMapEntry(src_edit=eid, dst_edit=eid) for eid, _ in pairs_phys],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_" + cid, target_comps=[cid])
            for cid in ("in_i", "in_r", "pow_law", "hi_det", "mode_sel")
        ],
        pi=[port_map(pd.port_id) for pd in ports_phys],
    )
    cand_phys = CandidateAccountIR(
        candidate_id="cand_phys",
        question_handle="q_phys",
        model_org=co_pe.org,
        transport=tr_phys,
        active_gamma=["k_in_i", "k_in_r", "k_pow_law", "k_hi_det", "k_mode_sel"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_phys = check_account(co_pd, co_pe, q_phys, cand_phys)
    assert v_phys.status == "certified", f"Ergonomic P=I*R+enum-ite failed: {v_phys.details_json}"

    # Verify PortMapEntry.expr_map also compiles and certifies untyped ExprIte over enum_const.
    eb_pm = ExprBuilder()
    eb_pm.ite(eb_pm.var("high"), eb_pm.enum_const("OVERLOAD"), eb_pm.enum_const("SAFE"))
    pm_ite = port_map("regime", ["high"], expr_map=eb_pm.build())
    assert pm_ite.expr_map is not None
    compiled_pm_ite = co_pe.compile_expr(
        pm_ite.expr_map,
        {"high"},
        env=co_pe.make_fresh_port_env("pm")[0],
        expected_sort_tag=co_pe._port_sort_to_tag(co_pe.ports["regime"].sort),
    )
    assert compiled_pm_ite is not None
    q_phys_pm = q_phys.model_copy(
        update={
            "question_id": "q_phys_pm",
            "query": QProd(kind="production", target_ports=["high"], partition_map=None),
        }
    )
    tr_phys_pm = tr_phys.model_copy(
        update={
            "transport_id": "tr_phys_ite_pm",
            "pi": [port_map("i"), port_map("r"), port_map("p"), port_map("high"), pm_ite],
        }
    )
    cand_phys_pm = cand_phys.model_copy(
        update={
            "candidate_id": "cand_phys_pm",
            "question_handle": "q_phys_pm",
            "transport": tr_phys_pm,
        }
    )
    v_phys_pm = check_account(co_pd, co_pe, q_phys_pm, cand_phys_pm)
    assert v_phys_pm.status == "certified", f"PortMapEntry ExprIte failed: {v_phys_pm.details_json}"

    # 3. Verify actionable diagnostic hints on PortSetCylinderError, FragmentViolationError, and NC-2b.
    with pytest.raises(PortSetCylinderError, match="make_port_set_knob"):
        bad_cyl = OrganizationIR(
            org_id="Bad_cyl",
            ports=[port_decl("x", bool_sort()), port_decl("y", bool_sort())],
            components=[comp_decl("pair_c", ["x", "y"])],
            boundaries=["b0"],
            identity_edit="id",
            edits=[
                identity_edit_decl("id"),
                EditDecl(
                    edit_id="set_x",
                    repl=["pair_c"],
                    edit_tag=EditPortSetTag(
                        kind="port_set",
                        port_id="x",
                        assigned_comp_id="pair_c",
                        target_values=[bool_val(True)],
                    ),
                ),
            ],
            compose_table=[],
            relations=[
                rel_entry("pair_c", full_rel()),
                rel_entry(
                    "pair_c",
                    sym_finite_rel(
                        (lambda b: (b.and_(b.eq(b.var("x"), b.bool_const(True)), b.eq(b.var("y"), b.bool_const(True))), b.build())[1])(
                            ExprBuilder()
                        )
                    ),
                    edit_id="set_x",
                ),
            ],
        )
        validate_static_and_algebra(bad_cyl)

    with pytest.raises(FragmentViolationError, match="QF_NRA"):
        bad_mul = OrganizationIR(
            org_id="Bad_mul",
            ports=ports_phys[:3],
            components=[comp_decl("c", ["i", "r", "p"])],
            boundaries=["b0"],
            identity_edit="id",
            edits=[identity_edit_decl("id")],
            compose_table=[],
            relations=[rel_entry("c", SMTRel(kind="smt_rel", fragment="QF_LRA", expr=dag_pow))],
        )
        validate_static_and_algebra(bad_mul)

    eb_ir = ExprBuilder()
    eb_ir.eq(eb_ir.var("k"), eb_ir.int_const(1))
    with pytest.raises(FragmentViolationError, match="SymFiniteRel.*QF_LIA"):
        bad_sym = OrganizationIR(
            org_id="Bad_sym",
            ports=[port_decl("k", symbolic_param_sort("alpha", 4))],
            components=[comp_decl("c", ["k"])],
            boundaries=["b0"],
            identity_edit="id",
            edits=[identity_edit_decl("id")],
            compose_table=[],
            relations=[rel_entry("c", SMTRel(kind="smt_rel", fragment="QF_LRA", expr=eb_ir.build()))],
        )
        validate_static_and_algebra(bad_sym)

    # Trigger NC-2b with no non-queried auxiliary ports and assert Guidance: hint.
    eb_qonly0 = ExprBuilder()
    eb_qonly0.eq(eb_qonly0.var("y"), eb_qonly0.bool_const(False))
    eb_qonly1 = ExprBuilder()
    eb_qonly1.eq(eb_qonly1.var("y"), eb_qonly1.bool_const(True))
    d_nc = OrganizationIR(
        org_id="D_nc_hint",
        ports=[port_decl("x", bool_sort()), port_decl("y", bool_sort())],
        components=[comp_decl("cx", ["x"]), comp_decl("cy", ["x", "y"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), rel_replace_edit_decl("T1", ["cx"])],
        compose_table=[],
        relations=[
            rel_entry("cx", sym_finite_rel(_bool_eq_const_dag("x", False))),
            rel_entry("cx", sym_finite_rel(_bool_eq_const_dag("x", True)), edit_id="T1"),
            rel_entry("cy", sym_finite_rel(_bool_iff_dag("y", "x"))),
        ],
    )
    e_nc = OrganizationIR(
        org_id="E_nc_hint",
        ports=[port_decl("x", bool_sort()), port_decl("y", bool_sort())],
        components=[comp_decl("k_y", ["y"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), rel_replace_edit_decl("T1", ["k_y"])],
        compose_table=[],
        relations=[
            rel_entry("k_y", sym_finite_rel(eb_qonly0.build())),
            rel_entry("k_y", sym_finite_rel(eb_qonly1.build()), edit_id="T1"),
        ],
    )
    co_ncd = validate_static_and_algebra(d_nc)
    co_nce = validate_static_and_algebra(e_nc)
    v_nc_hint = eval_noncircular(
        co_ncd,
        co_nce,
        QuestionIR(
            question_id="q_nc_hint",
            org_handle="D_nc_hint",
            baseline_boundary="b0",
            contract_pairs=[("id", "b0"), ("T1", "b0")],
            scope_exclusions=[],
            query=QProd(kind="production", target_ports=["y"], partition_map=None),
            obligations_O=[],
            contract_provenance="declared",
            inferred_respect="production",
            cfs_semantics_mode="strengthened_v1",
        ),
        CandidateAccountIR(
            candidate_id="cand_nc_hint",
            question_handle="q_nc_hint",
            model_org=e_nc,
            transport=TransportIR(
                transport_id="tr_nc_hint",
                src_org_id="D_nc_hint",
                dst_org_id="E_nc_hint",
                tau=[EditMapEntry(src_edit="id", dst_edit="id"), EditMapEntry(src_edit="T1", dst_edit="T1")],
                sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
                lam=[AnchorMapEntry(model_comp="k_y", target_comps=["cx", "cy"])],
                pi=[port_map("y")],
            ),
            active_gamma=["k_y"],
            subnetwork_background=[],
            assembly_background=[],
            boundary_ans_ports_e=[],
            author_boundary_tag="inside_beta",
            cfs_semantics_mode="strengthened_v1",
        ),
    )
    assert v_nc_hint.status == "refuted"
    assert isinstance(v_nc_hint.counterexample, NonCircularityDefect)
    assert v_nc_hint.counterexample.failed_clause == "NC-2b"
    assert "Guidance:" in v_nc_hint.counterexample.reason


def test_post_m3_finite_fast_path_cliffs_eliminated() -> None:
    """Milestone 3A: 9-port, card-17, SymFiniteRel, 2048-state, and ExprDAG pi use finite tables."""
    caps = KernelResourceCaps()

    # 1. 9 Boolean ports (2^9 = 512 <= 4096) qualifies for finite fast path.
    ports_9 = [port_decl(f"p{i}", bool_sort()) for i in range(9)]
    comps_9 = [comp_decl("c0", ["p0"])] + [
        comp_decl(f"c{i}", [f"p{i - 1}", f"p{i}"]) for i in range(1, 9)
    ]
    rels_9_base = [
        rel_entry("c0", ext_rel([[False]])),
        rel_entry("c0", ext_rel([[True]]), edit_id="T1"),
    ] + [
        rel_entry(f"c{i}", ext_rel([[False, False], [True, True]])) for i in range(1, 9)
    ]
    org_9d = OrganizationIR(
        org_id="D_9bool",
        ports=ports_9,
        components=comps_9,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), port_set_edit_decl("T1", "c0", "p0", [True])[0]],
        compose_table=[],
        relations=rels_9_base,
    )
    org_9e = org_9d.model_copy(update={"org_id": "E_9bool"})
    co_9d = validate_static_and_algebra(org_9d)
    co_9e = validate_static_and_algebra(org_9e)
    tr_9 = make_transport(org_9d, org_9e)
    q_9 = make_question("q_9", org_9d, ["p8"])
    cand_9 = make_candidate_account(org_9e, tr_9, q_9)
    assert can_use_finite_single_org(co_9d, caps) is True
    assert can_use_finite_table_eval(co_9d, co_9e, tr_9, caps) is True
    assert (
        try_finite_f2_pairs(
            co_9d,
            co_9e,
            tr_9,
            [c.comp_id for c in org_9e.components],
            [p.port_id for p in org_9e.ports],
            q_9.contract_pairs,
            {"id": "id", "T1": "T1"},
            {"b0": "b0"},
            caps,
        )
        == (True, None, None)
    )
    assert check_account(
        co_9d, co_9e, q_9, cand_9, caps=caps, indices=default_indices(), require_scope_exclusions=False
    ).status == "certified"

    # 2. SymbolicParamSort(card=17 <= 64) qualifies for finite fast path.
    eb_sym0 = ExprBuilder()
    eb_sym0.eq(eb_sym0.var("k"), eb_sym0.int_const(0))
    eb_sym1 = ExprBuilder()
    eb_sym1.eq(eb_sym1.var("k"), eb_sym1.int_const(1))
    eb_ymap = ExprBuilder()
    eb_ymap.iff(eb_ymap.var("y"), eb_ymap.eq(eb_ymap.var("k"), eb_ymap.int_const(0)))
    org_sd = OrganizationIR(
        org_id="D_sym17",
        ports=[port_decl("k", symbolic_param_sort("alpha", 17)), port_decl("y", bool_sort())],
        components=[comp_decl("ck", ["k"]), comp_decl("cy", ["k", "y"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), rel_replace_edit_decl("T1", ["ck"])],
        compose_table=[],
        relations=[
            rel_entry("ck", sym_finite_rel(eb_sym0.build())),
            rel_entry("ck", sym_finite_rel(eb_sym1.build()), edit_id="T1"),
            rel_entry("cy", sym_finite_rel(eb_ymap.build())),
        ],
    )
    org_se = org_sd.model_copy(update={"org_id": "E_sym17"})
    co_sd = validate_static_and_algebra(org_sd)
    co_se = validate_static_and_algebra(org_se)
    tr_s = make_transport(org_sd, org_se)
    q_s = make_question("q_sym17", org_sd, ["y"])
    assert can_use_finite_single_org(co_sd, caps) is True
    assert can_use_finite_table_eval(co_sd, co_se, tr_s, caps) is True
    assert (
        try_finite_f2_pairs(
            co_sd,
            co_se,
            tr_s,
            ["ck", "cy"],
            ["k", "y"],
            q_s.contract_pairs,
            {"id": "id", "T1": "T1"},
            {"b0": "b0"},
            caps,
        )
        == (True, None, None)
    )

    # 3. SymFiniteRel-only 6-Boolean-port org qualifies across F2, QF, and NC finite paths.
    ports_6 = [port_decl(f"s{i}", bool_sort()) for i in range(6)]
    comps_6 = [comp_decl("c0", ["s0"])] + [
        comp_decl(f"c{i}", [f"s{i - 1}", f"s{i}"]) for i in range(1, 6)
    ]
    rels_6 = [
        rel_entry("c0", sym_finite_rel(_bool_eq_const_dag("s0", False))),
        rel_entry("c0", sym_finite_rel(_bool_eq_const_dag("s0", True)), edit_id="T1"),
    ] + [
        rel_entry(f"c{i}", sym_finite_rel(_bool_iff_dag(f"s{i - 1}", f"s{i}")))
        for i in range(1, 6)
    ]
    org_6d = OrganizationIR(
        org_id="D_sym6",
        ports=ports_6,
        components=comps_6,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), rel_replace_edit_decl("T1", ["c0"])],
        compose_table=[],
        relations=rels_6,
    )
    org_6e = org_6d.model_copy(update={"org_id": "E_sym6"})
    co_6d = validate_static_and_algebra(org_6d)
    co_6e = validate_static_and_algebra(org_6e)
    tr_6 = make_transport(org_6d, org_6e)
    q_6 = make_question("q_6", org_6d, ["s5"])
    cand_6 = make_candidate_account(org_6e, tr_6, q_6)
    assert can_use_finite_single_org(co_6d, caps) is True
    assert (
        try_finite_f2_pairs(
            co_6d,
            co_6e,
            tr_6,
            [c.comp_id for c in org_6e.components],
            [p.port_id for p in org_6e.ports],
            q_6.contract_pairs,
            {"id": "id", "T1": "T1"},
            {"b0": "b0"},
            caps,
        )
        == (True, None, None)
    )
    qf_6 = try_finite_query_fidelity(
        co_6d,
        co_6e,
        q_6,
        cand_6,
        cand_6.active_gamma,
        [p.port_id for p in org_6e.ports],
        ["s5"],
        "strengthened_v1",
        caps,
        True,
    )
    assert qf_6 is not None and qf_6[0] is True
    nc_6 = try_finite_eval_noncircular_answers(
        co_6d,
        co_6e,
        q_6,
        cand_6,
        cand_6.active_gamma,
        [p.port_id for p in org_6e.ports],
        ["s5"],
        caps,
    )
    assert nc_6 is not None and nc_6[0] is True

    # 4. 2048-state Boolean chain (2^11 = 2048 <= 4096) qualifies for finite QF and NC.
    ports_11 = [port_decl(f"b{i}", bool_sort()) for i in range(11)]
    comps_11 = [comp_decl("c0", ["b0"])] + [
        comp_decl(f"c{i}", [f"b{i - 1}", f"b{i}"]) for i in range(1, 11)
    ]
    rels_11 = [
        rel_entry("c0", ext_rel([[False]])),
        rel_entry("c0", ext_rel([[True]]), edit_id="T1"),
    ] + [
        rel_entry(f"c{i}", ext_rel([[False, False], [True, True]])) for i in range(1, 11)
    ]
    org_11d = OrganizationIR(
        org_id="D_2048",
        ports=ports_11,
        components=comps_11,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), port_set_edit_decl("T1", "c0", "b0", [True])[0]],
        compose_table=[],
        relations=rels_11,
    )
    org_11e = org_11d.model_copy(update={"org_id": "E_2048"})
    co_11d = validate_static_and_algebra(org_11d)
    co_11e = validate_static_and_algebra(org_11e)
    tr_11 = make_transport(org_11d, org_11e)
    q_11 = make_question("q_11", org_11d, ["b10"])
    cand_11 = make_candidate_account(org_11e, tr_11, q_11)
    qf_11 = try_finite_query_fidelity(
        co_11d,
        co_11e,
        q_11,
        cand_11,
        cand_11.active_gamma,
        [p.port_id for p in org_11e.ports],
        ["b10"],
        "strengthened_v1",
        caps,
        True,
    )
    assert qf_11 is not None and qf_11[0] is True
    nc_11 = try_finite_eval_noncircular_answers(
        co_11d,
        co_11e,
        q_11,
        cand_11,
        cand_11.active_gamma,
        [p.port_id for p in org_11e.ports],
        ["b10"],
        caps,
    )
    assert nc_11 is not None and nc_11[0] is True

    # 5. Non-trivial discrete ExprDAG in PortMapEntry.expr_map works on finite fast path.
    eb_xor = ExprBuilder()
    eb_xor.iff(eb_xor.var("y_d"), eb_xor.xor(eb_xor.var("x1"), eb_xor.var("x2")))
    eb_eq = ExprBuilder()
    eb_eq.iff(eb_eq.var("y_e"), eb_eq.eq(eb_eq.var("x1"), eb_eq.var("x2")))
    eb_not_yd = ExprBuilder()
    eb_not_yd.not_(eb_not_yd.var("y_d"))

    kx_d, ed_x1_d, kx_rels_d = make_port_set_knob("kx", "x1", "T1", [True], baseline_values=[False])
    kx_e, ed_x1_e, kx_rels_e = make_port_set_knob("kx", "x1", "T1", [True], baseline_values=[False])
    org_xd = OrganizationIR(
        org_id="D_pi_dag",
        ports=[port_decl("x1", bool_sort()), port_decl("x2", bool_sort()), port_decl("y_d", bool_sort())],
        components=[kx_d, comp_decl("cx2", ["x2"]), comp_decl("cy", ["x1", "x2", "y_d"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), ed_x1_d],
        compose_table=[],
        relations=kx_rels_d + [
            rel_entry("cx2", sym_finite_rel(_bool_eq_const_dag("x2", True))),
            rel_entry("cy", sym_finite_rel(eb_xor.build())),
        ],
    )
    org_xe = OrganizationIR(
        org_id="E_pi_dag",
        ports=[port_decl("x1", bool_sort()), port_decl("x2", bool_sort()), port_decl("y_e", bool_sort())],
        components=[kx_e, comp_decl("cx2", ["x2"]), comp_decl("cy", ["x1", "x2", "y_e"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), ed_x1_e],
        compose_table=[],
        relations=kx_rels_e + [
            rel_entry("cx2", sym_finite_rel(_bool_eq_const_dag("x2", True))),
            rel_entry("cy", sym_finite_rel(eb_eq.build())),
        ],
    )
    co_xd = validate_static_and_algebra(org_xd)
    co_xe = validate_static_and_algebra(org_xe)
    tr_x = make_transport(
        org_xd,
        org_xe,
        pi={"x1": "x1", "x2": "x2", "y_e": eb_not_yd.build()},
    )
    q_x = make_question("q_pi_dag", org_xd, ["y_d"])
    cand_x = make_candidate_account(org_xe, tr_x, q_x)
    assert can_use_finite_table_eval(co_xd, co_xe, tr_x, caps) is True
    assert (
        try_finite_f2_pairs(
            co_xd,
            co_xe,
            tr_x,
            [c.comp_id for c in org_xe.components],
            ["x1", "x2", "y_e"],
            q_x.contract_pairs,
            {"id": "id", "T1": "T1"},
            {"b0": "b0"},
            caps,
        )
        == (True, None, None)
    )
    qf_x = try_finite_query_fidelity(
        co_xd,
        co_xe,
        q_x,
        cand_x,
        cand_x.active_gamma,
        ["x1", "x2", "y_e"],
        ["y_e"],
        "strengthened_v1",
        caps,
        True,
    )
    assert qf_x is not None and qf_x[0] is True
    assert (
        check_account(
            co_xd, co_xe, q_x, cand_x, caps=caps, indices=default_indices(), require_scope_exclusions=False
        ).status
        == "certified"
    )


def test_post_m3_coupled_f1_stage4_witness_subst_and_bounded_int_scaling() -> None:
    """Milestone 3B: Coupled Stage-4 QF witness-port substitution and bounded-Int MBQI fallback."""
    def _step_dag(p_in: str, p_out: str, delta: int) -> ExprDAG:
        eb = ExprBuilder()
        eb.eq(eb.var(p_out), eb.add(eb.var(p_in), eb.int_const(delta)))
        return eb.build()

    def _diamond_dag(p0: str, p1: str, p2: str, delta: int) -> ExprDAG:
        eb = ExprBuilder()
        c1 = eb.eq(eb.var(p1), eb.add(eb.var(p0), eb.int_const(delta)))
        c2 = eb.eq(eb.var(p2), eb.add(eb.var(p0), eb.int_const(2 * delta)))
        eb.and_(c1, c2)
        return eb.build()

    # 1. Coupled 13-component QF_LIA diamond certifies fast via stage4_qf_witness_subst.
    n_c = 13
    d_ports = [port_decl(f"x{i}", int_sort()) for i in range(n_c + 1)]
    e_ports = [port_decl(f"y{i}", int_sort()) for i in range(n_c + 1)]
    d_comps = []
    e_comps = []
    d_rels = []
    e_rels = []
    for i in range(n_c):
        if i + 2 <= n_c and i % 2 == 0:
            d_comps.append(comp_decl(f"dc{i}", [f"x{i}", f"x{i+1}", f"x{i+2}"]))
            e_comps.append(comp_decl(f"ec{i}", [f"y{i}", f"y{i+1}", f"y{i+2}"]))
            d_rels.append(rel_entry(f"dc{i}", smt_rel(_diamond_dag(f"x{i}", f"x{i+1}", f"x{i+2}", 1), "QF_LIA")))
            e_rels.append(rel_entry(f"ec{i}", smt_rel(_diamond_dag(f"y{i}", f"y{i+1}", f"y{i+2}", 1), "QF_LIA")))
        else:
            d_comps.append(comp_decl(f"dc{i}", [f"x{i}", f"x{i+1}"]))
            e_comps.append(comp_decl(f"ec{i}", [f"y{i}", f"y{i+1}"]))
            d_rels.append(rel_entry(f"dc{i}", smt_rel(_step_dag(f"x{i}", f"x{i+1}", 1), "QF_LIA")))
            e_rels.append(rel_entry(f"ec{i}", smt_rel(_step_dag(f"y{i}", f"y{i+1}", 1), "QF_LIA")))

    org_13d = OrganizationIR(
        org_id="D_lia13",
        ports=d_ports,
        components=d_comps,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=d_rels,
    )
    org_13e = OrganizationIR(
        org_id="E_lia13",
        ports=e_ports,
        components=e_comps,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=e_rels,
    )
    co_13d = validate_static_and_algebra(org_13d)
    co_13e = validate_static_and_algebra(org_13e)
    tr_13 = make_transport(
        org_13d,
        org_13e,
        lam={f"ec{i}": [f"dc{i}"] for i in range(n_c)},
        pi={f"y{i}": f"x{i}" for i in range(n_c + 1)},
    )
    t0 = time.perf_counter()
    v_13 = verify_f1_portfolio(
        co_13d,
        co_13e,
        tr_13,
        [f"ec{i}" for i in range(n_c)],
        [("id", "b0")],
        caps=KernelResourceCaps(per_call_timeout_ms=3000, per_loop_timeout_ms=5000),
        indices=default_indices(),
    )
    dt_ms = (time.perf_counter() - t0) * 1000.0
    det_13 = json.loads(v_13.details_json)
    assert v_13.status == "certified"
    assert "stage4_qf_witness_subst" in det_13["stages_used"]
    assert dt_ms < 2000.0

    # 2. Defective 3-component constraint inside a 9-component QF_LIA cluster passes Stages 1-2 and refutes at size 3.
    def _hub_int_dag(p1: str, p2: str) -> ExprDAG:
        eb = ExprBuilder()
        eb.and_(eb.le(eb.var(p1), eb.int_const(2)), eb.le(eb.var(p2), eb.int_const(1)))
        return eb.build()

    eb_bg_sum = ExprBuilder()
    eb_bg_sum.and_(
        eb_bg_sum.le(eb_bg_sum.var("w_ext"), eb_bg_sum.int_const(1)),
        eb_bg_sum.le(
            eb_bg_sum.add(eb_bg_sum.var("w0"), eb_bg_sum.add(eb_bg_sum.var("w1"), eb_bg_sum.var("w2"))),
            eb_bg_sum.add(eb_bg_sum.int_const(4), eb_bg_sum.var("w_ext")),
        ),
    )
    d_ports9 = [port_decl(f"u{i}", int_sort()) for i in range(9)] + [port_decl("u_hub", int_sort())]
    e_ports9 = [port_decl(f"w{i}", int_sort()) for i in range(9)] + [
        port_decl("w_hub", int_sort()),
        port_decl("w_ext", int_sort()),
    ]
    d_comps9 = [comp_decl(f"j{i}", [f"u{i}", "u_hub"]) for i in range(9)]
    e_comps9 = [comp_decl(f"k{i}", [f"w{i}", "w_hub"]) for i in range(9)] + [
        comp_decl("k_bg", ["w0", "w1", "w2", "w_ext"])
    ]
    d_rels9 = [
        rel_entry(f"j{i}", smt_rel(_hub_int_dag(f"u{i}", "u_hub"), "QF_LIA")) for i in range(9)
    ]
    e_rels9 = [
        rel_entry(f"k{i}", smt_rel(_hub_int_dag(f"w{i}", "w_hub"), "QF_LIA")) for i in range(9)
    ] + [rel_entry("k_bg", smt_rel(eb_bg_sum.build(), "QF_LIA"))]
    org_bad_d = OrganizationIR(
        org_id="D_lia9_bad",
        ports=d_ports9,
        components=d_comps9,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=d_rels9,
    )
    org_bad_e = OrganizationIR(
        org_id="E_lia9_bad",
        ports=e_ports9,
        components=e_comps9,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=e_rels9,
    )
    tr_bad = make_transport(
        org_bad_d,
        org_bad_e,
        lam={f"k{i}": [f"j{i}"] for i in range(9)},
        pi={**{f"w{i}": f"u{i}" for i in range(9)}, "w_hub": "u_hub"},
    )
    v_bad = verify_f1_portfolio(
        validate_static_and_algebra(org_bad_d),
        validate_static_and_algebra(org_bad_e),
        tr_bad,
        [f"k{i}" for i in range(9)],
        [("id", "b0")],
        subnetwork_background=["k_bg"],
        caps=KernelResourceCaps(per_call_timeout_ms=3000, per_loop_timeout_ms=5000),
        indices=default_indices(),
    )
    det_bad = json.loads(v_bad.details_json)
    assert v_bad.status == "refuted"
    assert det_bad["exposure_complete"] is True
    assert set(det_bad["minimal_subset"]) == {"k0", "k1", "k2"}

    # 3. Non-substitutable pi over bounded IntSort(0, 2) falls back to stage4_finite_mbqi.
    eb_sum_d = ExprBuilder()
    eb_sum_d.eq(eb_sum_d.var("x1"), eb_sum_d.add(eb_sum_d.var("xa"), eb_sum_d.var("xb")))
    eb_sum_pi = ExprBuilder()
    eb_sum_pi.add(eb_sum_pi.var("xa"), eb_sum_pi.var("xb"))

    d_bd_ports = [port_decl("xa", int_sort(0, 2)), port_decl("xb", int_sort(0, 2))] + [
        port_decl(f"x{i}", int_sort(0, 2)) for i in range(1, 8)
    ]
    e_bd_ports = [port_decl(f"y{i}", int_sort(0, 2)) for i in range(8)]
    d_bd_comps = [comp_decl("dc0", ["xa", "xb", "x1"])] + [
        comp_decl(f"dc{i}", [f"x{i}", f"x{i+1}"]) for i in range(1, 7)
    ]
    def _eq_int_dag(a: str, b: str) -> ExprDAG:
        eb = ExprBuilder()
        eb.eq(eb.var(a), eb.var(b))
        return eb.build()

    e_bd_comps = [comp_decl(f"ec{i}", [f"y{i}", f"y{i+1}"]) for i in range(7)]
    d_bd_rels = [rel_entry("dc0", smt_rel(eb_sum_d.build(), "QF_LIA"))] + [
        rel_entry(f"dc{i}", smt_rel(_eq_int_dag(f"x{i}", f"x{i+1}"), "QF_LIA")) for i in range(1, 7)
    ]
    e_bd_rels = [
        rel_entry(f"ec{i}", smt_rel(_eq_int_dag(f"y{i}", f"y{i+1}"), "QF_LIA")) for i in range(7)
    ]
    org_bd_d = OrganizationIR(
        org_id="D_bd_int",
        ports=d_bd_ports,
        components=d_bd_comps,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=d_bd_rels,
    )
    org_bd_e = OrganizationIR(
        org_id="E_bd_int",
        ports=e_bd_ports,
        components=e_bd_comps,
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=e_bd_rels,
    )
    pi_bd: dict[str, PortMapEntry | ExprDAG | str] = {"y0": eb_sum_pi.build()}
    for i in range(1, 8):
        pi_bd[f"y{i}"] = f"x{i}"
    tr_bd = make_transport(
        org_bd_d,
        org_bd_e,
        lam={f"ec{i}": [f"dc{i}"] for i in range(7)},
        pi=pi_bd,
    )
    v_bd = verify_f1_portfolio(
        validate_static_and_algebra(org_bd_d),
        validate_static_and_algebra(org_bd_e),
        tr_bd,
        [f"ec{i}" for i in range(7)],
        [("id", "b0")],
        caps=KernelResourceCaps(per_call_timeout_ms=3000, per_loop_timeout_ms=5000),
        indices=default_indices(),
    )
    det_bd = json.loads(v_bd.details_json)
    assert v_bd.status == "certified"
    assert "stage4_finite_mbqi" in det_bd["stages_used"]


def test_post_m4_high_level_question_transport_account_builders_and_transcendental_hint() -> None:
    """Milestone 4: High-level assembly builders, NC-3 knob promotion, and transcendental hints."""
    ports = [
        port_decl("mode", enum_sort(["fast", "safe"])),
        port_decl("x", real_sort()),
        port_decl("y", real_sort()),
    ]
    eb_mode = ExprBuilder()
    eb_mode.eq(eb_mode.var("mode"), eb_mode.enum_const("fast"))
    eb_law = ExprBuilder()
    is_fast = eb_law.eq(eb_law.var("mode"), eb_law.enum_const("fast"))
    sq_expr = eb_law.mul(eb_law.var("x"), eb_law.var("x"))
    lin_expr = eb_law.mul(eb_law.real_const(2), eb_law.var("x"))
    eb_law.eq(eb_law.var("y"), eb_law.ite(is_fast, sq_expr, lin_expr))
    law_dag = eb_law.build()

    kx_d, ed_hi_d, kx_rels_d = make_port_set_knob(
        "k_x", "x", "T_hi", [real_val(3)], baseline_values=[real_val(1)], smt_fragment="QF_NRA"
    )
    kx_e, ed_hi_e, kx_rels_e = make_port_set_knob(
        "k_x", "x", "T_hi", [real_val(3)], baseline_values=[real_val(1)], smt_fragment="QF_NRA"
    )
    excl_edit = noop_edit_decl("T_excl")
    org_d = OrganizationIR(
        org_id="D_m4",
        ports=ports,
        components=[kx_d, comp_decl("c_mode", ["mode"]), comp_decl("c_mech", ["mode", "x", "y"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), ed_hi_d, excl_edit],
        compose_table=[],
        relations=kx_rels_d + [
            rel_entry("c_mode", smt_rel(eb_mode.build(), port_sorts=ports)),
            rel_entry("c_mech", smt_rel(law_dag, port_sorts=ports)),
        ],
    )
    org_e = OrganizationIR(
        org_id="E_m4",
        ports=ports,
        components=[kx_e, comp_decl("c_mode", ["mode"]), comp_decl("c_mech", ["mode", "x", "y"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id"), ed_hi_e],
        compose_table=[],
        relations=kx_rels_e + [
            rel_entry("c_mode", smt_rel(eb_mode.build(), port_sorts=ports)),
            rel_entry("c_mech", smt_rel(law_dag, port_sorts=ports)),
        ],
    )

    # make_question auto-completes ("id", "b0"), infers production respect, and auto-excludes T_excl.
    q = make_question(
        "q_m4",
        org_d,
        ["y"],
        contract_pairs=[("T_hi", "b0")],
        auto_exclude_other_edits=True,
    )
    assert ("id", "b0") in q.contract_pairs
    assert q.inferred_respect == "production"
    assert [se.edit_id for se in q.scope_exclusions] == ["T_excl"]
    assert scope_exclusion("T_excl").reason_kind == "formal_scope"

    tr = make_transport(org_d, org_e)
    # Intentionally pass active_gamma omitting k_x to verify make_candidate_account promotes it for NC-3.
    cand = make_candidate_account(org_e, tr, q, active_gamma=["c_mech"])
    assert "k_x" in cand.active_gamma
    assert "c_mode" in cand.assembly_background

    v_acc = check_account(
        validate_static_and_algebra(org_d),
        validate_static_and_algebra(org_e),
        q,
        cand,
        indices=default_indices(),
    )
    assert v_acc.status == "certified"

    # AlgebraicReparamDecl helper & transcendental operator hint on unsupported ops (sin).
    reparam = algebraic_reparam("y = exp(x)", "u_exp")
    assert reparam.auxiliary_port_id == "u_exp"
    bad_dag = ExprDAG(
        nodes=[
            ExprVar(kind="var", port_id="x"),
            ExprUnOp.model_construct(kind="unop", op="sin", arg=0),
        ],
        root_idx=1,
    )
    bad_org = OrganizationIR(
        org_id="D_bad_trig",
        ports=[port_decl("x", real_sort())],
        components=[comp_decl("c", ["x"])],
        boundaries=["b0"],
        identity_edit="id",
        edits=[identity_edit_decl("id")],
        compose_table=[],
        relations=[rel_entry("c", smt_rel(bad_dag, "QF_NRA"))],
    )
    with pytest.raises(FragmentViolationError, match="AlgebraicReparamDecl.*algebraic_reparam"):
        validate_static_and_algebra(bad_org)


def test_post_m5_one_shot_make_organization_dual_metamorphic_and_identifiability() -> None:
    """Verify make_organization, kernel OrganizationIR auto-compilation, dual metamorphic, and identifiability."""
    eb_sum = ExprBuilder()
    eb_sum.eq(eb_sum.var("y"), eb_sum.add(eb_sum.var("u"), eb_sum.var("v")))
    dag_sum = eb_sum.build()

    knob_u, ed_u, rels_u = make_port_set_knob(
        "k_u", "u", "set_u_5", [5], baseline_values=[1], boundaries=("b0",)
    )
    org_canon = make_organization(
        "D_post_m5_canon",
        ports={"u": int_sort(), "v": int_sort(), "y": int_sort()},
        components=[knob_u, comp_decl("c_v", ["v"]), comp_decl("c_sum", ["u", "v", "y"])],
        relations=[
            ("c_v", ext_rel([[2]])),
            ("c_sum", dag_sum),
            *rels_u,
        ],
        edits=[ed_u],
    )
    assert org_canon.identity_edit == "id"

    # Also test auto_fill_baseline_full_rel on an unbounded under-determined organization.
    org_ambig = make_organization(
        "D_post_m5_ambig",
        ports={"u": int_sort(), "v": int_sort(), "y": int_sort()},
        components={"k_open": ["u"], "c_sum": ["u", "v", "y"]},
        relations={"c_sum": dag_sum},
    )
    assert any(
        r.comp_id == "k_open" and r.edit_id == "id" and isinstance(r.spec, FullRel)
        for r in org_ambig.relations
    )

    eb_obf = ExprBuilder()
    eb_obf.eq(eb_obf.var("my_0"), eb_obf.add(eb_obf.var("mx_0"), eb_obf.var("mx_1")))
    dag_obf = eb_obf.build()
    knob_obf, ed_obf, rels_obf = make_port_set_knob(
        "mc_knob",
        "mx_0",
        "me_5",
        [5],
        baseline_values=[1],
        identity_edit="mid",
        boundaries=("mb0",),
    )
    org_obf = make_organization(
        "E_post_m5_mystery",
        ports={"mx_0": int_sort(), "mx_1": int_sort(), "my_0": int_sort()},
        components=[
            knob_obf,
            comp_decl("mc_v", ["mx_1"]),
            comp_decl("mc_gate", ["mx_0", "mx_1", "my_0"]),
        ],
        relations=[
            ("mc_v", "mid", "mb0", ext_rel([[2]])),
            ("mc_gate", "mid", "mb0", dag_obf),
            *rels_obf,
        ],
        boundaries=("mb0",),
        identity_edit="mid",
        edits=[ed_obf],
    )

    port_g = {"u": "mx_0", "v": "mx_1", "y": "my_0"}
    comp_g = {"k_u": "mc_knob", "c_v": "mc_v", "c_sum": "mc_gate"}
    edit_g = {"id": "mid", "set_u_5": "me_5"}
    bnd_g = {"b0": "mb0"}

    # Auto-compilation across all kernel functions from raw OrganizationIR.
    roles_res = derive_roles(org_canon, [("id", "b0"), ("set_u_5", "b0")])
    assert "y" in roles_res.outputs or "u" in roles_res.inputs

    tr = build_glossary_bijection_transport(
        org_canon,
        org_obf,
        port_glossary=port_g,
        comp_glossary=comp_g,
        edit_glossary=edit_g,
        boundary_glossary=bnd_g,
        direction="obf_to_canon",
    )
    assert tr.src_org_id == org_canon.org_id
    assert tr.dst_org_id == org_obf.org_id

    pairs = [("id", "b0"), ("set_u_5", "b0")]
    gamma_obf = ["mc_knob", "mc_v", "mc_gate"]
    v_f1 = verify_f1_portfolio(org_canon, org_obf, tr, gamma_obf, pairs)
    assert v_f1.status == "certified"

    v_f2 = check_f2_and_tau(org_canon, org_obf, tr, gamma_obf, pairs)
    assert v_f2.status == "certified"

    q = make_question(
        "q_post_m5",
        org_canon,
        QProd(kind="production", target_ports=["y"], partition_map=None),
        contract_pairs=pairs,
        auto_exclude_other_edits=True,
    )
    cand = make_candidate_account(org_obf, tr, q, active_gamma=gamma_obf)
    v_a = check_query_fidelity(org_canon, org_obf, q, cand)
    assert v_a.status == "certified"

    qr = compute_qrange(org_canon, org_obf, tr, gamma_obf, pairs, {"q_y": q.query})
    assert "q_y" in qr.qrange_ids

    v_nc = eval_noncircular(org_canon, org_obf, q, cand)
    assert v_nc.status == "certified"

    v_nv_single = eval_nonvacuous(org_canon, None, q)
    assert v_nv_single.status == "certified"

    v_nv_dual = eval_nonvacuous(org_canon, org_obf, q, cand)
    assert v_nv_dual.status == "certified"

    v_acc = check_account(org_canon, org_obf, q, cand, indices=default_indices())
    assert v_acc.status == "certified"

    # Reference-free dual metamorphic check: isomorphic pass vs 1-operator sign-bug refutation.
    v_dual_ok = check_dual_metamorphic(
        org_canon,
        org_obf,
        port_glossary=port_g,
        comp_glossary=comp_g,
        edit_glossary=edit_g,
        boundary_glossary=bnd_g,
        check_both_directions=True,
    )
    assert v_dual_ok.status == "certified"

    eb_bug = ExprBuilder()
    eb_bug.eq(eb_bug.var("my_0"), eb_bug.sub(eb_bug.var("mx_0"), eb_bug.var("mx_1")))
    org_obf_bug = make_organization(
        "E_post_m5_sign_bug",
        ports={"mx_0": int_sort(), "mx_1": int_sort(), "my_0": int_sort()},
        components=[
            knob_obf,
            comp_decl("mc_v", ["mx_1"]),
            comp_decl("mc_gate", ["mx_0", "mx_1", "my_0"]),
        ],
        relations=[
            ("mc_v", "mid", "mb0", ext_rel([[2]])),
            ("mc_gate", "mid", "mb0", eb_bug.build()),
            *rels_obf,
        ],
        boundaries=("mb0",),
        identity_edit="mid",
        edits=[ed_obf],
    )
    v_dual_bug = check_dual_metamorphic(
        org_canon,
        org_obf_bug,
        port_glossary=port_g,
        comp_glossary=comp_g,
        edit_glossary=edit_g,
        boundary_glossary=bnd_g,
        check_both_directions=True,
    )
    assert v_dual_bug.status == "refuted"
    assert isinstance(v_dual_bug.counterexample, F1Counterexample)

    # Identifiability report: under-determined latent vs identifying DAG vs infeasible obs vs sensor.
    rep_amb = check_identifiability(org_ambig, ["y"], "u")
    assert isinstance(rep_amb, IdentifiabilityReport)
    assert rep_amb.status == "ambiguous"
    assert rep_amb.identified is False
    assert rep_amb.obs_feasible is True
    assert rep_amb.witness_pair is not None
    w1, w2 = rep_amb.witness_pair
    d1 = {pv.port_id: pv.value for pv in w1}
    d2 = {pv.port_id: pv.value for pv in w2}
    assert d1["y"] == d2["y"]
    assert d1["u"] != d2["u"]

    rep_amb_val = check_identifiability(org_ambig, ["y"], "u", obs_values=[10])
    assert rep_amb_val.status == "ambiguous"
    assert rep_amb_val.witness_pair is not None
    va1 = {pv.port_id: pv.value.value for pv in rep_amb_val.witness_pair[0]}
    va2 = {pv.port_id: pv.value.value for pv in rep_amb_val.witness_pair[1]}
    assert va1["y"] == 10 and va2["y"] == 10
    assert va1["u"] != va2["u"]

    eb_feat = ExprBuilder()
    eb_feat.add(eb_feat.var("u"), eb_feat.var("v"))
    rep_sum_id = check_identifiability(org_ambig, ["y"], eb_feat.build())
    assert rep_sum_id.status == "identified"
    assert rep_sum_id.identified is True
    assert rep_sum_id.witness_pair is None

    rep_infeasible = check_identifiability(
        org_canon, ["u"], "v", obs_values=[999], edit_id="set_u_5"
    )
    assert rep_infeasible.status == "obs_infeasible"
    assert rep_infeasible.obs_feasible is False
    assert rep_infeasible.identified is False

    eb_sen = ExprBuilder()
    eb_sen.eq(eb_sen.var("s"), eb_sen.var("u"))
    org_sensor = make_organization(
        "D_post_m5_sensor",
        ports={"u": int_sort(), "v": int_sort(), "y": int_sort(), "s": int_sort()},
        components={
            "k_open": ["u"],
            "c_sum": ["u", "v", "y"],
            "c_obs": ["s", "u"],
        },
        relations=[("c_sum", dag_sum), ("c_obs", eb_sen.build())],
    )
    rep_sensor = check_identifiability(org_sensor, ["y", "s"], ["u", "v"])
    assert rep_sensor.status == "identified"
    assert rep_sensor.identified is True
    assert rep_sensor.obs_feasible is True


def test_post_m6_parse_expr_parse_sort_and_compact_spec_shorthand() -> None:
    """Verify Option #1: parse_sort, parse_expr, builder/kernel shorthands, and load_compact_spec."""
    # 1. All 8 PortSort forms (string and dict shorthands) + ground-value coercion.
    assert parse_sort("bool") == BoolSort(kind="bool")
    assert parse_sort("int") == int_sort()
    assert parse_sort("real") == real_sort()
    assert parse_sort("int[-2..5]") == IntRangeSort(kind="int_range", lo=-2, hi=5)
    assert parse_sort("enum[off, low, high]") == EnumSort(kind="enum", symbols=["off", "low", "high"])
    assert parse_sort("set(4)") == FiniteSetSort(kind="finite_set", universe_size=4)
    assert parse_sort("param(N<=6)") == SymbolicParamSort(
        kind="symbolic_param", param_name="N", domain_card_bound=6
    )
    ts = parse_sort("tuple(bool, int[0..3], real)")
    assert isinstance(ts, TupleSort)
    assert ts == tuple_sort(["bool", "int[0..3]", "real"])
    assert parse_sort({"kind": "int_range", "lo": 1, "hi": 4}) == int_range_sort(1, 4)
    pd = port_decl("p_ir", "int[0..3]")
    assert pd.sort == int_range_sort(0, 3)

    assert coerce_ground_val_for_sort(True, BoolSort(kind="bool")) == GroundBool(kind="bool", value=True)
    assert coerce_ground_val_for_sort(3, IntRangeSort(kind="int_range", lo=0, hi=5)) == GroundInt(
        kind="int", value=3
    )
    assert coerce_ground_val_for_sort(0.25, real_sort()) == GroundReal(kind="real", num=1, den=4)
    assert coerce_ground_val_for_sort("1/3", real_sort()) == GroundReal(kind="real", num=1, den=3)
    assert coerce_ground_val_for_sort(2, real_sort()) == GroundReal(kind="real", num=2, den=1)
    assert coerce_ground_val_for_sort("low", EnumSort(kind="enum", symbols=["off", "low", "high"])) == GroundEnum(
        kind="enum", value="low"
    )
    assert coerce_ground_val_for_sort([0, 2], FiniteSetSort(kind="finite_set", universe_size=4)) == GroundBitSet(
        kind="finite_set", elements=[0, 2]
    )
    assert coerce_ground_val_for_sort([True, 2, 0.5], ts) == GroundTuple(
        kind="tuple",
        items=[
            GroundBool(kind="bool", value=True),
            GroundInt(kind="int", value=2),
            GroundReal(kind="real", num=1, den=2),
        ],
    )

    # 2. parse_expr: operators, chained comparisons, ite, EnumSort, RealSort, bitsets, tuples, forall.
    sorts_full = {
        "x": "int[0..10]",
        "y": "int[0..10]",
        "r": "real",
        "mode": "enum[off, low, high]",
        "s": "set(4)",
        "t": "tuple(int[0..5], real)",
        "flag": "bool",
    }
    dag_chain = parse_expr("0 <= x < y <= 10 and (flag => x % 2 == 0) xor (y == 3)", port_sorts=sorts_full)
    assert isinstance(dag_chain, ExprDAG)
    assert dag_chain.free_vars() == {"x", "y", "flag"}

    dag_ite_enum = parse_expr(
        "ite(mode == high and not (mode == off), y == x + 1, y == 0)",
        port_sorts=sorts_full,
    )
    assert dag_ite_enum.free_vars() == {"mode", "x", "y"}

    dag_real = parse_expr("r == 1.5 and r >= 0", port_sorts=sorts_full)
    real_rel = smt_rel("r == 1.5 and r >= 0", port_sorts=sorts_full)
    assert real_rel.fragment == "QF_LRA"
    assert isinstance(dag_real, ExprDAG)

    dag_set = parse_expr(
        "0 in s and 3 not in s and ((s | {2}) & ~{3}) \\ {1} == s",
        port_sorts=sorts_full,
    )
    assert dag_set.free_vars() == {"s"}

    dag_tup = parse_expr("(2, true)[0] == 2 and t[0] == x and t.1 == 1.5", port_sorts=sorts_full)
    assert dag_tup.free_vars() == {"x", "t"}

    dag_fa = parse_expr("forall(i in 0..3, i in s implies i <= x)", port_sorts=sorts_full)
    assert dag_fa.free_vars() == {"s", "x"}

    # Constant division works in real expressions, while unsupported constructs fail cleanly.
    assert parse_expr("r == 3 / 2", port_sorts={"r": "real"}).free_vars() == {"r"}
    for bad_expr in ("x ^ 2 == 4", "x / y == 2", "sin(r) == 0"):
        with pytest.raises(CFSIRError):
            parse_expr(bad_expr, port_sorts=sorts_full)

    # 3. Compact make_organization: inferred footprints, shared-comp multi-knobs, @-keys, nonlinear SymFiniteRel.
    with pytest.raises(CFSIRError):
        make_organization("D_no_fp", ports={"z": "bool"}, relations={"Free": "full_rel"})

    org_compact = make_organization(
        "D_post_m6_compact_org",
        ports={
            "x": "int[0..3]",
            "u": "int[0..3]",
            "v": "int[0..3]",
            "y": "int[0..9]",
            "z": "bool",
        },
        components={"Free": ["z"], "Draft": ["z"]},
        knobs=[
            ("Kx", "x", "e_x2", [2], [1]),
            ("Kx", "x", "e_x3", [3]),
            ("Ku", "u", "e_uv", [2], [1]),
        ],
        edits=[
            {"edit_id": "e_swap", "kind": "rel_replace", "repl": ["M"]},
            "e_unused",
        ],
        relations={
            "M": "y == x + 1",
            "M@e_swap": "y == 2 * x",
            "Mul": "y == u * v",
            "Free": "full_rel",
            "Draft": "unstated:awaiting_sensor",
        },
    )
    assert len([r for r in org_compact.relations if r.comp_id == "Kx" and r.edit_id == "id"]) == 1
    assert {c.comp_id: c.footprint for c in org_compact.components}["M"] == ["x", "y"]
    mul_rel = [r.spec for r in org_compact.relations if r.comp_id == "Mul"][0]
    assert isinstance(mul_rel, SymFiniteRel)

    # Check bare string org transport preserve rename while formula pi builds ExprDAG.
    tr_str_rename = make_transport("D_plain", "E_plain", pi={"y": "x"})
    assert tr_str_rename.pi[0].source_ports == ["x"]

    org_src_pair = make_organization(
        "D_src_pair",
        ports={"u": "int[0..5]", "v": "int[0..5]", "y": "int[0..10]"},
        relations={"Sum": "y == u + v"},
    )
    org_dst_s = make_organization(
        "E_dst_s",
        ports={"s": "int[0..10]"},
        relations={"S": "s >= 0"},
    )
    tr_formula_pi = make_transport(
        org_src_pair,
        org_dst_s,
        lam={},
        pi={"s": "u + v"},
    )
    assert tr_formula_pi.pi[0].source_ports == ["u", "v"]
    assert isinstance(tr_formula_pi.pi[0].expr_map, ExprDAG)

    # 4. make_qid, make_qobs, and check_identifiability formula-string feature.
    qid_obj = make_qid("y", "u + v", obs_value=[5], mode="identified_bool", port_sorts=org_src_pair)
    assert isinstance(qid_obj, QId) and qid_obj.obs_ports == ["y"]
    qobs_obj = make_qobs("x == 0", "x == 3", "M", invariant_expr="x % 2 == 0", port_sorts=org_compact)
    assert isinstance(qobs_obj, QObs) and qobs_obj.invariant_expr is not None

    org_id_test = load_compact_organization(
        {
            "org_id": "D_id_formula",
            "ports": {"u": "int", "v": "int", "y": "int"},
            "relations": {"C_sum": "y == u + v", "K_open": "u == u"},
        }
    )
    rep_u = check_identifiability(org_id_test, ["y"], "u")
    assert rep_u.status == "ambiguous"
    rep_sum = check_identifiability(org_id_test, ["y"], "u + v")
    assert rep_sum.status == "identified" and rep_sum.identified is True
    with pytest.raises(CFSIRError):
        check_identifiability(org_id_test, ["y"], "missing_port")

    # 5. End-to-end load_compact_spec with check_account, check_identifiability, and check_dual_metamorphic.
    spec_bundle = load_compact_spec(
        {
            "target_org": {
                "org_id": "D_compact_e2e",
                "ports": {"x": "int[0..5]", "m": "int[0..10]", "y": "int[0..20]", "z": "int[0..5]"},
                "knobs": [
                    {"comp_id": "Kx", "port_id": "x", "edit_id": "set_3", "values": [3], "baseline": [1]}
                ],
                "relations": {
                    "Stage1": "m == x + 1",
                    "Stage2": "y == 2 * m",
                    "Latent": "z >= 0 and z <= 5",
                },
            },
            "question": {
                "question_id": "q_e2e",
                "query": {"kind": "production", "target_ports": ["y"]},
            },
            "candidate": {
                "candidate_id": "cand_e2e",
                "model_org": {
                    "org_id": "E_compact_e2e",
                    "ports": {"ex": "int[0..5]", "em": "int[0..10]", "ey": "int[0..20]", "ez": "int[0..5]"},
                    "knobs": [
                        {"comp_id": "EKx", "port_id": "ex", "edit_id": "e_set_3", "values": [3], "baseline": [1]}
                    ],
                    "relations": {
                        "E1": "em == ex + 1",
                        "E2": "ey == 2 * em",
                        "EL": "ez >= 0 and ez <= 5",
                    },
                },
                "transport": {
                    "glossary": {
                        "port_glossary": {"x": "ex", "m": "em", "y": "ey", "z": "ez"},
                        "comp_glossary": {"Kx": "EKx", "Stage1": "E1", "Stage2": "E2", "Latent": "EL"},
                        "edit_glossary": {"id": "id", "set_3": "e_set_3"},
                    }
                },
                "active_gamma": ["EKx", "E1", "E2"],
            },
            "identifiability": [{"obs_ports": ["y"], "feature": "m + x"}],
            "dual_metamorphic": {
                "org_canon": {
                    "org_id": "C_dual",
                    "ports": {"x": "int[0..5]", "y": "int[0..15]"},
                    "knobs": [("Kx", "x", "set_3", [3], [1])],
                    "relations": {"Law": "y == 2 * x + 2"},
                },
                "org_obf": {
                    "org_id": "O_dual",
                    "ports": {"px": "int[0..5]", "py": "int[0..15]"},
                    "knobs": [("PKx", "px", "pset_3", [3], [1])],
                    "relations": {"PLaw": "py == 2 * px + 2"},
                },
                "port_glossary": {"x": "px", "y": "py"},
                "comp_glossary": {"Kx": "PKx", "Law": "PLaw"},
                "edit_glossary": {"id": "id", "set_3": "pset_3"},
                "check_both_directions": True,
            },
        }
    )
    assert isinstance(spec_bundle, CompactVerificationSpec)
    v_acc = check_account(
        spec_bundle.target_org,
        spec_bundle.candidate.model_org,
        spec_bundle.question,
        spec_bundle.candidate,
        indices=spec_bundle.indices,
    )
    assert v_acc.status == "certified"

    assert spec_bundle.identifiability is not None
    rep_e2e_id = check_identifiability(
        spec_bundle.target_org,
        spec_bundle.identifiability[0]["obs_ports"],
        spec_bundle.identifiability[0]["feature"],
    )
    assert rep_e2e_id.status == "identified" and rep_e2e_id.identified is True

    assert spec_bundle.dual_metamorphic is not None
    v_dual_e2e = check_dual_metamorphic(**spec_bundle.dual_metamorphic)
    assert v_dual_e2e.status == "certified"


def test_audit_remediation_m1_identifiers_precision_and_irrational_flag() -> None:
    from decimal import Decimal
    import pytest
    from pydantic import ValidationError
    from fable_harness.ir import (
        CFSIRError,
        PortDecl,
        ScopeExclusion,
        bool_sort,
        coerce_ground_val_for_sort,
        ensure_clean_identifier,
        load_compact_organization,
        load_compact_spec,
        real_sort,
        real_val,
    )
    from fable_harness.kernel import (
        CompiledOrg,
        check_account,
        check_identifiability,
        extract_minimal_unsat_core,
    )

    with pytest.raises((CFSIRError, ValidationError)):
        ensure_clean_identifier("bad\x00id", "port_id")
    with pytest.raises((CFSIRError, ValidationError)):
        PortDecl(port_id="bad\nport", sort=bool_sort())
    with pytest.raises((CFSIRError, ValidationError)):
        ScopeExclusion(edit_id="bad\tid", rationale="control char")

    # Colliding/non-ASCII Z3 port names stay isolated in compact spec verification.
    sym_spec = load_compact_spec(
        {
            "target_org": {
                "org_id": "D_sym_collision",
                "ports": {"a-b": "bool", "a_b": "bool", "α": "bool"},
                "knobs": [("K_flip", "a-b", "e_flip", [True], [False])],
                "relations": {
                    "R_copy": {"rows": [[False, False], [True, True]]},
                    "R_out": {"rows": [[False, False], [True, True]]},
                },
                "components": {
                    "R_copy": ["a-b", "a_b"],
                    "R_out": ["a_b", "α"],
                },
            },
            "question": {
                "question_id": "q_sym",
                "query": {"kind": "production", "target_ports": ["α"]},
            },
            "candidate": {
                "candidate_id": "c_sym",
                "model_org": {
                    "org_id": "E_sym_collision",
                    "ports": {"ea": "bool", "eb": "bool", "ec": "bool"},
                    "knobs": [("EK_flip", "ea", "ee_flip", [True], [False])],
                    "relations": {"ER_copy": "eb == ea", "ER_out": "ec == eb"},
                },
                "transport": {
                    "glossary": {
                        "port_glossary": {"a-b": "ea", "a_b": "eb", "α": "ec"},
                        "comp_glossary": {"K_flip": "EK_flip", "R_copy": "ER_copy", "R_out": "ER_out"},
                        "edit_glossary": {"id": "id", "e_flip": "ee_flip"},
                    }
                },
                "active_gamma": ["EK_flip", "ER_copy", "ER_out"],
            },
        }
    )
    v_sym = check_account(
        sym_spec.target_org,
        sym_spec.candidate.model_org,
        sym_spec.question,
        sym_spec.candidate,
        indices=sym_spec.indices,
    )
    assert v_sym.status == "certified"

    # A03: MUS extraction stays isolated even when ports use tracker-like names.
    mus_org = load_compact_organization(
        {
            "org_id": "Org_mus_collision",
            "ports": {"_mus_track_0": "bool", "mus_track_0": "bool"},
            "relations": {
                "C_sat": "_mus_track_0 == False and mus_track_0 == False",
                "C_unsat": "_mus_track_0 == True",
            },
        }
    )
    co_mus = CompiledOrg(mus_org)
    assert extract_minimal_unsat_core(co_mus, "id", "b0", ["C_sat"]) == []
    assert sorted(extract_minimal_unsat_core(co_mus, "id", "b0", ["C_sat", "C_unsat"])) == [
        "C_sat",
        "C_unsat",
    ]

    # Decimal literal preserves exact 25-digit decimal precision without IEEE-754 float drift.
    dec_val = coerce_ground_val_for_sort(Decimal("0.1234567890123456789012347"), real_sort())
    assert dec_val == real_val(1234567890123456789012347, 10**25)

    # Irrational identifiability witness marks approximate_witness_ports instead of silent decimal truncation.
    import json

    irr_org = load_compact_organization(
        {
            "org_id": "Org_irr_sqrt2",
            "ports": {"x": "real", "y": "real"},
            "relations": {"R_sq": "y == x * x and y == 2"},
        }
    )
    rep_irr = check_identifiability(
        irr_org,
        obs_ports=["y"],
        feature="x",
    )
    assert rep_irr.status == "ambiguous"
    assert rep_irr.identified is False
    irr_details = json.loads(rep_irr.details_json)
    assert "x" in irr_details["approximate_witness_ports"][0]
    assert "x" in irr_details["approximate_witness_ports"][1]


def test_audit_remediation_m2_semantic_noncircularity_and_tautology_clamps() -> None:
    from fable_harness.ir import load_compact_spec
    from fable_harness.kernel import check_account, check_semantic_noncircularity

    spec_taut = load_compact_spec(
        {
            "target_org": {
                "org_id": "D_clamp_target",
                "ports": {"x": "int[0..3]", "y": "int[0..3]"},
                "knobs": [("Kx", "x", "e_set2", [2], [1])],
                "relations": {"Law": "y == x"},
            },
            "question": {
                "question_id": "q_clamp",
                "query": {"kind": "production", "target_ports": ["y"]},
            },
            "candidate": {
                "candidate_id": "c_taut",
                "model_org": {
                    "org_id": "E_clamp_model",
                    "ports": {"ex": "int[0..3]", "ey": "int[0..3]"},
                    "knobs": [("EKx", "ex", "ee_set2", [2], [1])],
                    "relations": {
                        "ELaw": "ey == ex",
                        "EPaddedClamp": "ex == ex and ey == 2",
                    },
                },
                "transport": {
                    "glossary": {
                        "port_glossary": {"x": "ex", "y": "ey"},
                        "comp_glossary": {"Kx": "EKx", "Law": "ELaw"},
                        "edit_glossary": {"id": "id", "e_set2": "ee_set2"},
                    }
                },
                "active_gamma": ["EKx", "EPaddedClamp"],
            },
        }
    )
    nc_sem = check_semantic_noncircularity(
        spec_taut.target_org,
        spec_taut.candidate.model_org,
        spec_taut.question,
        spec_taut.candidate,
        "strengthened_v1",
    )
    assert nc_sem is not None and nc_sem.status == "refuted"
    v_taut = check_account(
        spec_taut.target_org,
        spec_taut.candidate.model_org,
        spec_taut.question,
        spec_taut.candidate,
        indices=spec_taut.indices,
    )
    assert v_taut.status == "refuted"

    # Adversarial QId channel: co pads dummy non-queried port u ("eo == True and (eu == eu)")
    # onto a constant observation channel while cx has no upstream link to u -> still refuted.
    import json

    qid_pad = load_compact_spec(
        {
            "target_org": {
                "org_id": "D_qid_pad",
                "ports": {"u": "bool", "x": "bool", "o": "bool"},
                "edits": [
                    {"edit_id": "set_u", "kind": "rel_replace", "repl": ["cu"]},
                    {"edit_id": "flip_x", "kind": "rel_replace", "repl": ["cx"]},
                ],
                "relations": {
                    "cu": "u == False",
                    "cu@set_u": "u == True",
                    "cx": "x == True",
                    "cx@flip_x": "x == True or x == False",
                    "co": "o == True and (u == u and x == x)",
                },
                "components": {
                    "cu": ["u"],
                    "cx": ["x"],
                    "co": ["u", "x", "o"],
                },
            },
            "question": {
                "question_id": "q_qid_pad",
                "contract_pairs": ["id", "set_u", "flip_x"],
                "query": {"kind": "identification", "obs_ports": ["o"], "feature": "x"},
            },
            "candidate": {
                "candidate_id": "cand_qid_pad",
                "model_org": {
                    "org_id": "D_qid_pad",
                    "ports": {"u": "bool", "x": "bool", "o": "bool"},
                    "edits": [
                        {"edit_id": "set_u", "kind": "rel_replace", "repl": ["cu"]},
                        {"edit_id": "flip_x", "kind": "rel_replace", "repl": ["cx"]},
                    ],
                    "relations": {
                        "cu": "u == False",
                        "cu@set_u": "u == True",
                        "cx": "x == True",
                        "cx@flip_x": "x == True or x == False",
                        "co": "o == True and (u == u and x == x)",
                    },
                    "components": {
                        "cu": ["u"],
                        "cx": ["x"],
                        "co": ["u", "x", "o"],
                    },
                },
                "transport": {
                    "glossary": {
                        "port_glossary": {"u": "u", "x": "x", "o": "o"},
                        "comp_glossary": {"cu": "cu", "cx": "cx", "co": "co"},
                        "edit_glossary": {"id": "id", "set_u": "set_u", "flip_x": "flip_x"},
                    }
                },
                "active_gamma": ["cu", "cx", "co"],
            },
        }
    )
    v_qid_pad = check_account(
        qid_pad.target_org,
        qid_pad.candidate.model_org,
        qid_pad.question,
        qid_pad.candidate,
        indices=qid_pad.indices,
    )
    assert v_qid_pad.status == "refuted"
    assert json.loads(v_qid_pad.details_json)["conjunct_status"]["NonCircular"] == "false"


def test_audit_remediation_m3_ledger_binding_dual_and_ident_f33() -> None:
    import pytest
    from fable_harness.ir import (
        CFSIRError,
        QProd,
        ScopeAndNormalLedger,
        ScopeLedgerEntry,
        bool_val,
        classify_ledger_transition,
        default_indices,
        load_compact_organization,
    )
    from fable_harness.kernel import check_dual_metamorphic, check_identifiability

    # Ledger transition classification and deep-copy isolation.
    idx = default_indices(contract_id="c_ledger")
    e_prev = ScopeLedgerEntry(
        entry_id="e0",
        timestamp_event="t0",
        indices=idx,
        scope_exclusions=[],
        normal_conditions_desc="normal",
        contract_pairs=[("id", "b0"), ("e1", "b0"), ("e2", "b0")],
        failure_events_preceding=[],
    )
    e_narrow = ScopeLedgerEntry(
        entry_id="e1",
        timestamp_event="t1",
        indices=idx,
        scope_exclusions=[],
        normal_conditions_desc="normal",
        contract_pairs=[("id", "b0"), ("e1", "b0")],
        failure_events_preceding=[],
    )
    assert (
        classify_ledger_transition(e_prev, e_narrow)
        == "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING"
    )
    ledger = ScopeAndNormalLedger([e_prev])
    e_prev.scope_exclusions.append("mutated_after_init")
    assert ledger.entries[0].scope_exclusions == []

    # QProd overlapping partition_map blocks fail fast (F29).
    with pytest.raises(Exception):
        QProd(
            kind="production",
            target_ports=["y"],
            partition_map=[([bool_val(True)], "A"), ([bool_val(True)], "B")],
        )

    # Empty glossaries / pairs in check_dual_metamorphic raise CFSIRError.
    dual_a = load_compact_organization(
        {
            "org_id": "DualA",
            "ports": {"x": "bool", "y": "bool"},
            "knobs": [("Kx", "x", "e_set", [True], [False])],
            "relations": {"Law": "y == x"},
        }
    )
    dual_b = load_compact_organization(
        {
            "org_id": "DualB",
            "ports": {"px": "bool", "py": "bool"},
            "knobs": [("PKx", "px", "pe_set", [True], [False])],
            "relations": {"PLaw": "py == px"},
        }
    )
    with pytest.raises(CFSIRError):
        check_dual_metamorphic(
            dual_a,
            dual_b,
            port_glossary={},
            comp_glossary={"Kx": "PKx", "Law": "PLaw"},
            edit_glossary={"id": "id", "e_set": "pe_set"},
        )

    # F33 == C19 mathematical equivalence: baseline id forces lamp == False so obs lamp == True
    # without edit_id is obs_infeasible, while edit_id="toggle" identifies sw == True.
    lamp_org = load_compact_organization(
        {
            "org_id": "LampSwitch",
            "ports": {"sw": "bool", "lamp": "bool"},
            "knobs": [("Ksw", "sw", "toggle", [True], [False])],
            "relations": {"RLamp": "lamp == sw"},
        }
    )
    rep_f33 = check_identifiability(
        lamp_org,
        obs_ports=["lamp"],
        feature="sw",
        obs_values=[{"kind": "bool", "value": True}],
    )
    rep_c19 = check_identifiability(
        lamp_org,
        obs_ports=["lamp"],
        feature="sw",
        obs_values=[True],
    )
    assert rep_f33.status == "obs_infeasible"
    assert rep_c19.status == "obs_infeasible"

    rep_toggle = check_identifiability(
        lamp_org,
        obs_ports=["lamp"],
        feature="  sw  ",
        obs_values=[True],
        edit_id="toggle",
    )
    assert rep_toggle.status == "identified" and rep_toggle.identified is True


def test_audit_remediation_m4_strict_parser_and_builders() -> None:
    import pytest
    from pydantic import ValidationError
    from fable_harness.ir import (
        CFSIRError,
        QProd,
        load_compact_organization,
        load_compact_spec,
        make_organization,
        make_question,
    )

    org = make_organization(
        org_id="StrictOrg",
        ports={"x": "int[0..3]", "y": "int[0..3]"},
        relations={"Law": "y == x"},
    )
    q_valid = QProd(kind="production", target_ports=["y"], partition_map=None)
    # _PPow must evaluate base before exp==0 short-circuit so missing_port is preserved and rejected.
    with pytest.raises((CFSIRError, ValidationError)):
        load_compact_organization(
            {
                "org_id": "PowUndefined",
                "ports": {"x": "int[0..3]", "y": "int[0..3]"},
                "relations": {"BadPow": "y == (missing_port ** 0)"},
            }
        )
    # Explicit empty boundaries rejected (F26).
    with pytest.raises(CFSIRError):
        load_compact_organization(
            {
                "org_id": "EmptyBounds",
                "ports": {"x": "bool"},
                "boundaries": [],
            }
        )
    # Duplicate components rejected in both load_compact_organization and make_organization (F27).
    with pytest.raises(CFSIRError):
        load_compact_organization(
            {
                "org_id": "DupComps",
                "ports": {"x": "bool"},
                "components": [("C1", ["x"]), ("C1", ["x"])],
            }
        )
    with pytest.raises(CFSIRError):
        make_organization(
            org_id="DupCompsBuilder",
            ports={"x": "bool"},
            components=[("C1", ["x"]), ("C1", ["x"])],
        )
    # Strict booleans reject string "false" and integer 1 (F19).
    with pytest.raises(CFSIRError):
        make_organization(
            org_id="BadBoolOrg",
            ports={"x": "bool"},
            auto_fill_baseline_full_rel="false",  # type: ignore[arg-type]
        )
    with pytest.raises(CFSIRError):
        make_question(
            question_id="q_bad_bool",
            query=q_valid,
            target_org=org,
            auto_exclude_other_edits="false",  # type: ignore[arg-type]
        )
    # Contract pair arity & unknown question port/edit validation against target_org (F20/F21/F30).
    with pytest.raises(CFSIRError):
        make_question(
            question_id="q_bad_pair",
            query=q_valid,
            target_org=org,
            contract_pairs=[("id",)],  # type: ignore[list-item]
        )
    with pytest.raises(CFSIRError):
        make_question(
            question_id="q_unknown_port",
            query=QProd(kind="production", target_ports=["nonexistent_port"], partition_map=None),
            target_org=org,
        )
    # Unknown top-level key rejected in load_compact_spec (F22).
    with pytest.raises(CFSIRError):
        load_compact_spec(
            {
                "target_org": {
                    "org_id": "ValidOrg",
                    "ports": {"x": "bool", "y": "bool"},
                    "relations": {"Law": "y == x"},
                },
                "question": {"question_id": "q1", "query": {"kind": "production", "target_ports": ["y"]}},
                "unexpected_top_key": True,
            }
        )


def test_post_m7_complete_builder_and_qrange_shorthands() -> None:
    """Verify full builder/kernel shorthand parity, sort coercion, glossary routing, and fail-fast errors."""
    from fable_harness.ir import (
        PortSortsInput,
        QPurposeAR,
        QRule,
        make_qattribute,
        make_qconsistent,
        make_qprod,
        make_qpurpose_ar,
        make_qrule,
        parse_query,
        resolve_port_sort_map,
    )

    assert PortSortsInput is not None

    # 1. Organization edits dict/tuple shorthands & low-level relation/knob shorthands.
    org_dict_edits = make_organization(
        "OrgDictEdits",
        ports={"x": "int[0..2]", "y": "int[0..2]", "aux": "bool"},
        components={"C_law": ["x", "y"], "C_aux": ["aux"]},
        relations={"C_law": "y == x", "C_law@e_rep": "y == x", "C_aux": "aux == True"},
        edits={
            "id": {"kind": "identity"},
            "e_rep": ["C_law"],
            "e_del": {"kind": "comp_delete", "deleted_comp_ids": ["C_aux"]},
        },
    )
    org_tuple_edits = make_organization(
        "OrgTupleEdits",
        ports={"x": "int[0..2]", "y": "int[0..2]"},
        components={"C_law": ["x", "y"]},
        relations={"C_law": "y == x", "C_law@e_rep": "y == x"},
        edits=["id", ("e_rep", ["C_law"])],
    )
    org_compact_edits = load_compact_organization(
        {
            "org_id": "OrgCompactEdits",
            "ports": {"x": "int[0..2]", "y": "int[0..2]"},
            "components": {"C_law": ["x", "y"]},
            "relations": {"C_law": "y == x", "C_law@e_rep": "y == x"},
            "edits": {"id": {"kind": "identity"}, "e_rep": ["C_law"]},
        }
    )
    assert [ed.edit_id for ed in org_dict_edits.edits] == ["id", "e_rep", "e_del"]
    assert isinstance(org_dict_edits.edits[1].edit_tag, EditRelationReplaceTag)
    assert isinstance(org_dict_edits.edits[2].edit_tag, EditCompDeleteTag)
    assert org_tuple_edits.edits == org_compact_edits.edits
    assert resolve_port_sort_map(org_tuple_edits)["x"] == int_range_sort(0, 2)

    ext = ext_rel([[0, 1], [1, 0]], footprint=["x", "y"], port_sorts={"x": "int[0..1]", "y": "int[0..1]"})
    assert isinstance(ext, ExtRel)
    assert ext.rows[0] == [int_val(0), int_val(1)]

    sym = sym_finite_rel("y == x", port_sorts={"x": "bool", "y": "bool"})
    assert isinstance(sym, SymFiniteRel)

    sr = smt_rel("r == 1.5", port_sorts={"r": "real"})
    re_entry = rel_entry("C_r", "r == 1.5", port_sorts={"r": "real"})
    assert isinstance(sr, SMTRel) and sr.fragment == "QF_LRA"
    assert isinstance(re_entry.spec, SMTRel) and re_entry.spec.fragment == "QF_LRA"

    ed_r, rels_r = port_set_edit_decl("set_r", "k_r", "r", 2.5, port_sort="real")
    assert isinstance(ed_r.edit_tag, EditPortSetTag)
    assert ed_r.edit_tag.target_values == [real_val(5, 2)]
    assert isinstance(rels_r[0].spec, SMTRel) and rels_r[0].spec.fragment == "QF_LRA"

    comp_m, ed_m, rels_m = make_port_set_knob(
        "k_m",
        "mode",
        "set_hi",
        "HI",
        baseline_values="LO",
        port_sort="enum[LO,HI]",
    )
    assert comp_m.footprint == ["mode"]
    assert isinstance(ed_m.edit_tag, EditPortSetTag)
    assert ed_m.edit_tag.target_values == [enum_val("HI")]
    assert isinstance(rels_m[0].spec, ExtRel)
    assert rels_m[0].spec.rows == [[enum_val("LO")]]

    # 2. All 7 QueryAST builders, parse_query, and make_question shorthands.
    qp_single = make_qprod("m", partition_map={"LO": "low", "HI": "high"}, port_sorts={"m": "enum[LO,HI]"})
    assert qp_single.partition_map == [([enum_val("LO")], "low"), ([enum_val("HI")], "high")]
    qp_multi = make_qprod(
        ["m", "flag"],
        partition_map={("LO", True): "lo_t", ("HI", False): "hi_f"},
        port_sorts={"m": "enum[LO,HI]", "flag": "bool"},
    )
    assert isinstance(qp_multi, QProd) and len(qp_multi.partition_map or []) == 2

    qid_f = make_qid(
        "y",
        "x + z",
        obs_value=[3],
        mode="feature_set",
        port_sorts={"x": "int", "z": "int", "y": "int"},
    )
    assert isinstance(qid_f, QId) and qid_f.obs_value == [int_val(3)]

    qobs_s = make_qobs("s == 0", "s == 2", "Step", invariant_expr="s >= 0", port_sorts={"s": "int"})
    assert isinstance(qobs_s, QObs) and qobs_s.invariant_expr is not None

    qr_s = make_qrule(
        "st",
        "ok",
        "RuleComp",
        query_state=["READY"],
        port_sorts={"st": "enum[IDLE,READY]", "ok": "bool"},
    )
    assert isinstance(qr_s, QRule) and qr_s.query_state == [enum_val("READY")]

    qpar_s = make_qpurpose_ar(
        "eff",
        "act",
        "GO",
        "ctx",
        1,
        "eff == 1",
        port_sorts={"eff": "int[0..1]", "act": "enum[STOP,GO]", "ctx": "int[0..1]"},
    )
    assert isinstance(qpar_s, QPurposeAR)
    assert qpar_s.action_val == enum_val("GO") and qpar_s.context_val == int_val(1)

    qcons_s = make_qconsistent("Ax1")
    qattr_s = make_qattribute(["C1", "C2"], "out")
    assert isinstance(qcons_s, QConsistent) and qcons_s.axiom_comps == ["Ax1"]
    assert isinstance(qattr_s, QAttribute) and qattr_s.outcome_ports == ["out"]

    assert parse_query("y") == QProd(kind="production", target_ports=["y"], partition_map=None)
    assert parse_query(["x", "y"]) == QProd(kind="production", target_ports=["x", "y"], partition_map=None)
    assert parse_query({"kind": "consistency", "axiom_comps": "Ax1"}) == qcons_s
    assert parse_query({"kind": "attribution", "candidate_comps": ["C1", "C2"], "outcome_ports": "out"}) == qattr_s

    d_org = make_organization(
        "TargetLinearD",
        ports={"x": "int[0..2]", "y": "int[0..2]"},
        knobs=[{"comp_id": "Kx", "port_id": "x", "edit_id": "set_x", "values": [2], "baseline": [1]}],
        relations={"Law": "y == x"},
    )
    q_dict = make_question(
        "q_dict",
        d_org,
        {
            "kind": "identification",
            "obs_ports": "y",
            "feature": "x + 1",
            "obs_values": [2],
            "mode": "feature_set",
        },
    )
    assert isinstance(q_dict.query, QId) and q_dict.query.obs_value == [int_val(2)]

    q_standalone = make_question(
        "q_standalone",
        "org_handle_str",
        {
            "kind": "identification",
            "obs_ports": "y",
            "feature": "x + 1",
            "obs_values": [2],
            "mode": "feature_set",
        },
        contract_pairs=["id", "set_x"],
        port_sorts={"x": "int", "y": "int"},
    )
    assert q_standalone.org_handle == "org_handle_str"
    assert isinstance(q_standalone.query, QId) and q_standalone.query.obs_value == [int_val(2)]

    # 3. port_map, make_transport, make_candidate_account, load_compact_spec, compute_qrange.
    pm_enum = port_map(
        "ye",
        ["yd"],
        value_map={"LO": 0, "HI": 1},
        port_sorts={"yd": "enum[LO,HI]"},
        target_sort="int[0..1]",
    )
    assert pm_enum.value_map == [([enum_val("LO")], int_val(0)), ([enum_val("HI")], int_val(1))]

    e_obf = make_organization(
        "ModelObfE",
        ports={"px": "int[0..2]", "py": "int[0..2]"},
        knobs=[{"comp_id": "K_px", "port_id": "px", "edit_id": "e_set_px", "values": [2], "baseline": [1]}],
        relations={"C_law_e": "py == px"},
    )
    gl = {
        "port_glossary": {"x": "px", "y": "py"},
        "comp_glossary": {"Kx": "K_px", "Law": "C_law_e"},
        "edit_glossary": {"id": "id", "set_x": "e_set_px"},
    }
    tr_gl = make_transport(d_org, e_obf, glossary=gl)
    assert tr_gl.src_org_id == d_org.org_id and tr_gl.dst_org_id == e_obf.org_id

    tr_pi_dict = make_transport(
        d_org,
        e_obf,
        tau={"id": "id", "set_x": "e_set_px"},
        lam={"K_px": ["Kx"], "C_law_e": ["Law"]},
        pi={
            "px": {"source_ports": ["x"], "value_map": {0: 0, 1: 1, 2: 2}},
            "py": {"source_ports": ["y"], "expr_map": "y"},
        },
    )
    q_y = make_question("q_y", d_org, "y")

    cand_self = make_candidate_account(d_org, None, q_y)
    assert check_account(d_org, d_org, q_y, cand_self).status == "certified"

    cand_pi_dict = make_candidate_account(e_obf, tr_pi_dict, q_y)
    assert check_account(d_org, e_obf, q_y, cand_pi_dict).status == "certified"

    cand_gl = make_candidate_account(e_obf, {"glossary": gl}, q_y, target_org=d_org)
    cand_gl_flat = make_candidate_account(e_obf, dict(gl), q_y, target_org=d_org)
    assert check_account(d_org, e_obf, q_y, cand_gl).status == "certified"
    assert check_account(d_org, e_obf, q_y, cand_gl_flat).status == "certified"

    compact_loaded = load_compact_spec(
        {
            "target_org": {
                "org_id": "CompactTargetD",
                "ports": {"x": "int[0..2]", "y": "int[0..2]"},
                "components": {"Kx": ["x"], "Law": ["x", "y"]},
                "edits": {"id": {"kind": "identity"}, "set_x": ["Kx"]},
                "relations": {"Kx@id": "x == 1", "Kx@set_x": "x == 2", "Law": "y == x"},
            },
            "question": {"question_id": "q_cmp", "query": "y"},
            "candidate": {
                "candidate_id": "cand_cmp",
                "model_org": {
                    "org_id": "CompactModelE",
                    "ports": {"px": "int[0..2]", "py": "int[0..2]"},
                    "components": {"K_px": ["px"], "C_law_e": ["px", "py"]},
                    "edits": {"id": {"kind": "identity"}, "e_set_px": ["K_px"]},
                    "relations": {"K_px@id": "px == 1", "K_px@e_set_px": "px == 2", "C_law_e": "py == px"},
                },
                "transport": {
                    "tau": {"id": "id", "set_x": "e_set_px"},
                    "lam": {"K_px": ["Kx"], "C_law_e": ["Law"]},
                    "pi": [
                        {"target_port": "px", "source_ports": ["x"], "value_map": {0: 0, 1: 1, 2: 2}},
                        {"target_port": "py", "source_ports": ["y"], "expr_map": "y"},
                    ],
                },
            },
        }
    )
    assert (
        check_account(
            compact_loaded.target_org,
            compact_loaded.candidate.model_org,
            compact_loaded.question,
            compact_loaded.candidate,
        ).status
        == "certified"
    )

    qr_res = compute_qrange(
        d_org,
        d_org,
        make_transport(d_org, d_org),
        active_gamma=["Kx", "Law"],
        contract_pairs=["id", "set_x"],
        queries={
            "qp": "y",
            "qid_f": {
                "kind": "identification",
                "obs_ports": "y",
                "feature": "x",
                "obs_values": [2],
                "mode": "identified_bool",
            },
        },
    )
    assert set(qr_res.qrange_ids) == {"qp", "qid_f"}

    # 4. Fail-fast negative validation across shorthand entrypoints.
    with pytest.raises(CFSIRError):
        parse_query({"kind": "production", "target_ports": ["y"], "bogus": 1})
    with pytest.raises(CFSIRError):
        parse_query({"kind": "identification", "obs_ports": ["y"], "feature": "x", "feature_expr": "x"})
    with pytest.raises(CFSIRError):
        parse_query(
            {
                "kind": "identification",
                "obs_ports": ["y"],
                "feature": "x",
                "obs_value": [1],
                "obs_values": [1],
            }
        )
    with pytest.raises(CFSIRError):
        make_qprod(
            ["x", "y"],
            partition_map={(1,): "bad"},
            port_sorts={"x": "int[0..1]", "y": "int[0..1]"},
        )
    with pytest.raises(CFSIRError):
        make_question("q_bad_excl", d_org, "y", scope_exclusions=[("set_x",)])  # type: ignore[list-item]
    with pytest.raises(CFSIRError):
        make_transport(d_org, e_obf, glossary=gl, pi={"px": "x"})
    with pytest.raises(CFSIRError):
        make_candidate_account(e_obf, {"glossary": gl}, q_y)
    with pytest.raises(CFSIRError):
        make_candidate_account(e_obf, {"glossary": gl, **gl}, q_y, target_org=d_org)
    with pytest.raises(CFSIRError):
        make_organization(
            "BadEditKey",
            ports={"x": "bool"},
            components={"C": ["x"]},
            edits={"e1": noop_edit_decl("e2")},
        )
    with pytest.raises(CFSIRError):
        make_organization(
            "BadEditTuple",
            ports={"x": "bool"},
            components={"C": ["x"]},
            edits=[(123, ["C"])],  # type: ignore[list-item]
        )
    with pytest.raises(CFSIRError):
        compute_qrange(
            d_org,
            d_org,
            make_transport(d_org, d_org),
            active_gamma=["Kx", "Law"],
            contract_pairs=[],
            queries={"qp": "y"},
        )
    with pytest.raises(CFSIRError):
        compute_qrange(
            d_org,
            d_org,
            make_transport(d_org, d_org),
            active_gamma=["Kx", "Law"],
            contract_pairs=["id", "set_x"],
            queries={"bad": "no_such_port"},
        )












