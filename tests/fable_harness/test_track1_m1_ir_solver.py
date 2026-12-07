"""Milestone M1 Track-1 regression suite covering T1-3g (IR/schemas), T1-3d (compiler), T1-3f (algebra), and T1-3a (roles)."""

from __future__ import annotations

import json
import math
from typing import Any

from jsonschema import Draft202012Validator
from pydantic import ValidationError
import pytest
import z3

from fable_harness.ir import (
    MCP_TOOLS,
    ActiveRouteRecord,
    AnchorMapEntry,
    BoolSort,
    BoundaryMapEntry,
    CandidateAccountIR,
    CausalEdge,
    CFSIRError,
    ClassErrorEntry,
    CompDecl,
    ContrastClass,
    DeclaredIndices,
    DefineOrganizationInput,
    EditCompDeleteTag,
    EditCompositeTag,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditPortSetTag,
    EditReportingTag,
    EnumSort,
    ExposureDefect,
    ExprBuilder,
    ExprDAG,
    ExprFiniteForAll,
    ExprVar,
    FiniteSetSort,
    FragmentViolationError,
    FSAssessment,
    GradedStandardFS,
    GroundBitSet,
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundReal,
    GroundTuple,
    HistoryRecord,
    IntRangeSort,
    IntSort,
    OrganizationIR,
    PairWeight,
    PortDecl,
    PortMapEntry,
    PortSetCylinderError,
    QuestionIR,
    RealSort,
    RelationEntry,
    ReplayLogEntry,
    ScalarPortSort,
    SMTRel,
    SymFiniteRel,
    TimeoutDiagnostic,
    ToolHandleOutput,
    TopologicalCycleError,
    TrajectoryBoundT2,
    TransportIR,
    TupleSort,
    VerdictEnvelope,
    audit_json_schema_invariants,
    bitset_val,
    bool_val,
    canonical_json_bytes,
    compute_ir_handle,
    enum_val,
    eq_const_dag,
    eq_var_dag,
    evaluate_fs_standard,
    int_val,
    real_val,
    tuple_val,
)
from fable_harness.ir.organization import FullRel
from fable_harness.kernel import (
    CompiledOrg,
    check_exposure_completeness,
    derive_roles,
    infer_respect,
    projections_equal,
    validate_and_echo_organization,
    validate_static_and_algebra,
)
from fable_harness.kernel.z3_compiler import canonical_ground_val_key


def _assert_pydantic_cfsir(exc_cls: type[CFSIRError], fn: Any) -> None:
    with pytest.raises((exc_cls, ValidationError)) as exc_info:
        fn()
    err = exc_info.value
    if isinstance(err, ValidationError):
        inner = [entry.get("ctx", {}).get("error") for entry in err.errors()]
        assert any(isinstance(e, exc_cls) for e in inner), (
            f"Expected wrapped {exc_cls.__name__}, got {err!r}"
        )


def _simple_org(
    ports: list[PortDecl],
    comps: list[CompDecl],
    rels: list[RelationEntry],
    edits: list[EditDecl] | None = None,
    boundaries: list[str] | None = None,
) -> OrganizationIR:
    all_edits = [EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))]
    if edits:
        all_edits.extend(edits)
    return OrganizationIR(
        org_id="m1_test_org",
        ports=ports,
        components=comps,
        boundaries=boundaries or ["b0"],
        identity_edit="1",
        edits=all_edits,
        compose_table=[],
        relations=rels,
    )


# ---------------------------------------------------------------------------
# 1. T1-3g: IR Runtime Tightening & Zero JSON-Schema Mutations (I-01..I-08)
# ---------------------------------------------------------------------------


def test_ir_schema_invariants_preserved_after_t1_3g() -> None:
    """Verify I-01..I-08 remain intact with zero schema keywords added by T1-3g validators."""
    core_models = [
        ExprDAG,
        OrganizationIR,
        QuestionIR,
        TransportIR,
        CandidateAccountIR,
        VerdictEnvelope,
        ToolHandleOutput,
        ReplayLogEntry,
    ]
    for cls in core_models:
        schema = cls.model_json_schema()
        Draft202012Validator.check_schema(schema)
        stats = audit_json_schema_invariants(schema, name=cls.__name__)
        assert stats["max_static_depth"] <= 10
        assert stats["openai_strict_ok"] is True
        assert stats["anthropic_sdk_transformed_ok"] is True
        assert stats["llguidance_xgrammar2_ok"] is True

    for tool_name, (in_cls, out_cls) in MCP_TOOLS.items():
        for suffix, cls in (("input", in_cls), ("output", out_cls)):
            schema = cls.model_json_schema()
            Draft202012Validator.check_schema(schema)
            stats = audit_json_schema_invariants(schema, name=f"{tool_name}.{suffix}")
            assert stats["max_static_depth"] <= 10
            assert stats["union_param_count"] <= 9
            assert stats["openai_strict_ok"] is True
            assert stats["anthropic_sdk_transformed_ok"] is True

    # Confirm no minLength / minItems keywords were injected onto T1-3g fields
    expr_var_schema = ExprVar.model_json_schema()
    assert "minLength" not in expr_var_schema["properties"]["port_id"]
    ffa_schema = ExprFiniteForAll.model_json_schema()
    assert "minLength" not in ffa_schema["properties"]["bound_var"]
    ar_schema = ActiveRouteRecord.model_json_schema()
    assert "minLength" not in ar_schema["properties"]["route_id"]
    assert "minLength" not in ar_schema["properties"]["input_port"]
    assert "minLength" not in ar_schema["properties"]["operative_result_event"]
    assert "minItems" not in ar_schema["properties"]["event_ids"]


def test_expr_dag_nonempty_port_id_and_bound_var() -> None:
    """Reject empty/whitespace ExprVar.port_id and ExprFiniteForAll.bound_var with CFSIRError."""
    for bad_name in ("", " ", "  \t\n"):
        _assert_pydantic_cfsir(CFSIRError, lambda bn=bad_name: ExprVar(kind="var", port_id=bn))

        b1 = ExprBuilder()
        _assert_pydantic_cfsir(CFSIRError, lambda b=b1, bn=bad_name: b.var(bn))

        _assert_pydantic_cfsir(
            CFSIRError,
            lambda bn=bad_name: ExprFiniteForAll(
                kind="finite_forall",
                bound_var=bn,
                lo=0,
                hi=1,
                body_nodes=[ExprConst_bool()],
                body_root=0,
            ),
        )

        b2 = ExprBuilder()
        _assert_pydantic_cfsir(
            CFSIRError,
            lambda b=b2, bn=bad_name: b.finite_forall(bn, 0, 1, lambda sb: sb.bool_const(True)),
        )

    # Empty ExprVar inside ExprFiniteForAll.body_nodes must also fail
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: ExprFiniteForAll(
            kind="finite_forall",
            bound_var="i",
            lo=0,
            hi=1,
            body_nodes=[ExprVar(kind="var", port_id="")],
            body_root=0,
        ),
    )


def ExprConst_bool() -> Any:
    from fable_harness.ir.expr_dag import ExprConst

    return ExprConst(kind="const", val=bool_val(True))


def test_port_map_entry_empty_value_map_validation() -> None:
    """Reject PortMapEntry([], None) and (None, None); allow value_map=[] when expr_map is set."""
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: PortMapEntry(target_port="y", source_ports=["x"], value_map=[], expr_map=None),
    )
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: PortMapEntry(target_port="y", source_ports=["x"], value_map=None, expr_map=None),
    )
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: PortMapEntry(target_port="y", source_ports=[], value_map=[], expr_map=None),
    )

    # Valid when expr_map is provided alongside value_map=[]
    pm_expr = PortMapEntry(
        target_port="y",
        source_ports=["x"],
        value_map=[],
        expr_map=eq_var_dag("x", "x"),
    )
    assert pm_expr.value_map == []

    # Valid 0-arity constant value_map
    pm_zero = PortMapEntry(
        target_port="y",
        source_ports=[],
        value_map=[([], bool_val(True))],
        expr_map=None,
    )
    assert len(pm_zero.value_map or []) == 1


