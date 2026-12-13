"""Regression and verification suite for the four CFS-IR / kernel structural changes."""

from __future__ import annotations

import json

from pydantic import ValidationError
import pytest

from fable_harness.ir import (
    AnchorMapEntry,
    BoolSort,
    BoundaryMapEntry,
    CFSIRError,
    CandidateAccountIR,
    CompDecl,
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
    ExtRel,
    F1Counterexample,
    F2TauCounterexample,
    FragmentViolationError,
    FullRel,
    GroundBool,
    GroundEnum,
    GroundInt,
    IntRangeSort,
    NonCircularityDefect,
    NonVacuityDefect,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    QAttribute,
    QConsistent,
    QProd,
    QuestionIR,
    RelationEntry,
    SMTRel,
    ScopeExclusion,
    SymFiniteRel,
    SymbolicParamSort,
    TransportIR,
    UnstatedRel,
    compute_ir_handle,
    int_val,
    partition_candidate_background,
    validate_ground_val_against_sort,
)
from fable_harness.kernel import (
    CompiledOrg,
    KernelResourceCaps,
    check_account,
    check_f2_and_tau,
    check_query_fidelity,
    diagnose_background_placement,
    eval_noncircular,
    extract_minimal_unsat_core,
    infer_respect,
    validate_and_echo_organization,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from fable_harness.kernel.finite_eval import can_use_finite_single_org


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