def test_history_record_active_routes_validation() -> None:
    """Validate ActiveRouteRecord and HistoryRecord.active_routes DAG precedence invariants."""
    # Valid transitive precedence route (e0 -> e1 -> e2) and single-event route
    h_ok = HistoryRecord(
        history_id="h_valid",
        events=["e0", "e1", "e2"],
        precedes=[
            CausalEdge(before_event="e0", after_event="e1"),
            CausalEdge(before_event="e1", after_event="e2"),
        ],
        active_routes=[
            ActiveRouteRecord(
                route_id="r1",
                event_ids=["e0", "e2"],
                input_port="u",
                operative_result_event="e2",
                nonconstant_under_contrasts=True,
            ),
            ActiveRouteRecord(
                route_id="r_single",
                event_ids=["e0"],
                input_port="u",
                operative_result_event="e0",
                nonconstant_under_contrasts=False,
            ),
        ],
    )
    assert len(h_ok.active_routes) == 2

    # Standalone ActiveRouteRecord rejections
    for bad_kwargs in [
        dict(route_id="", event_ids=["e0"], input_port="u", operative_result_event="e0"),
        dict(route_id="  ", event_ids=["e0"], input_port="u", operative_result_event="e0"),
        dict(route_id="r", event_ids=["e0"], input_port="", operative_result_event="e0"),
        dict(route_id="r", event_ids=["e0"], input_port=" \t", operative_result_event="e0"),
        dict(route_id="r", event_ids=["e0"], input_port="u", operative_result_event=""),
        dict(route_id="r", event_ids=[], input_port="u", operative_result_event="e0"),
        dict(route_id="r", event_ids=["", "e0"], input_port="u", operative_result_event="e0"),
        dict(route_id="r", event_ids=["e0", "e0"], input_port="u", operative_result_event="e0"),
        dict(route_id="r", event_ids=["e0"], input_port="u", operative_result_event="e1"),
    ]:
        _assert_pydantic_cfsir(
            CFSIRError,
            lambda kw=bad_kwargs: ActiveRouteRecord(**kw, nonconstant_under_contrasts=True),
        )

    # Duplicate route_id inside HistoryRecord
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: HistoryRecord(
            history_id="h_dup_r",
            events=["e0", "e1"],
            precedes=[CausalEdge(before_event="e0", after_event="e1")],
            active_routes=[
                ActiveRouteRecord(
                    route_id="r1",
                    event_ids=["e0", "e1"],
                    input_port="u",
                    operative_result_event="e1",
                    nonconstant_under_contrasts=True,
                ),
                ActiveRouteRecord(
                    route_id="r1",
                    event_ids=["e0", "e1"],
                    input_port="u2",
                    operative_result_event="e1",
                    nonconstant_under_contrasts=True,
                ),
            ],
        ),
    )

    # Unknown event in route.event_ids
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: HistoryRecord(
            history_id="h_unk",
            events=["e0", "e1"],
            precedes=[CausalEdge(before_event="e0", after_event="e1")],
            active_routes=[
                ActiveRouteRecord(
                    route_id="r1",
                    event_ids=["e0", "missing"],
                    input_port="u",
                    operative_result_event="missing",
                    nonconstant_under_contrasts=True,
                )
            ],
        ),
    )

    # Missing precedence (no edge from e0 to e1)
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: HistoryRecord(
            history_id="h_no_edge",
            events=["e0", "e1"],
            precedes=[],
            active_routes=[
                ActiveRouteRecord(
                    route_id="r1",
                    event_ids=["e0", "e1"],
                    input_port="u",
                    operative_result_event="e1",
                    nonconstant_under_contrasts=True,
                )
            ],
        ),
    )

    # Reversed precedence (e1 -> e0 while operative_result_event is e1)
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: HistoryRecord(
            history_id="h_rev",
            events=["e0", "e1"],
            precedes=[CausalEdge(before_event="e1", after_event="e0")],
            active_routes=[
                ActiveRouteRecord(
                    route_id="r1",
                    event_ids=["e0", "e1"],
                    input_port="u",
                    operative_result_event="e1",
                    nonconstant_under_contrasts=True,
                )
            ],
        ),
    )

    # Cyclic precedes must still raise TopologicalCycleError even when active_routes is non-empty
    constructed_route = ActiveRouteRecord.model_construct(
        route_id="r_cyc",
        event_ids=["e0", "e1"],
        input_port="u",
        operative_result_event="e1",
        nonconstant_under_contrasts=True,
    )
    _assert_pydantic_cfsir(
        TopologicalCycleError,
        lambda: HistoryRecord(
            history_id="h_cyc",
            events=["e0", "e1"],
            precedes=[
                CausalEdge(before_event="e0", after_event="e1"),
                CausalEdge(before_event="e1", after_event="e0"),
            ],
            active_routes=[constructed_route],
        ),
    )

    # Bypassed ActiveRouteRecord.model_construct caught by HistoryRecord._acyclic_precedence
    bad_mc_route = ActiveRouteRecord.model_construct(
        route_id="",
        event_ids=[],
        input_port="",
        operative_result_event="",
        nonconstant_under_contrasts=True,
    )
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: HistoryRecord(
            history_id="h_mc",
            events=["e0"],
            precedes=[],
            active_routes=[bad_mc_route],
        ),
    )


def test_verdicts_finite_floats_and_evaluate_fs_standard() -> None:
    """Reject Inf/NaN across all 11 verdict float fields and reject out-of-contract/overflow FS inputs."""
    non_finite_vals = [float("inf"), float("-inf"), float("nan")]
    valid_pw = PairWeight(edit_id="a1", boundary_id="b0", weight=1.0)
    valid_kc = ContrastClass(class_id="K1", pairs=[("a1", "b0")])

    def _assert_nonfinite(fn: Any, val: float, expect_cfsir_on_inf: bool) -> None:
        if expect_cfsir_on_inf and math.isinf(val) and val > 0:
            _assert_pydantic_cfsir(CFSIRError, fn)
        else:
            with pytest.raises(ValidationError):
                fn()

    for bad in non_finite_vals:
        _assert_nonfinite(lambda v=bad: PairWeight(edit_id="a1", boundary_id="b0", weight=v), bad, True)
        _assert_nonfinite(
            lambda v=bad: GradedStandardFS(
                standard_id="s",
                weights=[valid_pw],
                contrast_classes=[valid_kc],
                epsilon=v,
                require_full_coverage=False,
            ),
            bad,
            True,
        )
        _assert_nonfinite(
            lambda v=bad: ClassErrorEntry(class_id="K1", class_weight=v, error_fraction=0.0, passes=True),
            bad,
            True,
        )
        _assert_nonfinite(
            lambda v=bad: ClassErrorEntry(class_id="K1", class_weight=1.0, error_fraction=v, passes=True),
            bad,
            False,
        )
        _assert_nonfinite(
            lambda v=bad: FSAssessment(
                standard_id="s",
                passes_fs=True,
                per_class_errors=[],
                aggregate_error=v,
                uncovered_measure_fraction=0.0,
                uncovered_pairs=[],
            ),
            bad,
            False,
        )
        _assert_nonfinite(
            lambda v=bad: FSAssessment(
                standard_id="s",
                passes_fs=True,
                per_class_errors=[],
                aggregate_error=0.0,
                uncovered_measure_fraction=v,
                uncovered_pairs=[],
            ),
            bad,
            False,
        )
        _assert_nonfinite(
            lambda v=bad: TrajectoryBoundT2(
                metric_name="L2",
                lipschitz_lambda=v,
                step_defect_eps=0.1,
                initial_error_e0=0.1,
                steps_n=1,
                reactive_step_index=None,
            ),
            bad,
            True,
        )
        _assert_nonfinite(
            lambda v=bad: TrajectoryBoundT2(
                metric_name="L2",
                lipschitz_lambda=0.5,
                step_defect_eps=v,
                initial_error_e0=0.1,
                steps_n=1,
                reactive_step_index=None,
            ),
            bad,
            True,
        )
        _assert_nonfinite(
            lambda v=bad: TrajectoryBoundT2(
                metric_name="L2",
                lipschitz_lambda=0.5,
                step_defect_eps=0.1,
                initial_error_e0=v,
                steps_n=1,
                reactive_step_index=None,
            ),
            bad,
            True,
        )
        _assert_nonfinite(
            lambda v=bad: TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="f1",
                elapsed_ms=v,
                limit_ms=100.0,
                partial_subset_checked=[],
            ),
            bad,
            True,
        )
        _assert_nonfinite(
            lambda v=bad: TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="f1",
                elapsed_ms=10.0,
                limit_ms=v,
                partial_subset_checked=[],
            ),
            bad,
            True,
        )

    # Also verify JSON deserialization rejects overflow-to-Inf (1e309) and Infinity/NaN
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: PairWeight.model_validate_json('{"edit_id":"a1","boundary_id":"b0","weight":1e309}'),
    )
    _assert_pydantic_cfsir(
        CFSIRError,
        lambda: TimeoutDiagnostic.model_validate_json(
            '{"kind":"timeout_diagnostic","stage":"f1","elapsed_ms":Infinity,"limit_ms":1.0,"partial_subset_checked":[]}'
        ),
    )

    # evaluate_fs_standard: out-of-contract contrast class pair rejected
    std_extra = GradedStandardFS(
        standard_id="fs_extra",
        weights=[
            PairWeight(edit_id="a1", boundary_id="b0", weight=0.5),
            PairWeight(edit_id="a_extra", boundary_id="b0", weight=0.5),
        ],
        contrast_classes=[ContrastClass(class_id="K_extra", pairs=[("a_extra", "b0")])],
        epsilon=0.1,
        require_full_coverage=True,
    )
    with pytest.raises(CFSIRError):
        evaluate_fs_standard({("a_extra", "b0")}, std_extra, contract_pairs=[("a1", "b0")])
    with pytest.raises(CFSIRError):
        evaluate_fs_standard(set(), std_extra, contract_pairs=[])

    # evaluate_fs_standard: weight sum overflow guarded with CFSIRError (no Inf / NaN)
    std_overflow = GradedStandardFS(
        standard_id="fs_ovf",
        weights=[
            PairWeight(edit_id="a1", boundary_id="b0", weight=1e308),
            PairWeight(edit_id="a2", boundary_id="b0", weight=1e308),
        ],
        contrast_classes=[ContrastClass(class_id="K_ovf", pairs=[("a1", "b0"), ("a2", "b0")])],
        epsilon=0.1,
        require_full_coverage=True,
    )
    with pytest.raises(CFSIRError):
        evaluate_fs_standard({("a1", "b0")}, std_overflow, contract_pairs=[("a1", "b0"), ("a2", "b0")])


def test_canonical_json_bytes_rejects_non_finite_floats() -> None:
    """canonical_json_bytes must reject model_construct non-finite floats with ValueError."""
    for bad in (float("inf"), float("-inf"), float("nan")):
        pw = PairWeight.model_construct(edit_id="a1", boundary_id="b0", weight=bad)
        with pytest.raises(ValueError):
            canonical_json_bytes(pw)
        with pytest.raises(ValueError):
            compute_ir_handle("pw", pw)


# ---------------------------------------------------------------------------
# 2. T1-3d & BUG-09: canonical_ground_val_key, TupleSort collision, Euclidean mod
# ---------------------------------------------------------------------------


def test_canonical_ground_val_key_all_variants_and_normalization() -> None:
    """canonical_ground_val_key separates all 6 variants and normalizes GroundReal / GroundBitSet."""
    k_bool = canonical_ground_val_key(bool_val(True))
    k_int1 = canonical_ground_val_key(int_val(1))
    k_enum = canonical_ground_val_key(enum_val("True"))
    k_int2 = canonical_ground_val_key(int_val(2))
    k_real2 = canonical_ground_val_key(real_val(2, 1))
    k_bitset = canonical_ground_val_key(bitset_val(0, 1))
    k_tup = canonical_ground_val_key(tuple_val(int_val(0), int_val(1)))

    distinct = [k_bool, k_int1, k_enum, k_int2, k_real2, k_bitset, k_tup]
    assert len(set(distinct)) == len(distinct)

    # Rational equivalence
    r1 = canonical_ground_val_key(real_val(1, 2))
    r2 = canonical_ground_val_key(real_val(2, 4))
    r3 = canonical_ground_val_key(GroundReal.model_construct(kind="real", num=-1, den=-2))
    assert r1 == r2 == r3
    assert canonical_ground_val_key(real_val(0, 1)) == canonical_ground_val_key(real_val(0, 5))

    # BitSet order & duplicate equivalence
    assert canonical_ground_val_key(bitset_val(1, 0, 1)) == canonical_ground_val_key(bitset_val(0, 1))

    # Nested GroundTuple normalization
    t1 = canonical_ground_val_key(tuple_val(real_val(2, 4), bitset_val(2, 0, 2)))
    t2 = canonical_ground_val_key(tuple_val(real_val(1, 2), bitset_val(0, 2)))
    assert t1 == t2

    # Zero denominator raises FragmentViolationError
    with pytest.raises(FragmentViolationError):
        canonical_ground_val_key(GroundReal.model_construct(kind="real", num=1, den=0))


def test_z3_compiler_tuple_sort_collision_matrix_and_fresh_env() -> None:
    """TupleSort collision disambiguation preserves uncollided names and isolates collided ports."""
    bool_s = BoolSort(kind="bool")
    int_r = IntRangeSort(kind="int_range", lo=0, hi=5)
    enum_s = EnumSort(kind="enum", symbols=["s0", "s1"])
    tup_1 = TupleSort(kind="tuple", field_sorts=[ScalarPortSort(sort=bool_s)])

    # 1. Both declaration orders: p (TupleSort) + p__f0 (BoolSort and distinct IntRangeSort)
    for order_rev in (False, True):
        for second_sort in (bool_s, int_r):
            ports = [
                PortDecl(port_id="p", sort=tup_1),
                PortDecl(port_id="p__f0", sort=second_sort),
            ]
            if order_rev:
                ports.reverse()
            b = ExprBuilder()
            t_v = b.var("p")
            e1 = b.eq(b.tuple_proj(t_v, 0), b.bool_const(True))
            val_2 = bool_val(False) if isinstance(second_sort, BoolSort) else int_val(3)
            e2 = b.eq(b.var("p__f0"), b.const(val_2))
            b.and_(e1, e2)
            org = _simple_org(
                ports,
                [CompDecl(comp_id="c", footprint=["p", "p__f0"])],
                [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b.build()))],
            )
            co = CompiledOrg(org)
            assert len(co.port_z3_names["p"]) == 1
            assert len(co.port_z3_names["p__f0"]) == 1
            assert co.port_z3_names["p"][0] != co.port_z3_names["p__f0"][0]
            assert not z3.eq(co.port_vars["p"][0], co.port_vars["p__f0"][0])

            s = z3.Solver(ctx=co.ctx)
            s.add(co.sol_formula("1", "b0"))
            assert s.check() == z3.sat
            m = s.model()
            assert co.decode_port_val(m, "p") == tuple_val(bool_val(True))
            assert co.decode_port_val(m, "p__f0") == val_2

    # 2. Chained collisions + explicit collision with __tup_p__f0_1
    tup_2 = TupleSort(kind="tuple", field_sorts=[ScalarPortSort(sort=bool_s), ScalarPortSort(sort=enum_s)])
    ports_chain = [
        PortDecl(port_id="p", sort=tup_2),
        PortDecl(port_id="p__f0", sort=tup_1),
        PortDecl(port_id="p__f0__f0", sort=int_r),
        PortDecl(port_id="__tup_p__f0_1", sort=bool_s),
    ]
    b_chain = ExprBuilder()
    b_chain.and_(
        b_chain.eq(b_chain.tuple_proj(b_chain.var("p"), 0), b_chain.bool_const(True)),
        b_chain.eq(b_chain.tuple_proj(b_chain.var("p"), 1), b_chain.enum_const("s1")),
        b_chain.eq(b_chain.tuple_proj(b_chain.var("p__f0"), 0), b_chain.bool_const(False)),
        b_chain.eq(b_chain.var("p__f0__f0"), b_chain.int_const(4)),
        b_chain.eq(b_chain.var("__tup_p__f0_1"), b_chain.bool_const(False)),
    )
    org_chain = _simple_org(
        ports_chain,
        [CompDecl(comp_id="c", footprint=["p", "p__f0", "p__f0__f0", "__tup_p__f0_1"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_chain.build()))],
    )
    co_chain = CompiledOrg(org_chain)
    all_decl_names = [v.decl().name() for pid in co_chain.port_order for v in co_chain.port_vars[pid]]
    assert len(all_decl_names) == len(set(all_decl_names))
    s_c = z3.Solver(ctx=co_chain.ctx)
    s_c.add(co_chain.sol_formula("1", "b0"))
    assert s_c.check() == z3.sat

    # 3. make_fresh_port_env collision isolation + duplicate port_ids deduplication
    # Include a port whose name matches the next seq pattern for prefix="z1"
    next_seq = getattr(co_chain.ctx, "_fable_env_seq", 0) + 1
    colliding_pid = f"z1_{next_seq}__s__x"
    org_fresh = _simple_org(
        [
            PortDecl(port_id="p", sort=tup_1),
            PortDecl(port_id="p__f0", sort=bool_s),
            PortDecl(port_id="x", sort=bool_s),
            PortDecl(port_id=colliding_pid, sort=bool_s),
            PortDecl(port_id="b_2__s__c", sort=bool_s),
            PortDecl(port_id="c", sort=bool_s),
        ],
        [CompDecl(comp_id="c0", footprint=["p", "p__f0", "x", colliding_pid, "b_2__s__c", "c"])],
        [RelationEntry(comp_id="c0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_fresh = CompiledOrg(org_fresh)
    env_z1, vars_z1, _ = co_fresh.make_fresh_port_env("z1", port_ids=["p", "p__f0", "x", "x"])
    assert len(vars_z1) == 3  # deduplicated "x"
    assert not z3.eq(env_z1["p"][0], env_z1["p__f0"][0])

    seq_before = getattr(co_fresh.ctx, "_fable_env_seq", 0)
    # seq will be seq_before + 1 on call 1, seq_before + 2 on call 2
    # Also test colliding prefixes explicitly
    env_a, vars_a, _ = co_fresh.make_fresh_port_env("a", port_ids=["b_2__s__c"])
    env_b, vars_b, _ = co_fresh.make_fresh_port_env(f"a_{seq_before + 1}__s__b", port_ids=["c"])
    assert vars_a[0].decl().name() != vars_b[0].decl().name()
    declared_names = {v.decl().name() for pid in co_fresh.port_order for v in co_fresh.port_vars[pid]}
    fresh_names = {v.decl().name() for v in vars_z1 + vars_a + vars_b}
    assert declared_names.isdisjoint(fresh_names)
    assert len(fresh_names) == len(vars_z1) + len(vars_a) + len(vars_b)

    # 4. Shared-context second CompiledOrg with colliding symbol name avoids sort/symbol clash
    org_shared_2 = _simple_org(
        [PortDecl(port_id="x", sort=IntRangeSort(kind="int_range", lo=0, hi=5))],
        [CompDecl(comp_id="c2", footprint=["x"])],
        [RelationEntry(comp_id="c2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_shared_2 = CompiledOrg(org_shared_2, ctx=co_fresh.ctx)
    assert not z3.eq(co_fresh.port_vars["x"][0], co_shared_2.port_vars["x"][0])
    assert co_shared_2.port_z3_names["x"][0] != co_fresh.port_z3_names["x"][0]


def test_z3_compiler_euclidean_mod_negative_divisor() -> None:
    """Constant-folded mod matches Z3 Euclidean semantics for negative dividends and divisors."""
    # 1. Multi-point matrix over positive and negative dividends/divisors
    b_mat = ExprBuilder()
    mat_eqs = []
    for a in (-7, -1, 0, 1, 7):
        for d in (-3, -2, 2, 3):
            expected = a % abs(d)
            lhs = b_mat.mod(b_mat.int_const(a), b_mat.int_const(d))
            mat_eqs.append(b_mat.eq(lhs, b_mat.int_const(expected)))
    b_mat.and_(*mat_eqs)
    org_mat = _simple_org(
        [PortDecl(port_id="z", sort=IntSort(kind="int", lower_bound=0, upper_bound=1))],
        [CompDecl(comp_id="c", footprint=["z"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_mat.build()))],
    )
    co_mat = validate_static_and_algebra(org_mat)
    s_mat = z3.Solver(ctx=co_mat.ctx)
    s_mat.add(co_mat.sol_formula("1", "b0"))
    assert s_mat.check() == z3.sat

    # 2. Exhaustive check inside SymFiniteRel + ExprFiniteForAll -> in_set
    ports = [
        PortDecl(port_id="x", sort=IntRangeSort(kind="int_range", lo=-5, hi=5)),
        PortDecl(port_id="fs", sort=FiniteSetSort(kind="finite_set", universe_size=4)),
    ]
    b = ExprBuilder()
    # Assert x == -1 and fs == {2} and finite_forall(i in [-1, -1]: in_set(mod(i, -3), fs))
    c_x = b.eq(b.var("x"), b.int_const(-1))
    c_fs = b.eq(b.var("fs"), b.bitset_const([2]))
    c_fa = b.finite_forall(
        "i",
        -1,
        -1,
        lambda sb: sb.in_set(sb.mod(sb.var("i"), sb.int_const(-3)), sb.var("fs")),
    )
    b.and_(c_x, c_fs, c_fa)
    org_fin = _simple_org(
        ports,
        [CompDecl(comp_id="c", footprint=["x", "fs"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b.build()))],
    )
    co_fin = validate_static_and_algebra(org_fin)
    s = z3.Solver(ctx=co_fin.ctx)
    s.add(co_fin.sol_formula("1", "b0"))
    assert s.check() == z3.sat

    # QF_LIA check: mod(-1, -3) == 2 and variable mod(y, -3)
    b_lia = ExprBuilder()
    b_lia.and_(
        b_lia.eq(b_lia.var("y"), b_lia.mod(b_lia.int_const(-1), b_lia.int_const(-3))),
        b_lia.eq(b_lia.mod(b_lia.int_const(-5), b_lia.int_const(-3)), b_lia.int_const(1)),
    )
    org_lia = _simple_org(
        [PortDecl(port_id="y", sort=IntSort(kind="int", lower_bound=-10, upper_bound=10))],
        [CompDecl(comp_id="c", footprint=["y"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_lia.build()))],
    )
    co_lia = validate_static_and_algebra(org_lia)
    s2 = z3.Solver(ctx=co_lia.ctx)
    s2.add(co_lia.sol_formula("1", "b0"))
    assert s2.check() == z3.sat
    assert co_lia.decode_port_val(s2.model(), "y") == int_val(2)


# ---------------------------------------------------------------------------
# 3. T1-3f: algebra_checks.py timeouts, EditCompositeTag, exposure, solver pop
# ---------------------------------------------------------------------------


def test_algebra_checks_timeout_normalization_unknown_and_echo_budget(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify timeout_ms clamping >= 1, z3.unknown -> TimeoutError, and t0 budget across 5-witness loop."""
    ports = [PortDecl(port_id="x", sort=IntRangeSort(kind="int_range", lo=0, hi=5))]
    org = _simple_org(
        ports,
        [CompDecl(comp_id="c", footprint=["x"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )

    # 1. Timeout normalization <= 0 -> 1 and no 3000ms clamp in validate_and_echo_organization
    recorded_timeouts: list[int] = []
    orig_set = z3.Solver.set

    def spy_set(self: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            recorded_timeouts.append(int(args[1]))
        elif "timeout" in kwargs:
            recorded_timeouts.append(int(kwargs["timeout"]))
        return orig_set(self, *args, **kwargs)

    monkeypatch.setattr(z3.Solver, "set", spy_set)
    co = validate_static_and_algebra(org, timeout_ms=-5)
    assert co is not None
    assert recorded_timeouts and all(t == 1 for t in recorded_timeouts)

    recorded_timeouts.clear()
    out_50 = validate_and_echo_organization(
        DefineOrganizationInput(organization=org, reparameterizations=[]),
        max_witnesses=3,
        timeout_ms=50,
    )
    assert out_50.is_error is False
    assert recorded_timeouts and all(1 <= t <= 50 for t in recorded_timeouts)

    # 2. Fake clock exhausting budget inside 5-witness loop returns clean TimeoutError output
    import fable_harness.kernel.algebra_checks as ac_mod

    tick = {"val": 100.0}

    def fake_clock() -> float:
        cur = tick["val"]
        tick["val"] += 0.040  # 40ms per call; 50ms total runs out inside witness loop
        return cur

    monkeypatch.setattr(ac_mod.time, "perf_counter", fake_clock)
    out_budget = validate_and_echo_organization(
        DefineOrganizationInput(organization=org, reparameterizations=[]),
        max_witnesses=5,
        timeout_ms=50,
    )
    assert out_budget.is_error is True
    assert out_budget.handle == ""
    parsed_budget = json.loads(out_budget.echo_json)
    assert parsed_budget["error_type"] == "TimeoutError"
    monkeypatch.undo()

    # 3. Simulated z3.unknown at domain check (L91) -> TimeoutError (never EmptyDomainError)
    orig_check = z3.Solver.check
    call_n = {"n": 0}

    def check_unknown_first(self: z3.Solver, *args: Any) -> Any:
        call_n["n"] += 1
        if call_n["n"] == 1:
            return z3.unknown
        return orig_check(self, *args)

    monkeypatch.setattr(z3.Solver, "check", check_unknown_first)
    with pytest.raises(TimeoutError):
        validate_static_and_algebra(org, timeout_ms=100)
    call_n["n"] = 0
    out_dom_unk = validate_and_echo_organization(
        DefineOrganizationInput(organization=org, reparameterizations=[]),
        timeout_ms=100,
    )
    assert out_dom_unk.is_error is True
    assert json.loads(out_dom_unk.echo_json)["error_type"] == "TimeoutError"
    monkeypatch.undo()

    # 4. Simulated z3.unknown at cylinder check (L184) -> TimeoutError (never PortSetCylinderError)
    org_ps = _simple_org(
        ports,
        [CompDecl(comp_id="c", footprint=["x"])],
        [
            RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="c",
                edit_id="set_x",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("x", 1)),
            ),
        ],
        edits=[
            EditDecl(
                edit_id="set_x",
                repl=["c"],
                edit_tag=EditPortSetTag(
                    kind="port_set", port_id="x", assigned_comp_id="c", target_values=[int_val(1)]
                ),
            )
        ],
    )
    call_n["n"] = 0

    def check_unknown_second(self: z3.Solver, *args: Any) -> Any:
        call_n["n"] += 1
        if call_n["n"] == 2:
            return z3.unknown
        return orig_check(self, *args)

    monkeypatch.setattr(z3.Solver, "check", check_unknown_second)
    with pytest.raises(TimeoutError):
        validate_static_and_algebra(org_ps, timeout_ms=100)
    monkeypatch.undo()

    # 5. Simulated z3.unknown at witness enumeration loop
    call_n["n"] = 0

    def check_unknown_witness(self: z3.Solver, *args: Any) -> Any:
        call_n["n"] += 1
        if call_n["n"] >= 2:
            return z3.unknown
        return orig_check(self, *args)

    monkeypatch.setattr(z3.Solver, "check", check_unknown_witness)
    out_wit_unk = validate_and_echo_organization(
        DefineOrganizationInput(organization=org, reparameterizations=[]),
        max_witnesses=5,
        timeout_ms=100,
    )
    assert out_wit_unk.is_error is True
    assert json.loads(out_wit_unk.echo_json)["error_type"] == "TimeoutError"


def test_algebra_checks_edit_composite_same_component_cylinders() -> None:
    """Validate multi-PortSet EditCompositeTag cylinders on the same component."""
    ports = [
        PortDecl(port_id="x", sort=BoolSort(kind="bool")),
        PortDecl(port_id="y", sort=BoolSort(kind="bool")),
        PortDecl(port_id="z", sort=BoolSort(kind="bool")),
    ]
    comp = CompDecl(comp_id="c", footprint=["x", "y", "z"])

    # Valid pure 2-port cylinder on c: x == True and y == False (z unrestricted)
    b_pure = ExprBuilder()
    b_pure.and_(
        b_pure.eq(b_pure.var("x"), b_pure.bool_const(True)),
        b_pure.eq(b_pure.var("y"), b_pure.bool_const(False)),
    )
    edit_comp = EditDecl(
        edit_id="set_xy",
        repl=["c"],
        edit_tag=EditCompositeTag(
            kind="composite",
            sub_tags=[
                EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="c", target_values=[bool_val(True)]),
                EditPortSetTag(kind="port_set", port_id="y", assigned_comp_id="c", target_values=[bool_val(False)]),
            ],
        ),
    )
    org_pure = _simple_org(
        ports,
        [comp],
        [
            RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="c", edit_id="set_xy", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_pure.build())),
        ],
        edits=[edit_comp],
    )
    co_pure = validate_static_and_algebra(org_pure)
    assert ("set_xy", "b0", True) in getattr(co_pure, "port_set_cylinders", [])

    # Illegal extra constraint on z inside same-component composite cylinder -> PortSetCylinderError
    b_bad = ExprBuilder()
    b_bad.and_(
        b_bad.eq(b_bad.var("x"), b_bad.bool_const(True)),
        b_bad.eq(b_bad.var("y"), b_bad.bool_const(False)),
        b_bad.eq(b_bad.var("z"), b_bad.bool_const(True)),
    )
    org_bad = _simple_org(
        ports,
        [comp],
        [
            RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="c", edit_id="set_xy", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_bad.build())),
        ],
        edits=[edit_comp],
    )
    with pytest.raises(PortSetCylinderError):
        validate_static_and_algebra(org_bad)

    # EditPortSetTag + EditCompDeleteTag on same component c (deleted to FullRel) -> skipped cleanly
    edit_ps_del = EditDecl(
        edit_id="ps_and_del",
        repl=["c"],
        edit_tag=EditCompositeTag(
            kind="composite",
            sub_tags=[
                EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="c", target_values=[bool_val(True)]),
                EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["c"]),
            ],
        ),
    )
    org_ps_del = _simple_org(
        ports,
        [comp],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        edits=[edit_ps_del],
    )
    validate_static_and_algebra(org_ps_del)

    # EditPortSetTag + EditReportingTag on same component c -> skips pure cylinder check on c
    b_base_rep = ExprBuilder()
    b_base_rep.eq(b_base_rep.var("z"), b_base_rep.var("y"))
    b_edit_rep = ExprBuilder()
    b_edit_rep.and_(
        b_edit_rep.eq(b_edit_rep.var("x"), b_edit_rep.bool_const(True)),
        b_edit_rep.eq(b_edit_rep.var("z"), b_edit_rep.bool_const(True)),
    )
    edit_ps_rep = EditDecl(
        edit_id="ps_and_rep",
        repl=["c"],
        edit_tag=EditCompositeTag(
            kind="composite",
            sub_tags=[
                EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="c", target_values=[bool_val(True)]),
                EditReportingTag(kind="reporting_edit", reported_port_id="z", source_port_id="y", reporting_comp_id="c"),
            ],
        ),
    )
    org_ps_rep = _simple_org(
        ports,
        [comp],
        [
            RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_base_rep.build())),
            RelationEntry(comp_id="c", edit_id="ps_and_rep", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_edit_rep.build())),
        ],
        edits=[edit_ps_rep],
    )
    validate_static_and_algebra(org_ps_rep)

    # model_construct bypassing repl membership -> PortSetCylinderError
    bad_edit_mc = EditDecl.model_construct(
        edit_id="set_xy_mc",
        repl=[],
        edit_tag=EditCompositeTag(
            kind="composite",
            sub_tags=[
                EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="c", target_values=[bool_val(True)]),
            ],
        ),
    )
    org_mc = OrganizationIR.model_construct(
        org_id="mc_comp",
        ports=ports,
        components=[comp],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")), bad_edit_mc],
        compose_table=[],
        relations=[RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    with pytest.raises(PortSetCylinderError):
        validate_static_and_algebra(org_mc)

    # Two EditPortSetTags on the SAME port on component c (x in {0,1} and x in {1,2} -> x == 1)
    ports_same = [
        PortDecl(port_id="x", sort=IntRangeSort(kind="int_range", lo=0, hi=2)),
        PortDecl(port_id="y", sort=BoolSort(kind="bool")),
    ]
    comp_same = CompDecl(comp_id="c", footprint=["x", "y"])
    edit_same_port = EditDecl(
        edit_id="set_x_inter",
        repl=["c"],
        edit_tag=EditCompositeTag(
            kind="composite",
            sub_tags=[
                EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="c", target_values=[int_val(0), int_val(1)]),
                EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="c", target_values=[int_val(1), int_val(2)]),
            ],
        ),
    )
    org_same_ok = _simple_org(
        ports_same,
        [comp_same],
        [
            RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="c", edit_id="set_x_inter", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("x", 1))),
        ],
        edits=[edit_same_port],
    )
    validate_static_and_algebra(org_same_ok)
    org_same_bad = _simple_org(
        ports_same,
        [comp_same],
        [
            RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="c", edit_id="set_x_inter", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("x", 0))),
        ],
        edits=[edit_same_port],
    )
    with pytest.raises(PortSetCylinderError):
        validate_static_and_algebra(org_same_bad)


def test_algebra_checks_exposure_completeness_and_shared_pop_failure(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Confirm check_exposure_completeness detects all defect kinds and shared solver pop failure invalidates."""
    d_org = _simple_org(
        [
            PortDecl(port_id="x", sort=BoolSort(kind="bool")),
            PortDecl(port_id="z", sort=BoolSort(kind="bool")),
        ],
        [
            CompDecl(comp_id="j1", footprint=["x", "z"]),
            CompDecl(comp_id="j2", footprint=["z"]),
        ],
        [
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    e_org = _simple_org(
        [PortDecl(port_id="y", sort=BoolSort(kind="bool"))],
        [CompDecl(comp_id="k1", footprint=["y"])],
        [RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_d = CompiledOrg(d_org)
    co_e = CompiledOrg(e_org)

    t_ok = TransportIR(
        transport_id="t_ok",
        src_org_id="D",
        dst_org_id="E",
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k1", target_comps=["j1"])],
        pi=[PortMapEntry(target_port="y", source_ports=["x", "z"], value_map=None, expr_map=eq_var_dag("x", "z"))],
    )
    assert check_exposure_completeness(co_d, co_e, t_ok, ["k1"]) is None

    # Unknown active component
    d1 = check_exposure_completeness(co_d, co_e, t_ok, ["missing_k"])
    assert isinstance(d1, ExposureDefect)

    # Missing pi entry
    t_no_pi = TransportIR(
        transport_id="t_npi",
        src_org_id="D",
        dst_org_id="E",
        tau=[],
        sigma=[],
        lam=[AnchorMapEntry(model_comp="k1", target_comps=["j1"])],
        pi=[],
    )
    d2 = check_exposure_completeness(co_d, co_e, t_no_pi, ["k1"])
    assert isinstance(d2, ExposureDefect)

    # Fault injection on z3.Solver.pop during validate_static_and_algebra
    def broken_pop(self: z3.Solver) -> None:
        raise RuntimeError("injected pop failure")

    monkeypatch.setattr(z3.Solver, "pop", broken_pop)
    with pytest.raises(RuntimeError, match="injected pop failure"):
        validate_static_and_algebra(e_org)


# ---------------------------------------------------------------------------
# 4. T1-3a: roles.py slice cap removal, AlgebraicNumRef, push/pop & cache safety
# ---------------------------------------------------------------------------


def _build_slice_test_org(m_sort: Any, thresh: int | tuple[int, int]) -> OrganizationIR:
    """Build org where w depends on u ONLY at the top slice outside the old cap of 8."""
    ports = [
        PortDecl(port_id="u", sort=BoolSort(kind="bool")),
        PortDecl(port_id="m", sort=m_sort),
        PortDecl(port_id="w", sort=BoolSort(kind="bool")),
    ]
    # c_u: FullRel, c_m: FullRel
    # c_w: Or(m < thresh, w == u) so for m < thresh, w is unrestricted {False, True} (same as baseline),
    #      while for m >= thresh, w == u! Under intervention u=True, proj_{[w]}(Sol_D) == {False, True}
    #      if any m < thresh exists, ONLY slicing on m >= thresh detects u -> w!
    b_w = ExprBuilder()
    if isinstance(thresh, tuple):
        m_cond = b_w.lt(b_w.var("m"), b_w.real_const(thresh[0], thresh[1]))
    else:
        m_cond = b_w.lt(b_w.var("m"), b_w.int_const(thresh))
    b_w.or_(m_cond, b_w.eq(b_w.var("w"), b_w.var("u")))

    spec_w = (
        SMTRel(kind="smt_rel", fragment="QF_LRA" if isinstance(m_sort, RealSort) else "QF_LIA", expr=b_w.build())
        if isinstance(m_sort, (IntSort, RealSort))
        else SymFiniteRel(kind="sym_finite_rel", expr=b_w.build())
    )
    b_m = ExprBuilder()
    if isinstance(m_sort, RealSort):
        # Constrain m <= 12.0 so [0, 12]
        b_m.le(b_m.var("m"), b_m.real_const(12, 1))
        spec_m: Any = SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_m.build())
    elif isinstance(m_sort, IntSort):
        b_m.le(b_m.var("m"), b_m.int_const(12))
        spec_m = SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_m.build())
    else:
        spec_m = FullRel(kind="full_rel")

    edit_u = EditDecl(
        edit_id="set_u_t",
        repl=["cu"],
        edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)]),
    )
    edit_w = EditDecl(
        edit_id="set_w_f",
        repl=["cw"],
        edit_tag=EditPortSetTag(kind="port_set", port_id="w", assigned_comp_id="cw", target_values=[bool_val(False)]),
    )
    return _simple_org(
        ports,
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cm", footprint=["m"]),
            CompDecl(comp_id="cw", footprint=["u", "m", "w"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=spec_m),
            RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=spec_w),
            RelationEntry(
                comp_id="cu",
                edit_id="set_u_t",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True)),
            ),
            RelationEntry(
                comp_id="cw",
                edit_id="set_w_f",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False)),
            ),
        ],
        edits=[edit_u, edit_w],
    )


def test_roles_slice_cap_removed_across_finite_and_infinite_sorts() -> None:
    """Slice mode detects downstream effects beyond the old 8-point slice cap."""
    contract = [("1", "b0"), ("set_u_t", "b0"), ("set_w_f", "b0")]

    # 1. IntRange(0, 8): 9 values (previously skipped m == 8)
    co_8 = CompiledOrg(_build_slice_test_org(IntRangeSort(kind="int_range", lo=0, hi=8), 8))
    res_8 = derive_roles(co_8, contract, masking_mode_override="slice")
    assert ("w", "u") in res_8.downstream
    assert len(getattr(co_8, "_roles_proj_slice_cache")[("m", "1", "b0")]) == 9

    # 2. IntRange(0, 100): >= 64 values (ps_m is None -> projections_equal([w, m]))
    co_100 = CompiledOrg(_build_slice_test_org(IntRangeSort(kind="int_range", lo=0, hi=100), 100))
    res_100 = derive_roles(co_100, contract, masking_mode_override="slice")
    assert ("w", "u") in res_100.downstream

    # 3. IntSort (unbounded / half-bounded)
    co_int = CompiledOrg(_build_slice_test_org(IntSort(kind="int", lower_bound=0, upper_bound=None), 12))
    res_int = derive_roles(co_int, contract, masking_mode_override="slice")
    assert ("w", "u") in res_int.downstream

    # 4. RealSort (continuous)
    co_real = CompiledOrg(_build_slice_test_org(RealSort(kind="real", nonnegative=True, strictly_positive=False), (12, 1)))
    res_real = derive_roles(co_real, contract, masking_mode_override="slice")
    assert ("w", "u") in res_real.downstream

    # 5. True non-downstream control in slice mode with > 8 values (no false positive)
    b_indep = ExprBuilder()
    b_indep.eq(b_indep.var("w"), b_indep.ge(b_indep.var("m"), b_indep.int_const(10)))
    org_indep = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="m", sort=IntRangeSort(kind="int_range", lo=0, hi=20)),
            PortDecl(port_id="w", sort=BoolSort(kind="bool")),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cm", footprint=["m"]),
            CompDecl(comp_id="cw", footprint=["m", "w"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_indep.build())),
            RelationEntry(comp_id="cu", edit_id="set_u_t", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cw", edit_id="set_w_f", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False))),
        ],
        edits=[
            EditDecl(
                edit_id="set_u_t",
                repl=["cu"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)]),
            ),
            EditDecl(
                edit_id="set_w_f",
                repl=["cw"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="w", assigned_comp_id="cw", target_values=[bool_val(False)]),
            ),
        ],
    )
    res_indep = derive_roles(CompiledOrg(org_indep), contract, masking_mode_override="slice")
    assert res_indep.downstream == []

    # 6. Empty baseline Sol_D(1, b0) (both 1 and set_u_t empty) in slice mode -> downstream == []
    b_unsat = ExprBuilder()
    b_unsat.and_(
        b_unsat.lt(b_unsat.var("m"), b_unsat.int_const(0)),
        b_unsat.gt(b_unsat.var("m"), b_unsat.int_const(100)),
    )
    org_empty = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="m", sort=IntRangeSort(kind="int_range", lo=0, hi=100)),
            PortDecl(port_id="w", sort=BoolSort(kind="bool")),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cm", footprint=["m"]),
            CompDecl(comp_id="cw", footprint=["w"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_unsat.build())),
            RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cu", edit_id="set_u_t", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cw", edit_id="set_w_f", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False))),
        ],
        edits=[
            EditDecl(
                edit_id="set_u_t",
                repl=["cu"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)]),
            ),
            EditDecl(
                edit_id="set_w_f",
                repl=["cw"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="w", assigned_comp_id="cw", target_values=[bool_val(False)]),
            ),
        ],
    )
    res_empty = derive_roles(CompiledOrg(org_empty), contract, masking_mode_override="slice")
    assert res_empty.downstream == []


def test_roles_algebraic_num_ref_pure_enum_bv_and_slice() -> None:
    """projections_equal and derive_roles handle AlgebraicNumRef across Pure Real, Enum+Real, BV+Real, and slice."""
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)

    # 1. Pure Real: h^2 == 2 (positive only vs +/-), s == If(u, h, -h)
    def _sq2_dag(port: str, pos_only: bool = False) -> ExprDAG:
        b = ExprBuilder()
        sq = b.eq(b.mul(b.var(port), b.var(port)), b.real_const(2, 1))
        if pos_only:
            b.and_(sq, b.gt(b.var(port), b.real_const(0, 1)))
        return b.build()

    b_pure_s = ExprBuilder()
    b_pure_s.eq(
        b_pure_s.var("s"),
        b_pure_s.ite(b_pure_s.var("u"), b_pure_s.var("h"), b_pure_s.neg(b_pure_s.var("h"))),
    )
    b_pure_h3 = ExprBuilder()
    b_pure_h3.and_(
        b_pure_h3.eq(b_pure_h3.mul(b_pure_h3.var("h"), b_pure_h3.var("h")), b_pure_h3.real_const(3, 1)),
        b_pure_h3.gt(b_pure_h3.var("h"), b_pure_h3.real_const(0, 1)),
    )
    org_pure = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="s", sort=r_any),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="ch", footprint=["h"]),
            CompDecl(comp_id="cs", footprint=["u", "h", "s"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_sq2_dag("h", pos_only=True))),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_pure_s.build())),
            RelationEntry(comp_id="cu", edit_id="set_ut", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
        ],
        edits=[
            EditDecl(
                edit_id="set_ut",
                repl=["cu"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)]),
            ),
            EditDecl(
                edit_id="set_s0",
                repl=["cs"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)]),
            ),
        ],
    )
    co_pure = CompiledOrg(org_pure)
    phi_sq2 = co_pure.sol_formula("1", "b0")
    phi_sq3 = co_pure.compile_relation_spec("ch", SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_pure_h3.build()))
    assert projections_equal(co_pure, ["h"], phi_sq2, phi_sq2) is True
    assert projections_equal(co_pure, ["h"], phi_sq2, z3.And(phi_sq3, co_pure.all_domain_constraints())) is False
    res_pure = derive_roles(co_pure, [("1", "b0"), ("set_ut", "b0"), ("set_s0", "b0")])
    assert ("s", "u") in res_pure.downstream

    # 1b. Pure Real-only AlgebraicNumRef without Bool ports (exercises _ensure_pair_warm not_m1 on AlgebraicNumRef)
    b_h_eq_s = ExprBuilder()
    b_h_eq_s.eq(b_h_eq_s.var("s"), b_h_eq_s.var("h"))
    org_pure_only = _simple_org(
        [
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="s", sort=r_any),
        ],
        [
            CompDecl(comp_id="ch", footprint=["h"]),
            CompDecl(comp_id="cs", footprint=["h", "s"]),
        ],
        [
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_sq2_dag("h", pos_only=True))),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_h_eq_s.build())),
            RelationEntry(comp_id="ch", edit_id="set_h1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("h", real_val(1, 1)))),
            RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
        ],
        edits=[
            EditDecl(
                edit_id="set_h1",
                repl=["ch"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="h", assigned_comp_id="ch", target_values=[real_val(1, 1)]),
            ),
            EditDecl(
                edit_id="set_s0",
                repl=["cs"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)]),
            ),
        ],
    )
    res_pure_only = derive_roles(CompiledOrg(org_pure_only), [("1", "b0"), ("set_h1", "b0"), ("set_s0", "b0")])
    assert ("s", "h") in res_pure_only.downstream

    # 2. Enum + Real with AlgebraicNumRef
    b_enum_s = ExprBuilder()
    b_enum_s.eq(
        b_enum_s.var("s"),
        b_enum_s.ite(
            b_enum_s.eq(b_enum_s.var("e"), b_enum_s.enum_const("pos")),
            b_enum_s.var("h"),
            b_enum_s.neg(b_enum_s.var("h")),
        ),
    )
    org_enum = _simple_org(
        [
            PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["pos", "neg"])),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="s", sort=r_any),
        ],
        [
            CompDecl(comp_id="ce", footprint=["e"]),
            CompDecl(comp_id="ch", footprint=["h"]),
            CompDecl(comp_id="cs", footprint=["e", "h", "s"]),
        ],
        [
            RelationEntry(comp_id="ce", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_sq2_dag("h", pos_only=True))),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_enum_s.build())),
            RelationEntry(comp_id="ce", edit_id="set_ep", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("e", "pos"))),
            RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
        ],
        edits=[
            EditDecl(
                edit_id="set_ep",
                repl=["ce"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="e", assigned_comp_id="ce", target_values=[enum_val("pos")]),
            ),
            EditDecl(
                edit_id="set_s0",
                repl=["cs"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)]),
            ),
        ],
    )
    co_enum = CompiledOrg(org_enum)
    assert projections_equal(co_enum, ["h", "e"], co_enum.sol_formula("1", "b0"), co_enum.sol_formula("1", "b0")) is True
    assert projections_equal(co_enum, ["h", "e"], co_enum.sol_formula("set_ep", "b0"), co_enum.sol_formula("1", "b0")) is False
    assert projections_equal(co_enum, ["s", "e"], co_enum.sol_formula("set_ep", "b0"), co_enum.sol_formula("1", "b0")) is False
    res_enum = derive_roles(co_enum, [("1", "b0"), ("set_ep", "b0"), ("set_s0", "b0")])
    assert ("s", "e") in res_enum.downstream

    # 3. BitVec (FiniteSetSort) + Real with AlgebraicNumRef (bridged via BoolSort u)
    b_bv_link = ExprBuilder()
    b_bv_link.eq(
        b_bv_link.var("u"),
        b_bv_link.in_set(b_bv_link.int_const(0), b_bv_link.var("bv")),
    )
    b_bv_s = ExprBuilder()
    b_bv_s.eq(
        b_bv_s.var("s"),
        b_bv_s.ite(
            b_bv_s.var("u"),
            b_bv_s.var("h"),
            b_bv_s.neg(b_bv_s.var("h")),
        ),
    )
    org_bv = _simple_org(
        [
            PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=2)),
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="s", sort=r_any),
        ],
        [
            CompDecl(comp_id="cbv", footprint=["bv"]),
            CompDecl(comp_id="clink", footprint=["bv", "u"]),
            CompDecl(comp_id="ch", footprint=["h"]),
            CompDecl(comp_id="cs", footprint=["u", "h", "s"]),
        ],
        [
            RelationEntry(comp_id="cbv", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="clink", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_bv_link.build())),
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_sq2_dag("h", pos_only=True))),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_bv_s.build())),
            RelationEntry(comp_id="cbv", edit_id="set_bv0", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("bv", bitset_val(0)))),
            RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
        ],
        edits=[
            EditDecl(
                edit_id="set_bv0",
                repl=["cbv"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="bv", assigned_comp_id="cbv", target_values=[bitset_val(0)]),
            ),
            EditDecl(
                edit_id="set_s0",
                repl=["cs"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)]),
            ),
        ],
    )
    co_bv = CompiledOrg(org_bv)
    assert projections_equal(co_bv, ["h", "bv"], co_bv.sol_formula("1", "b0"), co_bv.sol_formula("1", "b0")) is True
    assert projections_equal(co_bv, ["h", "bv"], co_bv.sol_formula("set_bv0", "b0"), co_bv.sol_formula("1", "b0")) is False
    assert projections_equal(co_bv, ["s", "bv"], co_bv.sol_formula("set_bv0", "b0"), co_bv.sol_formula("1", "b0")) is False
    res_bv = derive_roles(co_bv, [("1", "b0"), ("set_bv0", "b0"), ("set_s0", "b0")])
    assert ("s", "bv") in res_bv.downstream

    # 4. Slice mode with AlgebraicNumRef masking port m (m^2 == 2, w == (u if m > 0 else False))
    b_sl_w = ExprBuilder()
    b_sl_w.ite(
        b_sl_w.gt(b_sl_w.var("m"), b_sl_w.real_const(0, 1)),
        b_sl_w.eq(b_sl_w.var("w"), b_sl_w.var("u")),
        b_sl_w.eq(b_sl_w.var("w"), b_sl_w.bool_const(False)),
    )
    org_alg_slice = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="m", sort=r_any),
            PortDecl(port_id="w", sort=BoolSort(kind="bool")),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cm", footprint=["m"]),
            CompDecl(comp_id="cw", footprint=["u", "m", "w"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_sq2_dag("m", pos_only=False))),
            RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_sl_w.build())),
            RelationEntry(comp_id="cu", edit_id="set_ut", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cw", edit_id="set_wf", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False))),
        ],
        edits=[
            EditDecl(
                edit_id="set_ut",
                repl=["cu"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)]),
            ),
            EditDecl(
                edit_id="set_wf",
                repl=["cw"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="w", assigned_comp_id="cw", target_values=[bool_val(False)]),
            ),
        ],
    )
    co_alg_sl = CompiledOrg(org_alg_slice)
    res_alg_sl = derive_roles(co_alg_sl, [("1", "b0"), ("set_ut", "b0"), ("set_wf", "b0")], masking_mode_override="slice")
    assert ("w", "u") in res_alg_sl.downstream


def test_roles_fault_injection_push_pop_and_cache_isolation(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify dirty scope recovery, asymmetric push/pop failures, mid-call aborts, and Track-2 boundary."""
    ports = [
        PortDecl(port_id="u", sort=BoolSort(kind="bool")),
        PortDecl(port_id="w", sort=BoolSort(kind="bool")),
    ]
    b_rel = ExprBuilder()
    b_rel.eq(b_rel.var("w"), b_rel.var("u"))
    org = _simple_org(
        ports,
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cw", footprint=["u", "w"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_rel.build())),
            RelationEntry(comp_id="cu", edit_id="set_ut", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cw", edit_id="set_wf", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False))),
        ],
        edits=[
            EditDecl(
                edit_id="set_ut",
                repl=["cu"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)]),
            ),
            EditDecl(
                edit_id="set_wf",
                repl=["cw"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="w", assigned_comp_id="cw", target_values=[bool_val(False)]),
            ),
        ],
    )
    contract = [("1", "b0"), ("set_ut", "b0"), ("set_wf", "b0")]

    # 1. Dirty scope + poisoned cache recovery
    co = CompiledOrg(org)
    res_init = derive_roles(co, contract)
    assert res_init.downstream == [("w", "u")]
    assert getattr(co, "_shared_qf_solver").num_scopes() == 0

    # Plant dirty scope on slot 1 and poisoned cache entry
    projections_equal(co, ["w"], co.sol_formula("1", "b0"), co.sol_formula("set_ut", "b0"))
    s0 = getattr(co, "_shared_qf_solver")
    s1 = getattr(co, "_shared_qf_solver_2")
    s1.push()
    s1.add(co.port_vars["w"][0] == z3.BoolVal(True, ctx=co.ctx))
    getattr(co, "_roles_proj_eq_cache")[("w", "set_ut", "b0", "1", "b0")] = True  # poisoned lie

    res_recovered = derive_roles(co, contract)
    assert res_recovered.downstream == [("w", "u")]
    assert getattr(co, "_shared_qf_solver").num_scopes() == 0
    assert getattr(co, "_roles_proj_eq_cache")[("w", "set_ut", "b0", "1", "b0")] is False
    assert s0 is not getattr(co, "_shared_qf_solver")

    # 2. s_dst.push() throws AFTER s_src.push() in projections_equal
    co2 = CompiledOrg(org)
    assert projections_equal(co2, ["w"], co2.sol_formula("1", "b0"), co2.sol_formula("set_ut", "b0")) is False
    orig_s_src = getattr(co2, "_shared_qf_solver")
    orig_s_dst = getattr(co2, "_shared_qf_solver_2")

    orig_push = z3.Solver.push

    def fail_on_s2_push(self: z3.Solver) -> Any:
        if self is orig_s_dst:
            raise RuntimeError("s2 push failed")
        return orig_push(self)

    monkeypatch.setattr(z3.Solver, "push", fail_on_s2_push)
    with pytest.raises(RuntimeError, match="s2 push failed"):
        projections_equal(co2, ["w"], co2.sol_formula("1", "b0"), co2.sol_formula("set_ut", "b0"))
    monkeypatch.undo()
    assert orig_s_src.num_scopes() == 0
    assert not hasattr(co2, "_shared_qf_solver")
    assert not hasattr(co2, "_shared_qf_solver_2")
    assert projections_equal(co2, ["w"], co2.sol_formula("1", "b0"), co2.sol_formula("set_ut", "b0")) is False

    # 3. Inner s_dst.pop() throws in projections_equal -> s_src STILL popped cleanly and original error raised
    co3 = CompiledOrg(org)
    assert projections_equal(co3, ["w"], co3.sol_formula("1", "b0"), co3.sol_formula("1", "b0")) is True
    s3_src = getattr(co3, "_shared_qf_solver")
    s3_dst = getattr(co3, "_shared_qf_solver_2")
    orig_pop = z3.Solver.pop

    def fail_on_s3_dst_pop(self: z3.Solver) -> Any:
        if self is s3_dst:
            raise RuntimeError("s3 dst pop failed")
        return orig_pop(self)

    monkeypatch.setattr(z3.Solver, "pop", fail_on_s3_dst_pop)
    with pytest.raises(RuntimeError, match="s3 dst pop failed"):
        projections_equal(co3, ["w"], co3.sol_formula("1", "b0"), co3.sol_formula("1", "b0"))
    monkeypatch.undo()
    assert s3_src.num_scopes() == 0
    assert not hasattr(co3, "_shared_qf_solver")
    assert not hasattr(co3, "_shared_qf_solver_2")

    # 4. Mid-derive_roles abort (TimeoutError and KeyboardInterrupt) leaves pre-existing clean caches intact
    co4 = CompiledOrg(org)
    res_baseline = derive_roles(co4, contract)
    assert res_baseline.downstream == [("w", "u")]
    snap_sol = dict(getattr(co4, "_roles_sol_cache"))
    snap_vals = dict(getattr(co4, "_roles_proj_vals_cache"))
    snap_slice = dict(getattr(co4, "_roles_proj_slice_cache"))
    snap_eq = dict(getattr(co4, "_roles_proj_eq_cache"))

    # Add a brand new edit (set_uf BEFORE set_ut, or baseline without set_ut) so second call runs solver checks
    org_ext = _simple_org(
        ports,
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cw", footprint=["u", "w"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_rel.build())),
            RelationEntry(comp_id="cu", edit_id="set_ut", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cu", edit_id="set_uf", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", False))),
            RelationEntry(comp_id="cw", edit_id="set_wf", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False))),
        ],
        edits=[
            EditDecl(edit_id="set_ut", repl=["cu"], edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)])),
            EditDecl(edit_id="set_uf", repl=["cu"], edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(False)])),
            EditDecl(edit_id="set_wf", repl=["cw"], edit_tag=EditPortSetTag(kind="port_set", port_id="w", assigned_comp_id="cw", target_values=[bool_val(False)])),
        ],
    )
    co5 = CompiledOrg(org_ext)
    res_sub = derive_roles(co5, [("1", "b0"), ("set_wf", "b0")])
    assert res_sub.downstream == []
    snap5_sol = dict(getattr(co5, "_roles_sol_cache"))
    snap5_vals = dict(getattr(co5, "_roles_proj_vals_cache"))
    snap5_slice = dict(getattr(co5, "_roles_proj_slice_cache"))
    snap5_eq = dict(getattr(co5, "_roles_proj_eq_cache"))

    orig_check = z3.Solver.check
    calls = {"n": 0}

    def raise_interrupt_on_second(self: z3.Solver, *args: Any) -> Any:
        calls["n"] += 1
        if calls["n"] >= 2:
            raise KeyboardInterrupt("mid-derive interrupt")
        return orig_check(self, *args)

    monkeypatch.setattr(z3.Solver, "check", raise_interrupt_on_second)
    with pytest.raises(KeyboardInterrupt, match="mid-derive interrupt"):
        derive_roles(co5, [("1", "b0"), ("set_uf", "b0"), ("set_wf", "b0")])
    monkeypatch.undo()

    assert getattr(co5, "_shared_qf_solver").num_scopes() == 0
    assert getattr(co5, "_roles_sol_cache") == snap5_sol
    assert getattr(co5, "_roles_proj_vals_cache") == snap5_vals
    assert getattr(co5, "_roles_proj_slice_cache") == snap5_slice
    assert getattr(co5, "_roles_proj_eq_cache") == snap5_eq
    assert ("u", "set_uf", "b0") not in getattr(co5, "_roles_proj_vals_cache")

    # After recovery, full call completes normally
    res_full = derive_roles(co5, [("1", "b0"), ("set_uf", "b0"), ("set_wf", "b0")])
    assert res_full.downstream == [("w", "u")]

    # 4b. TimeoutError mid-derive_roles preserves co4 pre-existing clean caches & zero leaked scopes
    def raise_unknown_on_second(self: z3.Solver, *args: Any) -> Any:
        calls["n"] += 1
        if calls["n"] >= 2:
            return z3.unknown
        return orig_check(self, *args)

    co4_ext = CompiledOrg(org_ext)
    derive_roles(co4_ext, [("1", "b0"), ("set_wf", "b0")])
    snap4_vals = dict(getattr(co4_ext, "_roles_proj_vals_cache"))
    snap4_eq = dict(getattr(co4_ext, "_roles_proj_eq_cache"))
    calls["n"] = 0
    monkeypatch.setattr(z3.Solver, "check", raise_unknown_on_second)
    with pytest.raises(TimeoutError):
        derive_roles(co4_ext, [("1", "b0"), ("set_uf", "b0"), ("set_wf", "b0")])
    monkeypatch.undo()
    assert getattr(co4_ext, "_shared_qf_solver").num_scopes() == 0
    assert getattr(co4_ext, "_roles_proj_vals_cache") == snap4_vals
    assert getattr(co4_ext, "_roles_proj_eq_cache") == snap4_eq

    # 4c. Slot 0 pop() failure during derive_roles invalidates shared solver & clears caches cleanly
    co6 = CompiledOrg(org_ext)
    derive_roles(co6, [("1", "b0"), ("set_wf", "b0")])
    s6_shared = getattr(co6, "_shared_qf_solver")

    def fail_on_s6_pop(self: z3.Solver) -> Any:
        if self is s6_shared:
            raise RuntimeError("s6 slot0 pop failed")
        return orig_pop(self)

    monkeypatch.setattr(z3.Solver, "pop", fail_on_s6_pop)
    with pytest.raises(RuntimeError, match="s6 slot0 pop failed"):
        derive_roles(co6, [("1", "b0"), ("set_uf", "b0"), ("set_wf", "b0")])
    monkeypatch.undo()
    assert not hasattr(co6, "_shared_qf_solver")
    assert not hasattr(co6, "_roles_proj_vals_cache")
    assert not hasattr(co6, "_roles_proj_slice_cache")
    assert not hasattr(co6, "_roles_proj_eq_cache")
    assert derive_roles(co6, [("1", "b0"), ("set_uf", "b0"), ("set_wf", "b0")]).downstream == [("w", "u")]

    # Unused snapshot assertion on co4
    assert snap_sol and snap_vals and snap_slice and snap_eq

    # 5. Track-2 infer_respect boundary check (W1-06a/b pattern with rel_replace, target_varies=False)
    from fable_harness.ir import EditRelationReplaceTag, QProd

    org_ir = _simple_org(
        [PortDecl(port_id="x", sort=BoolSort(kind="bool")), PortDecl(port_id="y", sort=BoolSort(kind="bool"))],
        [CompDecl(comp_id="cxy", footprint=["x", "y"])],
        [
            RelationEntry(comp_id="cxy", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cxy", edit_id="r", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
        edits=[EditDecl(edit_id="r", repl=["cxy"], edit_tag=EditRelationReplaceTag(kind="rel_replace"))],
    )
    rk, _ = infer_respect(QProd(kind="production", target_ports=["y"], partition_map=None), CompiledOrg(org_ir), [("1", "b0"), ("r", "b0")])
    assert rk == "production"
