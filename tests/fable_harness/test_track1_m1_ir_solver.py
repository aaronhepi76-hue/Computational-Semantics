"""Milestone M1 Track-1 regression suite covering T1-3g (IR/schemas), T1-3d (compiler), T1-3f (algebra), and T1-3a (roles)."""

from __future__ import annotations

import itertools
import json
import math
import random
import time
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
    ComposeEntry,
    ContrastClass,
    DeclaredIndices,
    DefineOrganizationInput,
    EditCompDeleteTag,
    EditCompositeTag,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditPortSetTag,
    EditRelationReplaceTag,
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
    eq_real_dag,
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
from fable_harness.kernel.roles import (
    _canon_comm_bool,
    _collect_z3_sym_names,
    _collect_z3_zero_arity_consts,
    _elim_real_term_ites_for_nlqsat,
    _elim_real_term_ites_qf_fallback,
    _has_quantifier,
    _has_real_term_ite,
    _lift_real_term_ites_to_bool,
    _nlqsat_sat,
    _prune_dead_aux_real_expr,
    _sanitize_neg_mod_for_qe,
    _split_mixed_formula,
)
from fable_harness.kernel.z3_compiler import canonical_ground_val_key
from tests.fable_harness.sla_telemetry import get_sla_scale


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

    scale = get_sla_scale()
    echo_budget_ms = max(200, int(round(200 * scale)))
    recorded_timeouts.clear()
    out_echo = validate_and_echo_organization(
        DefineOrganizationInput(organization=org, reparameterizations=[]),
        max_witnesses=3,
        timeout_ms=echo_budget_ms,
    )
    assert out_echo.is_error is False
    assert recorded_timeouts and all(1 <= t <= echo_budget_ms for t in recorded_timeouts)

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


# ---------------------------------------------------------------------------
# 5. Iteration-2 Regressions: R2-1..R2-4 and roles-R1..R4 + Edge Cases
# ---------------------------------------------------------------------------


def test_r2_1_nonconstant_negative_mod_compiler_and_qe_sanitize() -> None:
    """R2-1: Non-constant mod with negative divisors normalizes cleanly for Z3 Tactic('qe')."""
    # 1. CompiledOrg IntSort with mod(ih, -3), mod(ih, neg(3)), mod(ih, sub(1, 4))
    ports = [
        PortDecl(port_id="ih", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
        PortDecl(port_id="jh", sort=IntSort(kind="int", lower_bound=None, upper_bound=None)),
    ]

    def _mod_dag(div_mode: str, max_ih: int) -> ExprDAG:
        b = ExprBuilder()
        if div_mode == "neg_const":
            div_node = b.int_const(-3)
        elif div_mode == "unop_neg":
            div_node = b.neg(b.int_const(3))
        elif div_mode == "sub_neg":
            div_node = b.sub(b.int_const(1), b.int_const(4))
        else:
            div_node = b.int_const(3)
        b.and_(
            b.ge(b.var("ih"), b.int_const(0)),
            b.le(b.var("ih"), b.int_const(max_ih)),
            b.eq(b.var("jh"), b.mod(b.var("ih"), div_node)),
        )
        return b.build()

    org = _simple_org(
        ports,
        [CompDecl(comp_id="c", footprint=["ih", "jh"])],
        [
            RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=_mod_dag("neg_const", 100))),
            RelationEntry(comp_id="c", edit_id="e_sub", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=_mod_dag("sub_neg", 1))),
            RelationEntry(comp_id="c", edit_id="e_neg", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=_mod_dag("unop_neg", 65))),
            RelationEntry(comp_id="c", edit_id="e_pos", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=_mod_dag("pos", 100))),
        ],
        edits=[
            EditDecl(edit_id="e_sub", repl=["c"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="e_neg", repl=["c"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="e_pos", repl=["c"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
    )
    co = validate_static_and_algebra(org)
    phi_1 = co.sol_formula("1", "b0")
    phi_sub = co.sol_formula("e_sub", "b0")
    phi_neg = co.sol_formula("e_neg", "b0")
    phi_pos = co.sol_formula("e_pos", "b0")

    assert projections_equal(co, ["jh"], phi_1, z3.BoolVal(False, ctx=co.ctx), max_qf_proj_enum=0) is False
    assert projections_equal(co, ["jh"], phi_1, phi_sub, max_qf_proj_enum=0) is False
    assert projections_equal(co, ["jh"], phi_1, phi_pos, max_qf_proj_enum=0) is True
    assert projections_equal(co, ["jh"], phi_neg, phi_pos, max_qf_proj_enum=0) is True
    assert projections_equal(co, ["jh"], phi_sub, phi_neg, max_qf_proj_enum=0) is False

    # 2. Real mod rejection
    b_real_mod = ExprBuilder()
    b_real_mod.eq(b_real_mod.var("r"), b_real_mod.mod(b_real_mod.var("r"), b_real_mod.real_const(3, 1)))
    org_rm = _simple_org(
        [PortDecl(port_id="r", sort=RealSort(kind="real", nonnegative=False, strictly_positive=False))],
        [CompDecl(comp_id="cr", footprint=["r"])],
        [RelationEntry(comp_id="cr", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_real_mod.build()))],
    )
    with pytest.raises(FragmentViolationError):
        CompiledOrg(org_rm).sol_formula("1", "b0")

    # 3. ExprFiniteForAll + in_set with negative divisor
    b_ffa = ExprBuilder()
    b_ffa.and_(
        b_ffa.finite_forall(
            "i",
            -2,
            1,
            lambda sb: sb.in_set(sb.mod(sb.var("i"), sb.int_const(-3)), sb.var("fs")),
        ),
        b_ffa.eq(b_ffa.var("fs"), b_ffa.bitset_const([0, 1, 2])),
    )
    org_ffa = _simple_org(
        [PortDecl(port_id="fs", sort=FiniteSetSort(kind="finite_set", universe_size=4))],
        [CompDecl(comp_id="cf", footprint=["fs"])],
        [RelationEntry(comp_id="cf", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_ffa.build()))],
    )
    co_ffa = validate_static_and_algebra(org_ffa)
    s_ffa = z3.Solver(ctx=co_ffa.ctx)
    s_ffa.add(co_ffa.sol_formula("1", "b0"))
    assert s_ffa.check() == z3.sat

    # 4. Raw Z3 negative-mod expressions passed directly to projections_equal + _sanitize_neg_mod_for_qe
    ih_v, jh_v = co.port_vars["ih"][0], co.port_vars["jh"][0]
    raw_neg3 = (ih_v % z3.IntVal(-3, ctx=co.ctx)) == jh_v
    raw_nested = ((ih_v % z3.IntVal(-5, ctx=co.ctx)) % z3.IntVal(-3, ctx=co.ctx)) == jh_v
    expected_j = z3.And(jh_v >= 0, jh_v <= 2)
    assert projections_equal(co, ["jh"], raw_neg3, z3.BoolVal(False, ctx=co.ctx), max_qf_proj_enum=0) is False
    assert projections_equal(co, ["jh"], raw_neg3, expected_j, max_qf_proj_enum=0) is True
    assert projections_equal(co, ["jh"], raw_nested, z3.BoolVal(False, ctx=co.ctx), max_qf_proj_enum=0) is False
    assert projections_equal(co, ["jh"], raw_nested, expected_j, max_qf_proj_enum=0) is True

    # Quantifier + negative mod returns None from _sanitize_neg_mod_for_qe and still resolves cleanly
    k_q = z3.Int("k_q", ctx=co.ctx)
    q_neg = z3.Exists([k_q], (k_q % z3.IntVal(-3, ctx=co.ctx)) == jh_v)
    assert _sanitize_neg_mod_for_qe(q_neg, co.ctx) is None
    assert projections_equal(co, ["jh"], q_neg, expected_j, max_qf_proj_enum=0) is True


def test_r2_2_qe_short_circuit_and_bv_routing_speed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """R2-2: Short-circuit q2 when q1 is None, route 2xBV(8) XOR fast, and handle BV(8)+Real."""
    # 1. Spy z3.Tactic to verify q2 is skipped when q1 fails QE
    org_div = _simple_org(
        [
            PortDecl(port_id="vi", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
            PortDecl(port_id="vj", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
        ],
        [CompDecl(comp_id="c", footprint=["vi", "vj"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_div = CompiledOrg(org_div)
    vi, vj = co_div.port_vars["vi"][0], co_div.port_vars["vj"][0]

    orig_tactic = z3.Tactic
    qe_calls = {"count": 0}

    def spy_tactic(name: str, *args: Any, **kwargs: Any) -> Any:
        t = orig_tactic(name, *args, **kwargs)
        if name == "qe":
            qe_calls["count"] += 1

            def fail_apply(goal: Any) -> Any:
                raise z3.Z3Exception("forced qe failure")

            return fail_apply
        return t

    scale = get_sla_scale()
    bv_timeout_ms = max(3000, int(round(3000 * scale)))

    monkeypatch.setattr(z3, "Tactic", spy_tactic)
    res_div = projections_equal(co_div, ["vj"], (vi * 2) == vj, (vi * 2) == vj, max_qf_proj_enum=0, timeout_ms=bv_timeout_ms)
    monkeypatch.undo()
    assert res_div is True
    assert qe_calls["count"] == 1

    # 2. 2 x BV(8) XOR routes directly to ForAll+mbqi (< 150 ms * scale with max_qf=0)
    org_bv8 = _simple_org(
        [
            PortDecl(port_id="bv1", sort=FiniteSetSort(kind="finite_set", universe_size=8)),
            PortDecl(port_id="bv2", sort=FiniteSetSort(kind="finite_set", universe_size=8)),
            PortDecl(port_id="bv3", sort=FiniteSetSort(kind="finite_set", universe_size=8)),
        ],
        [CompDecl(comp_id="c", footprint=["bv1", "bv2", "bv3"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_bv8 = CompiledOrg(org_bv8)
    b1, b2, b3 = co_bv8.port_vars["bv1"][0], co_bv8.port_vars["bv2"][0], co_bv8.port_vars["bv3"][0]
    xor_rel = (b1 ^ b2) == b3

    t0 = time.perf_counter()
    assert projections_equal(co_bv8, ["bv3"], xor_rel, xor_rel, max_qf_proj_enum=0, timeout_ms=bv_timeout_ms) is True
    dt_bv8 = (time.perf_counter() - t0) * 1000.0
    assert dt_bv8 < 150.0 * scale
    assert projections_equal(co_bv8, ["bv3"], xor_rel, b3 == z3.BitVecVal(0, 8, ctx=co_bv8.ctx), max_qf_proj_enum=0, timeout_ms=bv_timeout_ms) is False

    # 3. BV(8) + Real(AlgebraicNumRef)
    b_sq2 = ExprBuilder()
    b_sq2.and_(
        b_sq2.eq(b_sq2.mul(b_sq2.var("h"), b_sq2.var("h")), b_sq2.real_const(2, 1)),
        b_sq2.gt(b_sq2.var("h"), b_sq2.real_const(0, 1)),
    )
    b_link = ExprBuilder()
    b_link.eq(b_link.var("ubv"), b_link.in_set(b_link.int_const(0), b_link.var("bv")))
    b_s = ExprBuilder()
    b_s.eq(b_s.var("s"), b_s.ite(b_s.var("ubv"), b_s.var("h"), b_s.neg(b_s.var("h"))))
    org_bv8_r = _simple_org(
        [
            PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=8)),
            PortDecl(port_id="ubv", sort=BoolSort(kind="bool")),
            PortDecl(port_id="h", sort=RealSort(kind="real", nonnegative=True, strictly_positive=True)),
            PortDecl(port_id="s", sort=RealSort(kind="real", nonnegative=False, strictly_positive=False)),
        ],
        [
            CompDecl(comp_id="cbv", footprint=["bv"]),
            CompDecl(comp_id="clink", footprint=["bv", "ubv"]),
            CompDecl(comp_id="ch", footprint=["h"]),
            CompDecl(comp_id="cs", footprint=["ubv", "h", "s"]),
        ],
        [
            RelationEntry(comp_id="cbv", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="clink", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_link.build())),
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_sq2.build())),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_s.build())),
            RelationEntry(comp_id="cbv", edit_id="set_bv0", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("bv", bitset_val(0)))),
            RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
        ],
        edits=[
            EditDecl(edit_id="set_bv0", repl=["cbv"], edit_tag=EditPortSetTag(kind="port_set", port_id="bv", assigned_comp_id="cbv", target_values=[bitset_val(0)])),
            EditDecl(edit_id="set_s0", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)])),
        ],
    )
    co_bv8_r = CompiledOrg(org_bv8_r)
    assert projections_equal(co_bv8_r, ["s", "bv"], co_bv8_r.sol_formula("1", "b0"), co_bv8_r.sol_formula("1", "b0"), timeout_ms=bv_timeout_ms) is True
    assert projections_equal(co_bv8_r, ["s", "bv"], co_bv8_r.sol_formula("set_bv0", "b0"), co_bv8_r.sol_formula("1", "b0"), timeout_ms=bv_timeout_ms) is False
    roles_bv8_r = derive_roles(co_bv8_r, [("1", "b0"), ("set_bv0", "b0"), ("set_s0", "b0")], timeout_ms=bv_timeout_ms)
    assert ("s", "bv") in roles_bv8_r.downstream


def test_r2_3_iterative_dag_has_quantifier_and_sym_names() -> None:
    """R2-3: Iterative AST/split helpers and projections_equal scale linearly on deep shared DAGs and chains."""
    scale = get_sla_scale()
    dag_timeout_ms = max(2000, int(round(2000 * scale)))

    x = z3.Int("x")
    d = x > 0
    for _ in range(20):
        d = z3.And(d, d)

    t0 = time.perf_counter()
    assert _has_quantifier(d) is False
    dt_dag = (time.perf_counter() - t0) * 1000.0
    assert dt_dag < 50.0 * scale

    t1 = time.perf_counter()
    assert _collect_z3_sym_names(d) == {"x"}
    dt_syms = (time.perf_counter() - t1) * 1000.0
    assert dt_syms < 50.0 * scale

    k = z3.Int("k")
    dq = z3.Exists([k], k > 0)
    for _ in range(20):
        dq = z3.And(dq, dq)
    t2 = time.perf_counter()
    assert _has_quantifier(dq) is True
    assert (time.perf_counter() - t2) * 1000.0 < 50.0 * scale

    chain: z3.BoolRef = x > 0
    for _ in range(1500):
        chain = z3.Not(chain)
    t3 = time.perf_counter()
    assert _has_quantifier(chain) is False
    # 1500 Z3 C-API SWIG hops take ~42-52ms unloaded; <250ms*scale avoids 1.0x contention flakes while proving O(N).
    assert (time.perf_counter() - t3) * 1000.0 < 250.0 * scale

    t4 = time.perf_counter()
    assert _collect_z3_sym_names(chain) == {"x"}
    assert (time.perf_counter() - t4) * 1000.0 < 2000.0 * scale

    t5 = time.perf_counter()
    assert _sanitize_neg_mod_for_qe(chain, chain.ctx) is not None
    assert (time.perf_counter() - t5) * 1000.0 < 2000.0 * scale

    t6 = time.perf_counter()
    sp_chain = _split_mixed_formula(chain, chain.ctx, set(), "ch_pure")
    assert sp_chain is not None and sp_chain[0] == []
    assert (time.perf_counter() - t6) * 1000.0 < 2000.0 * scale

    # Mixed Real + Bool shared And / Or diamond DAGs (depth 20 & 25) and depth-1500 linear Not chain
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    org_dag = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="h", sort=r_any),
        ],
        [CompDecl(comp_id="c", footprint=["u", "h"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_dag = CompiledOrg(org_dag)
    u_dag, h_dag = co_dag.port_vars["u"][0], co_dag.port_vars["h"][0]

    d20_and: z3.BoolRef | None = None
    for depth in (20, 25):
        cur_and: z3.BoolRef = z3.Or(u_dag, h_dag > 0)
        for _ in range(depth):
            cur_and = z3.And(cur_and, cur_and)
        if depth == 20:
            d20_and = cur_and

        t_san_a = time.perf_counter()
        assert _sanitize_neg_mod_for_qe(cur_and, co_dag.ctx) is not None
        assert (time.perf_counter() - t_san_a) * 1000.0 < 150.0 * scale

        t_sp_a = time.perf_counter()
        sp_a = _split_mixed_formula(cur_and, co_dag.ctx, set(), f"and_{depth}")
        assert (time.perf_counter() - t_sp_a) * 1000.0 < 150.0 * scale
        assert sp_a is not None and len(sp_a[0]) == 1

        cur_or: z3.BoolRef = z3.And(u_dag, h_dag > 0)
        for _ in range(depth):
            cur_or = z3.Or(cur_or, cur_or)

        t_san_o = time.perf_counter()
        assert _sanitize_neg_mod_for_qe(cur_or, co_dag.ctx) is not None
        assert (time.perf_counter() - t_san_o) * 1000.0 < 150.0 * scale

        t_sp_o = time.perf_counter()
        sp_o = _split_mixed_formula(cur_or, co_dag.ctx, set(), f"or_{depth}")
        assert (time.perf_counter() - t_sp_o) * 1000.0 < 150.0 * scale
        assert sp_o is not None and len(sp_o[0]) == 1

    assert d20_and is not None
    t_pe1 = time.perf_counter()
    assert projections_equal(co_dag, ["u"], d20_and, d20_and, max_qf_proj_enum=0, timeout_ms=dag_timeout_ms) is True
    assert (time.perf_counter() - t_pe1) * 1000.0 < 250.0 * scale

    t_pe2 = time.perf_counter()
    assert projections_equal(
        co_dag,
        ["u"],
        d20_and,
        z3.BoolVal(False, ctx=co_dag.ctx),
        max_qf_proj_enum=0,
        timeout_ms=dag_timeout_ms,
    ) is False
    assert (time.perf_counter() - t_pe2) * 1000.0 < 250.0 * scale

    t_pe_to = time.perf_counter()
    try:
        res_to = projections_equal(co_dag, ["u"], d20_and, d20_and, max_qf_proj_enum=0, timeout_ms=10)
        assert res_to is True
    except TimeoutError:
        pass
    assert (time.perf_counter() - t_pe_to) * 1000.0 < 250.0 * scale

    chain_mix: z3.BoolRef = z3.Or(u_dag, h_dag > 0)
    for _ in range(1500):
        chain_mix = z3.Not(chain_mix)
    t_cm1 = time.perf_counter()
    assert _has_quantifier(chain_mix) is False
    assert (time.perf_counter() - t_cm1) * 1000.0 < 2000.0 * scale

    t_cm2 = time.perf_counter()
    assert _collect_z3_sym_names(chain_mix) == {"u", "h"}
    assert (time.perf_counter() - t_cm2) * 1000.0 < 2000.0 * scale

    t_cm3 = time.perf_counter()
    assert _sanitize_neg_mod_for_qe(chain_mix, co_dag.ctx) is not None
    assert (time.perf_counter() - t_cm3) * 1000.0 < 2000.0 * scale

    t_cm4 = time.perf_counter()
    sp_cm = _split_mixed_formula(chain_mix, co_dag.ctx, set(), "ch_mix")
    assert sp_cm is not None and len(sp_cm[0]) == 1
    assert (time.perf_counter() - t_cm4) * 1000.0 < 2500.0 * scale

    t_dl = time.perf_counter()
    with pytest.raises(TimeoutError):
        _split_mixed_formula(chain_mix, co_dag.ctx, set(), "ch_dl", deadline=time.perf_counter() + 0.001)
    assert (time.perf_counter() - t_dl) * 1000.0 < 250.0 * scale


def test_r2_4_roles_r1_qe_symbol_collision_isolation() -> None:
    """R2-4 / roles-R1: Fresh internal symbols never collide with ports named __qe_p1_0 / __qe_p2_0."""
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    org_col = _simple_org(
        [
            PortDecl(port_id="__qe_p1_0", sort=r_any),
            PortDecl(port_id="__qe_p2_0", sort=r_any),
            PortDecl(port_id="__qe_p1_e0_0", sort=r_any),
            PortDecl(port_id="u", sort=r_any),
            PortDecl(port_id="y", sort=r_any),
        ],
        [
            CompDecl(comp_id="c1", footprint=["__qe_p1_0"]),
            CompDecl(comp_id="c2", footprint=["__qe_p2_0"]),
            CompDecl(comp_id="c3", footprint=["__qe_p1_e0_0"]),
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cy", footprint=["y"]),
        ],
        [
            RelationEntry(comp_id="c1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=eq_real_dag("__qe_p1_0", 1, 1))),
            RelationEntry(comp_id="c2", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=eq_real_dag("__qe_p2_0", 2, 1))),
            RelationEntry(comp_id="c3", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=eq_real_dag("__qe_p1_e0_0", 5, 1))),
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cy", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cu", edit_id="set_u9", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=eq_real_dag("u", 9, 1))),
            RelationEntry(comp_id="cy", edit_id="set_y7", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=eq_real_dag("y", 7, 1))),
        ],
        edits=[
            EditDecl(edit_id="set_u9", repl=["cu"], edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[real_val(9, 1)])),
            EditDecl(edit_id="set_y7", repl=["cy"], edit_tag=EditPortSetTag(kind="port_set", port_id="y", assigned_comp_id="cy", target_values=[real_val(7, 1)])),
        ],
    )
    co = CompiledOrg(org_col)
    used_before = set(co._get_ctx_used_var_names())

    v_p1 = co.port_vars["__qe_p1_0"][0]
    v_p2 = co.port_vars["__qe_p2_0"][0]
    v_e0 = co.port_vars["__qe_p1_e0_0"][0]

    assert projections_equal(co, ["__qe_p1_0"], v_p1 == 1, v_p1 == 1, max_qf_proj_enum=0) is True
    assert projections_equal(co, ["__qe_p1_0"], v_p1 == 1, v_p1 == 2, max_qf_proj_enum=0) is False
    assert projections_equal(co, ["__qe_p1_0"], v_p1 == 5, z3.BoolVal(True, ctx=co.ctx), max_qf_proj_enum=0) is False
    assert projections_equal(co, ["__qe_p2_0"], v_p2 == 1, v_p2 == 2, max_qf_proj_enum=0) is False
    assert projections_equal(co, ["__qe_p1_e0_0"], v_e0 == 1, v_e0 == 2, max_qf_proj_enum=0) is False

    # Disconnected derive_roles must NOT fabricate ('__qe_p1_0', 'u')
    roles_res = derive_roles(co, [("1", "b0"), ("set_u9", "b0"), ("set_y7", "b0")])
    assert roles_res.downstream == []

    # Context used var names set must remain unmodified by QE symbol allocation
    assert co._get_ctx_used_var_names() == used_before

    # Raw external Z3 symbol named "__qe_p1_0" in org without that port name
    org_raw = _simple_org(
        [PortDecl(port_id="a", sort=r_any), PortDecl(port_id="b", sort=r_any)],
        [CompDecl(comp_id="ca", footprint=["a"]), CompDecl(comp_id="cb", footprint=["b"])],
        [
            RelationEntry(comp_id="ca", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cb", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    co_raw = CompiledOrg(org_raw)
    ext_sym = z3.Real("__qe_p1_0", ctx=co_raw.ctx)
    a_v = co_raw.port_vars["a"][0]
    assert projections_equal(co_raw, ["a"], z3.And(a_v == 1, ext_sym == 3), z3.And(a_v == 2, ext_sym == 3), max_qf_proj_enum=0) is False
    assert co_raw._get_ctx_used_var_names() == {"a", "b"}


def test_roles_r2_int_range_and_int_sort_with_algebraic_num_ref() -> None:
    """roles-R2: IntRangeSort and IntSort (+ mod) alongside AlgebraicNumRef work in projections_equal & derive_roles."""
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)

    def _build_int_real_org(k_sort: Any, mod_check: bool = False) -> OrganizationIR:
        b_sq2 = ExprBuilder()
        b_sq2.and_(
            b_sq2.eq(b_sq2.mul(b_sq2.var("h"), b_sq2.var("h")), b_sq2.real_const(2, 1)),
            b_sq2.gt(b_sq2.var("h"), b_sq2.real_const(0, 1)),
        )
        b_ku = ExprBuilder()
        if mod_check:
            b_ku.eq(b_ku.var("u"), b_ku.eq(b_ku.mod(b_ku.var("k"), b_ku.int_const(2)), b_ku.int_const(1)))
        else:
            b_ku.eq(b_ku.var("u"), b_ku.gt(b_ku.var("k"), b_ku.int_const(0)))
        b_s = ExprBuilder()
        b_s.eq(b_s.var("s"), b_s.ite(b_s.var("u"), b_s.var("h"), b_s.neg(b_s.var("h"))))

        spec_ku = (
            SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_ku.build())
            if isinstance(k_sort, IntSort)
            else SymFiniteRel(kind="sym_finite_rel", expr=b_ku.build())
        )
        return _simple_org(
            [
                PortDecl(port_id="k", sort=k_sort),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            [
                CompDecl(comp_id="ck", footprint=["k"]),
                CompDecl(comp_id="cku", footprint=["k", "u"]),
                CompDecl(comp_id="ch", footprint=["h"]),
                CompDecl(comp_id="cs", footprint=["u", "h", "s"]),
            ],
            [
                RelationEntry(comp_id="ck", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="cku", edit_id="1", boundary_id="b0", spec=spec_ku),
                RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_sq2.build())),
                RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_s.build())),
                RelationEntry(
                    comp_id="ck",
                    edit_id="set_k1",
                    boundary_id="b0",
                    spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=eq_const_dag("k", 1))
                    if isinstance(k_sort, IntSort)
                    else SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("k", 1)),
                ),
                RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
            ],
            edits=[
                EditDecl(edit_id="set_k1", repl=["ck"], edit_tag=EditPortSetTag(kind="port_set", port_id="k", assigned_comp_id="ck", target_values=[int_val(1)])),
                EditDecl(edit_id="set_s0", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)])),
            ],
        )

    contract = [("1", "b0"), ("set_k1", "b0"), ("set_s0", "b0")]

    # 1. IntRange(0, 1) + Real(h^2 == 2)
    co_ir = CompiledOrg(_build_int_real_org(IntRangeSort(kind="int_range", lo=0, hi=1)))
    assert projections_equal(co_ir, ["s"], co_ir.sol_formula("1", "b0"), co_ir.sol_formula("1", "b0")) is True
    assert projections_equal(co_ir, ["h"], co_ir.sol_formula("1", "b0"), co_ir.sol_formula("1", "b0")) is True
    assert projections_equal(co_ir, ["k", "s"], co_ir.sol_formula("set_k1", "b0"), co_ir.sol_formula("1", "b0")) is False
    assert ("s", "k") in derive_roles(co_ir, contract).downstream
    assert ("s", "k") in derive_roles(CompiledOrg(co_ir.org), contract, masking_mode_override="slice").downstream

    # 2. Unbounded IntSort(-5, None) + Real(h^2 == 2)
    co_i = CompiledOrg(_build_int_real_org(IntSort(kind="int", lower_bound=-5, upper_bound=None)))
    assert projections_equal(co_i, ["s"], co_i.sol_formula("set_k1", "b0"), co_i.sol_formula("1", "b0")) is False
    assert ("s", "k") in derive_roles(co_i, contract).downstream
    assert ("s", "k") in derive_roles(CompiledOrg(co_i.org), contract, masking_mode_override="slice").downstream

    # 3. Infinite IntSort(0, None) + mod + inequality k != 70 (past QF cap 64) + Real(h^2 == 2)
    co_inf = CompiledOrg(_build_int_real_org(IntSort(kind="int", lower_bound=0, upper_bound=None), mod_check=True))
    kv = co_inf.port_vars["k"][0]
    phi_inf = co_inf.sol_formula("1", "b0")
    assert projections_equal(co_inf, ["k", "s"], z3.And(phi_inf, kv != 70), phi_inf) is False
    assert ("s", "k") in derive_roles(co_inf, contract).downstream


def test_roles_r3_enum_proj_vars_slice_and_over64_combos_with_algebraic_num_ref() -> None:
    """roles-R3: EnumSort in proj_vars / slice mode and >64 enum combos alongside AlgebraicNumRef."""
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)

    # 1. EnumSort + Bool + Real(h^2 == 2) with EnumSort in proj_vars (["w", "m"]) & slice mode
    b_sq2 = ExprBuilder()
    b_sq2.and_(
        b_sq2.eq(b_sq2.mul(b_sq2.var("m"), b_sq2.var("m")), b_sq2.real_const(2, 1)),
        b_sq2.gt(b_sq2.var("m"), b_sq2.real_const(0, 1)),
    )
    b_w = ExprBuilder()
    b_w.ite(
        b_w.gt(b_w.var("m"), b_w.real_const(0, 1)),
        b_w.eq(b_w.var("w"), b_w.var("u")),
        b_w.eq(b_w.var("w"), b_w.bool_const(False)),
    )
    b_eu = ExprBuilder()
    b_eu.eq(b_eu.var("e"), b_eu.enum_const("a"))
    org_er = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["a", "b"])),
            PortDecl(port_id="m", sort=r_pos),
            PortDecl(port_id="w", sort=BoolSort(kind="bool")),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="ce", footprint=["e"]),
            CompDecl(comp_id="cm", footprint=["m"]),
            CompDecl(comp_id="cw", footprint=["u", "m", "w"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="ce", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_eu.build())),
            RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_sq2.build())),
            RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_w.build())),
            RelationEntry(comp_id="cu", edit_id="set_ut", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cw", edit_id="set_wf", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False))),
        ],
        edits=[
            EditDecl(edit_id="set_ut", repl=["cu"], edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)])),
            EditDecl(edit_id="set_wf", repl=["cw"], edit_tag=EditPortSetTag(kind="port_set", port_id="w", assigned_comp_id="cw", target_values=[bool_val(False)])),
        ],
    )
    co_er = CompiledOrg(org_er)
    assert projections_equal(co_er, ["w", "m"], co_er.sol_formula("1", "b0"), co_er.sol_formula("1", "b0")) is True
    assert projections_equal(co_er, ["w", "m"], co_er.sol_formula("set_ut", "b0"), co_er.sol_formula("1", "b0")) is False
    assert projections_equal(co_er, ["w", "e"], co_er.sol_formula("set_ut", "b0"), co_er.sol_formula("1", "b0")) is False
    res_er_slice = derive_roles(co_er, [("1", "b0"), ("set_ut", "b0"), ("set_wf", "b0")], masking_mode_override="slice")
    assert ("w", "u") in res_er_slice.downstream

    # 2. 2 x EnumSort(9) = 81 (> 64) combos + Real(h^2 == 2)
    syms_9 = [f"s{i}" for i in range(9)]
    b_sq2_h = ExprBuilder()
    b_sq2_h.and_(
        b_sq2_h.eq(b_sq2_h.mul(b_sq2_h.var("h"), b_sq2_h.var("h")), b_sq2_h.real_const(2, 1)),
        b_sq2_h.gt(b_sq2_h.var("h"), b_sq2_h.real_const(0, 1)),
    )
    b_s81 = ExprBuilder()
    b_s81.eq(
        b_s81.var("s"),
        b_s81.ite(
            b_s81.eq(b_s81.var("e1"), b_s81.enum_const("s0")),
            b_s81.var("h"),
            b_s81.neg(b_s81.var("h")),
        ),
    )
    org_e81 = _simple_org(
        [
            PortDecl(port_id="e1", sort=EnumSort(kind="enum", symbols=syms_9)),
            PortDecl(port_id="e2", sort=EnumSort(kind="enum", symbols=syms_9)),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="s", sort=r_any),
        ],
        [
            CompDecl(comp_id="ce1", footprint=["e1"]),
            CompDecl(comp_id="ce2", footprint=["e2"]),
            CompDecl(comp_id="ch", footprint=["h"]),
            CompDecl(comp_id="cs", footprint=["e1", "e2", "h", "s"]),
        ],
        [
            RelationEntry(comp_id="ce1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="ce2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_sq2_h.build())),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_s81.build())),
            RelationEntry(comp_id="ce1", edit_id="set_e1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("e1", "s0"))),
            RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
        ],
        edits=[
            EditDecl(edit_id="set_e1", repl=["ce1"], edit_tag=EditPortSetTag(kind="port_set", port_id="e1", assigned_comp_id="ce1", target_values=[enum_val("s0")])),
            EditDecl(edit_id="set_s0", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)])),
        ],
    )
    co_e81 = CompiledOrg(org_e81)
    assert projections_equal(co_e81, ["s"], co_e81.sol_formula("1", "b0"), co_e81.sol_formula("1", "b0")) is True
    assert projections_equal(co_e81, ["s"], co_e81.sol_formula("set_e1", "b0"), co_e81.sol_formula("1", "b0")) is False
    assert ("s", "e1") in derive_roles(co_e81, [("1", "b0"), ("set_e1", "b0"), ("set_s0", "b0")]).downstream
    assert ("s", "e1") in derive_roles(CompiledOrg(org_e81), [("1", "b0"), ("set_e1", "b0"), ("set_s0", "b0")], masking_mode_override="slice").downstream


def test_roles_r4_bv_width_gt8_and_enum_bv_real_with_algebraic_num_ref() -> None:
    """roles-R4: BV(10/16/64) + Real, Enum(2)+BV(10/64)+Real, and W5-06 h*c + BV(16) / Pure Real+Bool."""
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)

    def _build_bv_real_org(width: int) -> OrganizationIR:
        b_sq2 = ExprBuilder()
        b_sq2.and_(
            b_sq2.eq(b_sq2.mul(b_sq2.var("h"), b_sq2.var("h")), b_sq2.real_const(2, 1)),
            b_sq2.gt(b_sq2.var("h"), b_sq2.real_const(0, 1)),
        )
        b_link = ExprBuilder()
        b_link.eq(b_link.var("ubv"), b_link.in_set(b_link.int_const(0), b_link.var("bv")))
        b_s = ExprBuilder()
        b_s.eq(b_s.var("s"), b_s.ite(b_s.var("ubv"), b_s.var("h"), b_s.neg(b_s.var("h"))))
        return _simple_org(
            [
                PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=width)),
                PortDecl(port_id="ubv", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            [
                CompDecl(comp_id="cbv", footprint=["bv"]),
                CompDecl(comp_id="clink", footprint=["bv", "ubv"]),
                CompDecl(comp_id="ch", footprint=["h"]),
                CompDecl(comp_id="cs", footprint=["ubv", "h", "s"]),
            ],
            [
                RelationEntry(comp_id="cbv", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="clink", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_link.build())),
                RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_sq2.build())),
                RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_s.build())),
                RelationEntry(comp_id="cbv", edit_id="set_bv0", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("bv", bitset_val(0)))),
                RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
            ],
            edits=[
                EditDecl(edit_id="set_bv0", repl=["cbv"], edit_tag=EditPortSetTag(kind="port_set", port_id="bv", assigned_comp_id="cbv", target_values=[bitset_val(0)])),
                EditDecl(edit_id="set_s0", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)])),
            ],
        )

    scale = get_sla_scale()
    r4_timeout_ms = max(3000, int(round(3000 * scale)))

    for w in (10, 16, 64):
        co_w = CompiledOrg(_build_bv_real_org(w))
        t0 = time.perf_counter()
        assert projections_equal(co_w, ["s"], co_w.sol_formula("set_bv0", "b0"), co_w.sol_formula("1", "b0"), timeout_ms=r4_timeout_ms) is False
        assert projections_equal(co_w, ["s", "bv"], co_w.sol_formula("1", "b0"), co_w.sol_formula("1", "b0"), timeout_ms=r4_timeout_ms) is True
        assert projections_equal(co_w, ["s", "bv"], co_w.sol_formula("set_bv0", "b0"), co_w.sol_formula("1", "b0"), timeout_ms=r4_timeout_ms) is False
        assert projections_equal(co_w, ["bv"], co_w.sol_formula("set_bv0", "b0"), co_w.sol_formula("1", "b0"), timeout_ms=r4_timeout_ms) is False
        if w == 64:
            assert (time.perf_counter() - t0) * 1000.0 < 1500.0 * scale
            # Bitmask decoupling check on BV(64): (bv & 1 == 1) vs (bv & 2 == 2)
            bv_var = co_w.port_vars["bv"][0]
            s_var = co_w.port_vars["s"][0]
            f_bit0 = z3.And(s_var * s_var == 2, (bv_var & z3.BitVecVal(1, 64, ctx=co_w.ctx)) == 1)
            f_bit1 = z3.And(s_var * s_var == 2, (bv_var & z3.BitVecVal(2, 64, ctx=co_w.ctx)) == 2)
            assert projections_equal(co_w, ["s"], f_bit0, f_bit1, timeout_ms=r4_timeout_ms) is True
            assert projections_equal(co_w, ["s", "bv"], f_bit0, f_bit1, timeout_ms=r4_timeout_ms) is False
        res_i = derive_roles(co_w, [("1", "b0"), ("set_bv0", "b0"), ("set_s0", "b0")], timeout_ms=r4_timeout_ms)
        assert ("s", "bv") in res_i.downstream
        res_sl = derive_roles(CompiledOrg(co_w.org), [("1", "b0"), ("set_bv0", "b0"), ("set_s0", "b0")], masking_mode_override="slice", timeout_ms=r4_timeout_ms)
        assert ("s", "bv") in res_sl.downstream

    # Enum(2) + BV(10/64) + Real(h^2 == 2)
    for w in (10, 64):
        b_sq2 = ExprBuilder()
        b_sq2.and_(
            b_sq2.eq(b_sq2.mul(b_sq2.var("h"), b_sq2.var("h")), b_sq2.real_const(2, 1)),
            b_sq2.gt(b_sq2.var("h"), b_sq2.real_const(0, 1)),
        )
        b_link = ExprBuilder()
        b_link.eq(b_link.var("ubv"), b_link.in_set(b_link.int_const(0), b_link.var("bv")))
        b_s = ExprBuilder()
        b_s.eq(
            b_s.var("s"),
            b_s.ite(
                b_s.and_(b_s.eq(b_s.var("e"), b_s.enum_const("pos")), b_s.var("ubv")),
                b_s.var("h"),
                b_s.neg(b_s.var("h")),
            ),
        )
        org_mix = OrganizationIR(
            org_id=f"mix_{w}",
            ports=[
                PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["pos", "neg"])),
                PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=w)),
                PortDecl(port_id="ubv", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            components=[
                CompDecl(comp_id="ce", footprint=["e"]),
                CompDecl(comp_id="cbv", footprint=["bv"]),
                CompDecl(comp_id="clink", footprint=["bv", "ubv"]),
                CompDecl(comp_id="ch", footprint=["h"]),
                CompDecl(comp_id="cs", footprint=["e", "ubv", "h", "s"]),
            ],
            boundaries=["b0"],
            identity_edit="1",
            edits=[
                EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(edit_id="set_ep", repl=["ce"], edit_tag=EditPortSetTag(kind="port_set", port_id="e", assigned_comp_id="ce", target_values=[enum_val("pos")])),
                EditDecl(edit_id="set_bv0", repl=["cbv"], edit_tag=EditPortSetTag(kind="port_set", port_id="bv", assigned_comp_id="cbv", target_values=[bitset_val(0)])),
                EditDecl(
                    edit_id="set_ebv",
                    repl=["ce", "cbv"],
                    edit_tag=EditCompositeTag(
                        kind="composite",
                        sub_tags=[
                            EditPortSetTag(kind="port_set", port_id="e", assigned_comp_id="ce", target_values=[enum_val("pos")]),
                            EditPortSetTag(kind="port_set", port_id="bv", assigned_comp_id="cbv", target_values=[bitset_val(0)]),
                        ],
                    ),
                ),
                EditDecl(edit_id="set_s0", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)])),
            ],
            compose_table=[ComposeEntry(second_edit="set_ep", first_edit="set_bv0", result_edit="set_ebv")],
            relations=[
                RelationEntry(comp_id="ce", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="cbv", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="clink", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_link.build())),
                RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_sq2.build())),
                RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_s.build())),
                RelationEntry(comp_id="ce", edit_id="set_ep", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("e", "pos"))),
                RelationEntry(comp_id="cbv", edit_id="set_bv0", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("bv", bitset_val(0)))),
                RelationEntry(comp_id="ce", edit_id="set_ebv", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("e", "pos"))),
                RelationEntry(comp_id="cbv", edit_id="set_ebv", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("bv", bitset_val(0)))),
                RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
            ],
        )
        co_m = CompiledOrg(org_mix)
        assert projections_equal(co_m, ["s", "e"], co_m.sol_formula("set_bv0", "b0"), co_m.sol_formula("1", "b0"), timeout_ms=r4_timeout_ms) is False
        assert projections_equal(co_m, ["s", "e", "bv"], co_m.sol_formula("set_bv0", "b0"), co_m.sol_formula("1", "b0"), timeout_ms=r4_timeout_ms) is False
        assert projections_equal(co_m, ["e", "bv"], co_m.sol_formula("1", "b0"), co_m.sol_formula("1", "b0"), timeout_ms=r4_timeout_ms) is True
        res_mi = derive_roles(co_m, [("1", "b0"), ("set_ep", "b0"), ("set_bv0", "b0"), ("set_ebv", "b0"), ("set_s0", "b0")], timeout_ms=r4_timeout_ms)
        assert ("s", "e") in res_mi.downstream and ("s", "bv") in res_mi.downstream
        res_ms = derive_roles(CompiledOrg(org_mix), [("1", "b0"), ("set_ep", "b0"), ("set_bv0", "b0"), ("set_s0", "b0")], masking_mode_override="slice", timeout_ms=r4_timeout_ms)
        assert ("s", "e") in res_ms.downstream and ("s", "bv") in res_ms.downstream

    # W5-06 continuous interval h*c == s + BV(16) and Pure Real + Bool ([s, u])
    org_w5_bv = _simple_org(
        [
            PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=16)),
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="c", sort=r_pos),
            PortDecl(port_id="s", sort=r_any),
        ],
        [CompDecl(comp_id="cb", footprint=["bv", "u", "h", "c", "s"])],
        [RelationEntry(comp_id="cb", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_w5 = CompiledOrg(org_w5_bv)
    bv16 = co_w5.port_vars["bv"][0]
    u_v = co_w5.port_vars["u"][0]
    h_v, c_v, s_v = co_w5.port_vars["h"][0], co_w5.port_vars["c"][0], co_w5.port_vars["s"][0]
    bit0 = z3.Extract(0, 0, bv16) == z3.BitVecVal(1, 1, ctx=co_w5.ctx)
    f_interval = z3.And(h_v >= 1, h_v <= 2, c_v >= 1, c_v <= 3, s_v == z3.If(bit0, h_v * c_v, -h_v * c_v))
    f_closed = z3.And(z3.Implies(bit0, z3.And(s_v >= 1, s_v <= 6)), z3.Implies(z3.Not(bit0), z3.And(s_v >= -6, s_v <= -1)))
    assert projections_equal(co_w5, ["s", "bv"], f_interval, f_closed, timeout_ms=r4_timeout_ms) is True
    assert projections_equal(co_w5, ["s"], f_interval, z3.Or(z3.And(s_v >= 1, s_v <= 6), z3.And(s_v >= -6, s_v <= -1)), timeout_ms=r4_timeout_ms) is True
    assert projections_equal(co_w5, ["s", "bv"], f_interval, z3.And(s_v >= 1, s_v <= 6), timeout_ms=r4_timeout_ms) is False

    # Pure Real + Bool with u in proj_vars (["s", "u"])
    org_pure_u = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="c", sort=r_pos),
            PortDecl(port_id="s", sort=r_any),
        ],
        [CompDecl(comp_id="cp", footprint=["u", "h", "c", "s"])],
        [RelationEntry(comp_id="cp", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_pu = CompiledOrg(org_pure_u)
    up, hp, cp, sp = co_pu.port_vars["u"][0], co_pu.port_vars["h"][0], co_pu.port_vars["c"][0], co_pu.port_vars["s"][0]
    fp_1 = z3.And(hp >= 1, hp <= 2, cp >= 1, cp <= 3, sp == z3.If(up, hp * cp, -hp * cp))
    fp_2 = z3.If(up, z3.And(sp >= 1, sp <= 6), z3.And(sp >= -6, sp <= -1))
    assert projections_equal(co_pu, ["s", "u"], fp_1, fp_2, timeout_ms=r4_timeout_ms) is True
    assert projections_equal(co_pu, ["s", "u"], fp_1, z3.And(sp >= 1, sp <= 6), timeout_ms=r4_timeout_ms) is False


def test_roles_dual_solver_edge_cases_and_differential_oracle() -> None:
    """Test Circle+IntSort, TupleSort+Alg, cross-sort If, tight timeout_ms=1..2, and 25-trial fuzz oracle."""
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)

    scale = get_sla_scale()
    dual_timeout_ms = max(3000, int(round(3000 * scale)))

    # 1. Circle(x^2 + y^2 == 1) + IntSort
    org_circle = _simple_org(
        [
            PortDecl(port_id="k", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
            PortDecl(port_id="x", sort=r_any),
            PortDecl(port_id="y", sort=r_any),
            PortDecl(port_id="s", sort=r_any),
        ],
        [CompDecl(comp_id="cc", footprint=["k", "x", "y", "s"])],
        [RelationEntry(comp_id="cc", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_c = CompiledOrg(org_circle)
    kc, xc, yc, sc = co_c.port_vars["k"][0], co_c.port_vars["x"][0], co_c.port_vars["y"][0], co_c.port_vars["s"][0]
    p_circle = z3.And(kc >= 0, xc * xc + yc * yc == 1, sc == xc + yc, z3.Implies((kc % 2) == 0, sc >= 0))
    assert projections_equal(co_c, ["s"], p_circle, sc * sc <= 2, timeout_ms=dual_timeout_ms) is True
    assert projections_equal(co_c, ["s"], p_circle, sc * sc < 2, timeout_ms=dual_timeout_ms) is False
    assert projections_equal(co_c, ["k", "s"], p_circle, z3.And(kc >= 0, sc * sc <= 2, z3.Implies((kc % 2) == 0, sc >= 0)), timeout_ms=dual_timeout_ms) is True
    assert projections_equal(co_c, ["k", "s"], p_circle, z3.And(kc >= 0, sc * sc <= 2), timeout_ms=dual_timeout_ms) is False

    # 2. TupleSort([IntRange(0, 1), Real]) + AlgebraicNumRef (projections_equal) & TupleSort([Bool, Real]) (derive_roles)
    tup_ir = TupleSort(
        kind="tuple",
        field_sorts=[
            ScalarPortSort(sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
            ScalarPortSort(sort=r_any),
        ],
    )
    org_tup_ir = _simple_org(
        [
            PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="tup", sort=tup_ir),
        ],
        [CompDecl(comp_id="ct", footprint=["k", "h", "tup"])],
        [RelationEntry(comp_id="ct", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_tup_ir = CompiledOrg(org_tup_ir)
    kt_v, ht_v = co_tup_ir.port_vars["k"][0], co_tup_ir.port_vars["h"][0]
    t_int, t_real = co_tup_ir.port_vars["tup"]
    dom_t = co_tup_ir.all_domain_constraints()
    p_tup1 = z3.And(dom_t, ht_v * ht_v == 2, t_int == kt_v, t_real == z3.If(t_int == 1, ht_v, -ht_v))
    p_tup_k1 = z3.And(p_tup1, kt_v == 1)
    assert projections_equal(co_tup_ir, ["tup"], p_tup1, p_tup1, timeout_ms=dual_timeout_ms) is True
    assert projections_equal(co_tup_ir, ["tup"], p_tup_k1, p_tup1, timeout_ms=dual_timeout_ms) is False

    tup_br = TupleSort(
        kind="tuple",
        field_sorts=[
            ScalarPortSort(sort=BoolSort(kind="bool")),
            ScalarPortSort(sort=r_any),
        ],
    )
    b_tup = ExprBuilder()
    b_tup.and_(
        b_tup.eq(b_tup.mul(b_tup.var("h"), b_tup.var("h")), b_tup.real_const(2, 1)),
        b_tup.gt(b_tup.var("h"), b_tup.real_const(0, 1)),
        b_tup.eq(b_tup.tuple_proj(b_tup.var("tup"), 0), b_tup.var("u")),
        b_tup.eq(
            b_tup.tuple_proj(b_tup.var("tup"), 1),
            b_tup.ite(b_tup.var("u"), b_tup.var("h"), b_tup.neg(b_tup.var("h"))),
        ),
    )
    org_tup = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="tup", sort=tup_br),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="ch", footprint=["u", "h", "tup"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_tup.build())),
            RelationEntry(comp_id="cu", edit_id="set_u1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="ch", edit_id="set_tup0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("tup", tuple_val(bool_val(False), real_val(0, 1))))),
        ],
        edits=[
            EditDecl(edit_id="set_u1", repl=["cu"], edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)])),
            EditDecl(edit_id="set_tup0", repl=["ch"], edit_tag=EditPortSetTag(kind="port_set", port_id="tup", assigned_comp_id="ch", target_values=[tuple_val(bool_val(False), real_val(0, 1))])),
        ],
    )
    co_tup = CompiledOrg(org_tup)
    assert projections_equal(co_tup, ["tup"], co_tup.sol_formula("1", "b0"), co_tup.sol_formula("1", "b0"), timeout_ms=dual_timeout_ms) is True
    assert projections_equal(co_tup, ["tup"], co_tup.sol_formula("set_u1", "b0"), co_tup.sol_formula("1", "b0"), timeout_ms=dual_timeout_ms) is False
    assert ("tup", "u") in derive_roles(co_tup, [("1", "b0"), ("set_u1", "b0"), ("set_tup0", "b0")], timeout_ms=dual_timeout_ms).downstream

    # 3. TupleSort([Real, BV(16), Enum(2)]) + h^2 == 2
    tup_mix = TupleSort(
        kind="tuple",
        field_sorts=[
            ScalarPortSort(sort=r_any),
            ScalarPortSort(sort=FiniteSetSort(kind="finite_set", universe_size=16)),
            ScalarPortSort(sort=EnumSort(kind="enum", symbols=["x0", "x1"])),
        ],
    )
    org_tmix = _simple_org(
        [
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="tup", sort=tup_mix),
        ],
        [CompDecl(comp_id="c", footprint=["h", "tup"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_tm = CompiledOrg(org_tmix)
    hm = co_tm.port_vars["h"][0]
    tr, tbv, te = co_tm.port_vars["tup"]
    x0 = co_tm.enum_constructors["tup__f2"]["x0"]
    tm_phi1 = z3.And(hm > 0, hm * hm == 2, z3.Extract(0, 0, tbv) == 1, tr == z3.If(te == x0, hm, -hm))
    tm_phi2 = z3.And(hm > 0, hm * hm == 2, z3.Extract(0, 0, tbv) == 0, tr == z3.If(te == x0, hm, -hm))
    assert projections_equal(co_tm, ["tup"], tm_phi1, tm_phi1, timeout_ms=dual_timeout_ms) is True
    assert projections_equal(co_tm, ["tup"], tm_phi1, tm_phi2, timeout_ms=dual_timeout_ms) is False

    # 4. Constant cross-sort If(h > 1, ea, eb) == ea + Real term-If s == If(h > 1, h, -h)
    org_if = _simple_org(
        [
            PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["ea", "eb"])),
            PortDecl(port_id="h", sort=r_any),
            PortDecl(port_id="s", sort=r_any),
        ],
        [CompDecl(comp_id="c", footprint=["e", "h", "s"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_if = CompiledOrg(org_if)
    hv, sv = co_if.port_vars["h"][0], co_if.port_vars["s"][0]
    ea, eb = co_if.enum_constructors["e"]["ea"], co_if.enum_constructors["e"]["eb"]
    assert projections_equal(co_if, ["h"], z3.If(hv > 1, ea, eb) == ea, hv > 1, timeout_ms=dual_timeout_ms) is True
    assert projections_equal(co_if, ["h"], z3.If(hv > 1, ea, eb) == ea, hv >= 1, timeout_ms=dual_timeout_ms) is False
    assert projections_equal(co_if, ["s"], z3.And(hv * hv == 2, sv == z3.If(hv > 1, hv, -hv)), z3.And(sv * sv == 2, sv > 0), timeout_ms=dual_timeout_ms) is True

    # 5. Tight timeout_ms=1..2 on 2^10 multi-branch mixed formula raises TimeoutError promptly
    bool_ports = [PortDecl(port_id=f"u{i}", sort=BoolSort(kind="bool")) for i in range(10)]
    org_to = _simple_org(
        [*bool_ports, PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)), PortDecl(port_id="h", sort=r_any)],
        [CompDecl(comp_id="c", footprint=[f"u{i}" for i in range(10)] + ["k", "h"])],
        [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_to = CompiledOrg(org_to)
    h_to = co_to.port_vars["h"][0]
    k_to = co_to.port_vars["k"][0]
    big_mix = z3.And(
        k_to >= 0,
        k_to <= 1,
        h_to * h_to == 2,
        *[z3.Implies(co_to.port_vars[f"u{i}"][0], h_to > i - 5) for i in range(10)],
    )
    for tiny_ms in (1, 2):
        t0 = time.perf_counter()
        with pytest.raises(TimeoutError):
            projections_equal(co_to, ["k", "h"], big_mix, z3.And(k_to == 0, h_to > 0), max_qf_proj_enum=0, timeout_ms=tiny_ms)
        assert (time.perf_counter() - t0) * 1000.0 < 300.0 * scale

    # 6. 25-trial randomized mixed-sort differential oracle check (BV(3) + Enum(2) + IntRange(0,1) + Bool + Real)
    rng = random.Random(20261206)
    org_fz = _simple_org(
        [
            PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
            PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["a", "b"])),
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=3)),
            PortDecl(port_id="h", sort=r_pos),
            PortDecl(port_id="s", sort=r_any),
        ],
        [CompDecl(comp_id="cf", footprint=["k", "e", "u", "bv", "h", "s"])],
        [RelationEntry(comp_id="cf", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_fz = CompiledOrg(org_fz)
    kf, ef, uf, bvf, hf, sf = (co_fz.port_vars[p][0] for p in ("k", "e", "u", "bv", "h", "s"))
    eaf, ebf = co_fz.enum_constructors["e"]["a"], co_fz.enum_constructors["e"]["b"]
    dom_fz = co_fz.all_domain_constraints()

    def _rand_mix() -> z3.BoolRef:
        disj: list[z3.BoolRef] = []
        for _ in range(rng.randint(2, 4)):
            kv = rng.randint(0, 1)
            ev = eaf if rng.randint(0, 1) == 0 else ebf
            uv = z3.BoolVal(rng.choice([True, False]), ctx=co_fz.ctx)
            bvm = rng.randint(0, 7)
            sgn = rng.choice([1, -1])
            sq = 2 if rng.random() < 0.7 else 3
            disj.append(
                z3.And(
                    kf == kv,
                    ef == ev,
                    uf == uv,
                    bvf == z3.BitVecVal(bvm, 3, ctx=co_fz.ctx),
                    hf * hf == sq,
                    sf == (hf if sgn > 0 else -hf),
                )
            )
        return z3.And(dom_fz, z3.Or(*disj))

    disc_names = ["k", "e", "u", "bv"]
    disc_doms: list[list[Any]] = [[0, 1], [eaf, ebf], [True, False], list(range(8))]
    all_ps = ["k", "e", "u", "bv", "s"]

    sl_oracle = z3.SolverFor("QF_NRA", ctx=co_fz.ctx)

    def _oracle_proj(phi: z3.BoolRef, sub_ports: list[str]) -> dict[tuple[str, ...], set[tuple[Any, ...]]]:
        disc_ps = [p for p in sub_ports if p != "s"]
        has_s = "s" in sub_ports
        out: dict[tuple[str, ...], set[tuple[Any, ...]]] = {}
        for tup in itertools.product(*disc_doms):
            subs = [
                (kf, z3.IntVal(tup[0], ctx=co_fz.ctx)),
                (ef, tup[1]),
                (uf, z3.BoolVal(tup[2], ctx=co_fz.ctx)),
                (bvf, z3.BitVecVal(tup[3], 3, ctx=co_fz.ctx)),
            ]
            rp = z3.simplify(z3.substitute(phi, subs))
            if z3.is_false(rp):
                continue
            dk = tuple(str(tup[disc_names.index(p)]) for p in disc_ps)
            s_opts: set[tuple[Any, ...]] = set()
            if has_s:
                for sgn, sq in ((1, 2), (-1, 2), (1, 3), (-1, 3)):
                    sl_oracle.push()
                    try:
                        sl_oracle.add(rp, sf * sf == sq, (sf > 0) if sgn > 0 else (sf < 0))
                        if sl_oracle.check() == z3.sat:
                            s_opts.add((sgn, sq))
                    finally:
                        sl_oracle.pop()
            else:
                sl_oracle.push()
                try:
                    sl_oracle.add(rp)
                    if sl_oracle.check() == z3.sat:
                        s_opts.add(("ok",))
                finally:
                    sl_oracle.pop()
            if s_opts:
                out.setdefault(dk, set()).update(s_opts)
        return out

    for trial in range(25):
        f1 = _rand_mix()
        f2 = _rand_mix()
        sub_ports = rng.sample(all_ps, rng.randint(1, 3))
        got = projections_equal(co_fz, sub_ports, f1, f2, timeout_ms=dual_timeout_ms)
        exp = _oracle_proj(f1, sub_ports) == _oracle_proj(f2, sub_ports)
        assert got == exp, f"Differential mismatch on trial {trial}, ports={sub_ports}"


# ---------------------------------------------------------------------------
# 6. Iteration-4 Regressions: Sibling Grouping, N=20k Deadline, roles-R5 & R6
# ---------------------------------------------------------------------------


def test_r4_sibling_grouping_f2_rev_and_100_trial_fuzz_seed_99887766() -> None:
    """Group pure-discrete siblings in mixed And/Or nodes to prevent >128 interface state blowup."""
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    co = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["ea", "eb"])),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=3)),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="cf", footprint=["k", "e", "u", "bv", "h", "s"])],
            [RelationEntry(comp_id="cf", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    kf, ef, uf, bvf, hf, sf = (co.port_vars[p][0] for p in ("k", "e", "u", "bv", "h", "s"))
    ea, eb = co.enum_constructors["e"]["ea"], co.enum_constructors["e"]["eb"]
    dom = co.all_domain_constraints()
    disj = [
        z3.And(kf == 0, ef == eb, uf == True, 7 == bvf, hf * hf == 2, sf == -hf),
        z3.And(kf == 0, ef == ea, uf == False, 2 == bvf, hf * hf == 5, sf == -hf),
        z3.And(kf == 1, ef == eb, uf == True, 4 == bvf, hf * hf == 2, sf == hf),
        z3.And(kf == 0, ef == ea, uf == False, 0 == bvf, hf * hf == 3, sf == hf),
    ]
    f2 = z3.And(dom, z3.Or(*disj))
    f2_rev = z3.And(dom, z3.Or(*reversed(disj)))
    f2_pert = z3.And(dom, z3.Or(*disj[:3]))

    sp = _split_mixed_formula(f2, co.ctx, set(), "sib_and")
    assert sp is not None and len(sp[0]) <= 4

    # Also verify mixed Or sibling grouping collapses >= 2 pure-discrete children
    f_or_sib = z3.Or(kf == 0, ef == eb, uf == True, hf > 1)
    sp_or = _split_mixed_formula(f_or_sib, co.ctx, set(), "sib_or")
    assert sp_or is not None and len(sp_or[0]) == 1

    scale = get_sla_scale()
    sib_timeout_ms = max(3000, int(round(3000 * scale)))
    for proj in (["e", "s", "bv"], ["k", "e", "s"], ["s"], ["bv", "s"]):
        t0 = time.perf_counter()
        assert projections_equal(co, proj, f2, f2_rev, timeout_ms=sib_timeout_ms) is True
        assert (time.perf_counter() - t0) * 1000.0 < 600.0 * scale
    assert projections_equal(co, ["s"], f2, f2_pert, timeout_ms=sib_timeout_ms) is False

    # 100-trial differential fuzzing (seed 99887766) against QF_NRA oracle
    rng = random.Random(99887766)

    def _rand_mix() -> z3.BoolRef:
        branches: list[z3.BoolRef] = []
        for _ in range(rng.randint(2, 4)):
            kv = rng.randint(0, 1)
            ev = ea if rng.randint(0, 1) == 0 else eb
            uv = z3.BoolVal(rng.choice([True, False]), ctx=co.ctx)
            bvm = rng.randint(0, 7)
            sgn = rng.choice([1, -1])
            sq = rng.choice([2, 3, 5])
            branches.append(
                z3.And(
                    kf == kv,
                    ef == ev,
                    uf == uv,
                    bvm == bvf,
                    hf * hf == sq,
                    sf == (hf if sgn > 0 else -hf),
                )
            )
        return z3.And(dom, z3.Or(*branches))

    disc_names = ["k", "e", "u", "bv"]
    disc_doms: list[list[Any]] = [[0, 1], [ea, eb], [True, False], list(range(8))]
    all_ps = ["k", "e", "u", "bv", "s"]
    sl_oracle = z3.SolverFor("QF_NRA", ctx=co.ctx)

    def _oracle_proj(phi: z3.BoolRef, sub_ports: list[str]) -> dict[tuple[str, ...], set[tuple[Any, ...]]]:
        disc_ps = [p for p in sub_ports if p != "s"]
        has_s = "s" in sub_ports
        out: dict[tuple[str, ...], set[tuple[Any, ...]]] = {}
        for tup in itertools.product(*disc_doms):
            subs = [
                (kf, z3.IntVal(tup[0], ctx=co.ctx)),
                (ef, tup[1]),
                (uf, z3.BoolVal(tup[2], ctx=co.ctx)),
                (bvf, z3.BitVecVal(tup[3], 3, ctx=co.ctx)),
            ]
            rp = z3.simplify(z3.substitute(phi, subs))
            if z3.is_false(rp):
                continue
            dk = tuple(str(tup[disc_names.index(p)]) for p in disc_ps)
            s_opts: set[tuple[Any, ...]] = set()
            if has_s:
                for sgn, sq in ((1, 2), (-1, 2), (1, 3), (-1, 3), (1, 5), (-1, 5)):
                    sl_oracle.push()
                    try:
                        sl_oracle.add(rp, sf * sf == sq, (sf > 0) if sgn > 0 else (sf < 0))
                        if sl_oracle.check() == z3.sat:
                            s_opts.add((sgn, sq))
                    finally:
                        sl_oracle.pop()
            else:
                sl_oracle.push()
                try:
                    sl_oracle.add(rp)
                    if sl_oracle.check() == z3.sat:
                        s_opts.add(("ok",))
                finally:
                    sl_oracle.pop()
            if s_opts:
                out.setdefault(dk, set()).update(s_opts)
        return out

    for trial in range(100):
        fa = _rand_mix()
        fb = _rand_mix()
        sub_ports = rng.sample(all_ps, rng.randint(1, 3))
        got = projections_equal(co, sub_ports, fa, fb, timeout_ms=sib_timeout_ms)
        exp = _oracle_proj(fa, sub_ports) == _oracle_proj(fb, sub_ports)
        assert got == exp, f"Seed 99887766 mismatch at trial {trial}, ports={sub_ports}"


def test_r4_n20000_chain_deadline_compliance() -> None:
    """AST helpers and projections_equal enforce tight deadlines on N=20000 chains."""
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    co_dag = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_any),
            ],
            [CompDecl(comp_id="c", footprint=["u", "h"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    u_dag, h_dag = co_dag.port_vars["u"][0], co_dag.port_vars["h"][0]
    ch20k: z3.BoolRef = z3.Or(u_dag, h_dag > 0)
    for _ in range(20000):
        ch20k = z3.Not(ch20k)

    scale = get_sla_scale()

    # Direct helper deadline checks + backward-compatible 1/2-arg calls
    expired_dl = time.perf_counter() - 0.001
    for fn in (
        lambda: _has_quantifier(ch20k, deadline=expired_dl),
        lambda: _collect_z3_sym_names(ch20k, deadline=expired_dl),
        lambda: _sanitize_neg_mod_for_qe(ch20k, co_dag.ctx, deadline=expired_dl),
    ):
        t_h = time.perf_counter()
        with pytest.raises(TimeoutError):
            fn()
        assert (time.perf_counter() - t_h) * 1000.0 < 100.0 * scale

    t0 = time.perf_counter()
    with pytest.raises(TimeoutError):
        projections_equal(co_dag, ["u"], ch20k, z3.Not(ch20k), max_qf_proj_enum=0, timeout_ms=2)
    assert (time.perf_counter() - t0) * 1000.0 < 100.0 * scale

    t1 = time.perf_counter()
    assert projections_equal(co_dag, ["u"], ch20k, ch20k, max_qf_proj_enum=0, timeout_ms=2) is True
    assert (time.perf_counter() - t1) * 1000.0 < 100.0 * scale

    co_int = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="ih", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
                PortDecl(port_id="jh", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
            ],
            [CompDecl(comp_id="c", footprint=["ih", "jh"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    ih_v = co_int.port_vars["ih"][0]
    ch20k_int: z3.BoolRef = ih_v > 0
    for _ in range(20000):
        ch20k_int = z3.Not(ch20k_int)

    t2 = time.perf_counter()
    with pytest.raises(TimeoutError):
        projections_equal(co_int, ["ih"], ch20k_int, ch20k_int, max_qf_proj_enum=0, timeout_ms=2)
    assert (time.perf_counter() - t2) * 1000.0 < 100.0 * scale


def test_roles_r5_pure_real_and_real_bool_algebraic_and_unknown_handling() -> None:
    """roles-R5: Pure Real and Pure Real+Bool orgs handle AlgebraicNumRef and z3.unknown cleanly."""
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    scale = get_sla_scale()
    r5_timeout_ms = max(3000, int(round(3000 * scale)))

    # 1. Pure Real (x^2 == 2 & y^2 == 3 & s == If(x > 0, x, y) vs If(x > 0, s == x, s == y))
    co_pr = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="x", sort=r_any),
                PortDecl(port_id="y", sort=r_any),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="c", footprint=["x", "y", "s"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    xr, yr, sr = co_pr.port_vars["x"][0], co_pr.port_vars["y"][0], co_pr.port_vars["s"][0]
    p1_pr = z3.And(xr * xr == 2, yr * yr == 3, sr == z3.If(xr > 0, xr, yr))
    p2_pr = z3.And(xr * xr == 2, yr * yr == 3, z3.If(xr > 0, sr == xr, sr == yr))
    assert projections_equal(co_pr, ["s"], p1_pr, p2_pr, timeout_ms=r5_timeout_ms) is True
    assert projections_equal(co_pr, ["s"], p1_pr, z3.And(xr * xr == 2, yr * yr == 5, sr == z3.If(xr > 0, xr, yr)), timeout_ms=r5_timeout_ms) is False

    # 2. Pure Real + Bool (If(u, x, y)) and W5-06 alg
    co_prb = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="x", sort=r_any),
                PortDecl(port_id="y", sort=r_any),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="c", footprint=["u", "x", "y", "s"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    up, xp, yp, sp = (co_prb.port_vars[p][0] for p in ("u", "x", "y", "s"))
    p1_prb = z3.And(xp * xp == 2, yp * yp == 3, sp == z3.If(up, xp, yp))
    p2_prb = z3.And(xp * xp == 2, yp * yp == 3, z3.If(up, sp == xp, sp == yp))
    assert projections_equal(co_prb, ["s"], p1_prb, p2_prb, timeout_ms=r5_timeout_ms) is True
    assert projections_equal(co_prb, ["s", "u"], p1_prb, p2_prb, timeout_ms=r5_timeout_ms) is True

    w5_1 = z3.And(xp * xp == 2, yp >= 1, yp <= 2, sp == z3.If(up, xp * yp, -xp * yp))
    w5_2 = z3.And(xp * xp == 2, yp >= 1, yp <= 2, z3.If(up, sp == xp * yp, sp == -xp * yp))
    assert projections_equal(co_prb, ["s"], w5_1, w5_2, timeout_ms=r5_timeout_ms) is True
    assert projections_equal(co_prb, ["s", "u"], w5_1, w5_2, timeout_ms=r5_timeout_ms) is True
    assert projections_equal(co_prb, ["s", "u"], w5_1, z3.And(xp * xp == 2, yp >= 1, yp <= 2, sp == xp * yp + 10), timeout_ms=r5_timeout_ms) is False
    w5_pos_1 = z3.And(xp > 0, xp * xp == 2, yp >= 1, yp <= 2, sp == z3.If(up, xp * yp, -xp * yp))
    assert projections_equal(co_prb, ["s", "u"], w5_pos_1, z3.And(xp > 0, xp * xp == 2, yp >= 1, yp <= 2, sp == xp * yp), timeout_ms=r5_timeout_ms) is False

    # 3. EditReportingTag + Pure Real+Bool validate_static_and_algebra
    bx = ExprBuilder()
    bx.eq(bx.mul(bx.var("x"), bx.var("x")), bx.real_const(2, 1))
    by = ExprBuilder()
    by.eq(by.mul(by.var("y"), by.var("y")), by.real_const(3, 1))
    bs = ExprBuilder()
    bs.ite(bs.var("u"), bs.eq(bs.var("s"), bs.var("x")), bs.eq(bs.var("s"), bs.var("y")))
    br1 = ExprBuilder()
    br1.eq(br1.var("r"), br1.var("s"))
    br2 = ExprBuilder()
    br2.eq(br2.var("r"), br2.mul(br2.real_const(2, 1), br2.var("s")))
    org_rep = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="x", sort=r_any),
            PortDecl(port_id="y", sort=r_any),
            PortDecl(port_id="s", sort=r_any),
            PortDecl(port_id="r", sort=r_any),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cx", footprint=["x"]),
            CompDecl(comp_id="cy", footprint=["y"]),
            CompDecl(comp_id="cs", footprint=["u", "x", "y", "s"]),
            CompDecl(comp_id="cr", footprint=["s", "r"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=bx.build())),
            RelationEntry(comp_id="cy", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=by.build())),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=bs.build())),
            RelationEntry(comp_id="cr", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=br1.build())),
            RelationEntry(comp_id="cr", edit_id="rep_r", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=br2.build())),
        ],
        edits=[
            EditDecl(
                edit_id="rep_r",
                repl=["cr"],
                edit_tag=EditReportingTag(kind="reporting_edit", reported_port_id="r", source_port_id="s", reporting_comp_id="cr"),
            )
        ],
    )
    co_rep = validate_static_and_algebra(org_rep, timeout_ms=r5_timeout_ms)
    assert co_rep is not None

    # 4. derive_roles (interventional & slice) on org_boom and org_prb_1alg
    org_boom = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="x", sort=r_any),
            PortDecl(port_id="y", sort=r_any),
            PortDecl(port_id="s", sort=r_any),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cx", footprint=["x"]),
            CompDecl(comp_id="cy", footprint=["y"]),
            CompDecl(comp_id="cs", footprint=["u", "x", "y", "s"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=bx.build())),
            RelationEntry(comp_id="cy", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=by.build())),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=bs.build())),
            RelationEntry(comp_id="cu", edit_id="set_ut", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
        ],
        edits=[
            EditDecl(edit_id="set_ut", repl=["cu"], edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)])),
            EditDecl(edit_id="set_s0", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)])),
        ],
    )
    c_boom = [("1", "b0"), ("set_ut", "b0"), ("set_s0", "b0")]
    res_boom_i = derive_roles(CompiledOrg(org_boom), c_boom, masking_mode_override="interventional", timeout_ms=r5_timeout_ms)
    res_boom_s = derive_roles(CompiledOrg(org_boom), c_boom, masking_mode_override="slice", timeout_ms=r5_timeout_ms)
    assert ("s", "u") in res_boom_i.downstream
    assert ("s", "u") in res_boom_s.downstream

    bh = ExprBuilder()
    bh.eq(bh.mul(bh.var("h"), bh.var("h")), bh.real_const(2, 1))
    bs1 = ExprBuilder()
    bs1.ite(
        bs1.gt(bs1.var("h"), bs1.real_const(0, 1)),
        bs1.eq(bs1.var("s"), bs1.var("h")),
        bs1.eq(bs1.var("s"), bs1.ite(bs1.var("u"), bs1.var("h"), bs1.neg(bs1.var("h")))),
    )
    org_prb_1alg = _simple_org(
        [
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="h", sort=r_any),
            PortDecl(port_id="s", sort=r_any),
        ],
        [
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="ch", footprint=["h"]),
            CompDecl(comp_id="cs", footprint=["u", "h", "s"]),
        ],
        [
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=bh.build())),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=bs1.build())),
            RelationEntry(comp_id="cu", edit_id="set_ut", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
        ],
        edits=[
            EditDecl(edit_id="set_ut", repl=["cu"], edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)])),
            EditDecl(edit_id="set_s0", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)])),
        ],
    )
    res_1a_i = derive_roles(CompiledOrg(org_prb_1alg), c_boom, masking_mode_override="interventional", timeout_ms=r5_timeout_ms)
    res_1a_s = derive_roles(CompiledOrg(org_prb_1alg), c_boom, masking_mode_override="slice", timeout_ms=r5_timeout_ms)
    assert res_1a_i.downstream == []
    assert ("s", "u") in res_1a_s.downstream


def test_roles_r6_canonical_cegar_reflexivity_and_disjunct_reordering() -> None:
    """roles-R6: Reflexivity and canonical r_aux/Exists naming make Trial 16/24/18 fast even on reordered disjuncts."""
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    scale = get_sla_scale()
    cegar_timeout_ms = max(3000, int(round(3000 * scale)))

    # Trial 16: W5-06 h*c == s + h^2 == 2, ports=["u", "s"]
    co16 = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["e0", "e1", "e2"])),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=4)),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="c", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="cf", footprint=["e", "u", "bv", "h", "c", "s"])],
            [RelationEntry(comp_id="cf", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    e16, u16, bv16, h16, c16, s16 = (co16.port_vars[p][0] for p in ("e", "u", "bv", "h", "c", "s"))
    e16_0, e16_1, e16_2 = (co16.enum_constructors["e"][x] for x in ("e0", "e1", "e2"))
    dom16 = co16.all_domain_constraints()
    b16_1 = z3.And(e16 != e16_1, u16 == (z3.Extract(0, 0, bv16) == 1), h16 >= 1, h16 <= 2, c16 >= 1, c16 <= 3, s16 == z3.If(e16 == e16_0, h16 * c16, -h16 * c16))
    b16_2 = z3.And(e16 != e16_2, u16 == (z3.Extract(1, 1, bv16) == 1), h16 * h16 == 2, c16 >= 1, c16 <= 2, s16 == z3.If(u16, h16 + c16, -h16 - c16))
    f16 = z3.And(dom16, z3.Or(b16_1, b16_2))
    f16_rev = z3.And(dom16, z3.Or(b16_2, b16_1))
    assert not z3.eq(f16, f16_rev)

    t0 = time.perf_counter()
    assert projections_equal(co16, ["u", "s"], f16, f16, timeout_ms=cegar_timeout_ms) is True
    assert (time.perf_counter() - t0) * 1000.0 < 1000.0 * scale
    t1 = time.perf_counter()
    assert projections_equal(co16, ["u", "s"], f16, f16_rev, timeout_ms=cegar_timeout_ms) is True
    assert (time.perf_counter() - t1) * 1000.0 < 1500.0 * scale
    assert projections_equal(co16, ["u", "s"], f16, z3.And(dom16, b16_2), timeout_ms=cegar_timeout_ms) is False

    # Trial 24 & Trial 18 on 7-port BV(8) + IntRange + Enum + Circle + h^2==2 + W5-06
    co24 = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=3)),
                PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["e0", "e1"])),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=8)),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="c", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="cf", footprint=["k", "e", "u", "bv", "h", "c", "s"])],
            [RelationEntry(comp_id="cf", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    k24, e24, u24, bv24, h24, c24, s24 = (co24.port_vars[p][0] for p in ("k", "e", "u", "bv", "h", "c", "s"))
    e24_0, e24_1 = co24.enum_constructors["e"]["e0"], co24.enum_constructors["e"]["e1"]
    dom24 = co24.all_domain_constraints()

    b24_1 = z3.And(z3.Not(u24), e24 == e24_0, z3.Extract(0, 0, bv24) == 1, h24 > 0, c24 > 0, h24 * h24 + c24 * c24 == 1, s24 == h24 + c24)
    b24_2 = z3.And(z3.Not((k24 % 2) == 0), e24 == e24_1, h24 * h24 == 2, c24 * c24 == 3, s24 == z3.If(u24, h24, c24))
    f24 = z3.And(dom24, z3.Or(b24_1, b24_2))
    f24_rev = z3.And(dom24, z3.Or(b24_2, b24_1))
    assert not z3.eq(f24, f24_rev)

    t2 = time.perf_counter()
    assert projections_equal(co24, ["bv", "e", "s"], f24, f24, timeout_ms=cegar_timeout_ms) is True
    assert (time.perf_counter() - t2) * 1000.0 < 1000.0 * scale
    t3 = time.perf_counter()
    assert projections_equal(co24, ["bv", "e", "s"], f24, f24_rev, timeout_ms=cegar_timeout_ms) is True
    assert (time.perf_counter() - t3) * 1000.0 < 1500.0 * scale
    assert projections_equal(co24, ["bv", "e", "s"], f24, z3.And(dom24, b24_1), timeout_ms=cegar_timeout_ms) is False

    # Trial 18: 3 branches (h^2 == 2 + Circle + W5-06 h*c, 6 interface vars, 48 feasible states)
    b18_1 = z3.And(k24 == 0, h24 * h24 == 2, c24 >= 1, c24 <= 2, s24 == z3.If(u24, h24 + c24, -(h24 + c24)))
    b18_2 = z3.And(u24 == (z3.Extract(0, 0, bv24) == 1), h24 > 0, c24 > 0, h24 * h24 + c24 * c24 == 1, s24 == z3.If(z3.Extract(1, 1, bv24) == 1, h24 + c24, -(h24 + c24)))
    b18_3 = z3.And(z3.Extract(2, 2, bv24) == 1, k24 != 0, h24 >= 1, h24 <= 2, c24 >= 1, c24 <= 3, s24 == z3.If(k24 == 1, h24 * c24, -h24 * c24))
    f18 = z3.And(dom24, z3.Or(b18_1, b18_2, b18_3))
    f18_rev = z3.And(dom24, z3.Or(b18_3, b18_2, b18_1))
    assert not z3.eq(f18, f18_rev)

    t4 = time.perf_counter()
    assert projections_equal(co24, ["k", "s", "u"], f18, f18, timeout_ms=cegar_timeout_ms) is True
    assert (time.perf_counter() - t4) * 1000.0 < 1000.0 * scale
    t5 = time.perf_counter()
    assert projections_equal(co24, ["k", "s", "u"], f18, f18_rev, timeout_ms=cegar_timeout_ms) is True
    # Trial 18 reordered takes ~590ms unloaded; <2000ms*scale keeps strict sub-budget speed without 1.0x contention flakes.
    assert (time.perf_counter() - t5) * 1000.0 < 2000.0 * scale
    assert projections_equal(co24, ["k", "s", "u"], f18, z3.And(dom24, z3.Or(b18_1, b18_2)), timeout_ms=cegar_timeout_ms) is False


# ---------------------------------------------------------------------------
# 7. Iteration-5 Regressions: Module-Wide Deadlines & roles-R6-PRUNE
# ---------------------------------------------------------------------------


def test_r5_qe_project_enum_and_module_deadline_compliance(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Enforce tight budgets across _qe_project/_qe_single, _collect_states, _canon_comm_bool, _slice_proj_eq, QE unknown, _sanitize_neg_mod_for_qe, and BV(10)."""
    import fable_harness.kernel.roles as roles_mod

    scale = get_sla_scale()

    # 1. EnumSort(64) + IntSort Or10k (max_qf=0, timeout_ms=1,2) & Or2k (default max_qf=64, timeout_ms=200)
    co_e64 = CompiledOrg(
        _simple_org(
            [
                PortDecl(
                    port_id="e",
                    sort=EnumSort(kind="enum", symbols=[f"s{k}" for k in range(64)]),
                ),
                PortDecl(
                    port_id="i",
                    sort=IntSort(kind="int", lower_bound=0, upper_bound=None),
                ),
            ],
            [CompDecl(comp_id="c", footprint=["e", "i"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    ev64, iv64 = co_e64.port_vars["e"][0], co_e64.port_vars["i"][0]
    s0_64 = co_e64.enum_constructors["e"]["s0"]
    or10k: z3.BoolRef = z3.And(ev64 == s0_64, (iv64 % -3) == 1)
    for k in range(10000):
        or10k = z3.Or(or10k, iv64 < -100 - k)
    for tiny_ms in (1, 2):
        t0 = time.perf_counter()
        with pytest.raises(TimeoutError):
            projections_equal(
                co_e64, ["i"], or10k, or10k, max_qf_proj_enum=0, timeout_ms=tiny_ms
            )
        assert (time.perf_counter() - t0) * 1000.0 < 200.0 * scale

    or2k: z3.BoolRef = z3.And(ev64 == s0_64, (iv64 % -3) == 1)
    for k in range(2000):
        or2k = z3.Or(or2k, iv64 < -100 - k)
    t_or2k = time.perf_counter()
    with pytest.raises(TimeoutError):
        projections_equal(co_e64, ["i"], or2k, or2k, timeout_ms=200)
    assert (time.perf_counter() - t_or2k) * 1000.0 < 350.0 * scale

    # Positive control: absent EnumSort var returns exact True/False without 64-way expansion
    pos_ctrl_timeout_ms = max(500, int(round(500 * scale)))
    assert (
        projections_equal(
            co_e64,
            ["i"],
            (iv64 % -3) == 1,
            (iv64 % -3) == 1,
            max_qf_proj_enum=0,
            timeout_ms=pos_ctrl_timeout_ms,
        )
        is True
    )
    assert (
        projections_equal(
            co_e64,
            ["i"],
            (iv64 % -3) == 1,
            (iv64 % -3) == 2,
            max_qf_proj_enum=0,
            timeout_ms=pos_ctrl_timeout_ms,
        )
        is False
    )

    # 2. EnumSort(4)^3 + BoolSort and EnumSort(4)^3 + IntSort Not20k
    e4_ports = [
        PortDecl(
            port_id=f"e{k}",
            sort=EnumSort(kind="enum", symbols=["a", "b", "c", "d"]),
        )
        for k in range(3)
    ]
    co_e4b = CompiledOrg(
        _simple_org(
            [*e4_ports, PortDecl(port_id="u", sort=BoolSort(kind="bool"))],
            [CompDecl(comp_id="c", footprint=["e0", "e1", "e2", "u"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    uv_b = co_e4b.port_vars["u"][0]
    e0_a = co_e4b.enum_constructors["e0"]["a"]
    not20k_b: z3.BoolRef = z3.And(co_e4b.port_vars["e0"][0] == e0_a, uv_b)
    for _ in range(20000):
        not20k_b = z3.Not(not20k_b)
    t_e4b = time.perf_counter()
    with pytest.raises(TimeoutError):
        projections_equal(co_e4b, ["u"], not20k_b, not20k_b, max_qf_proj_enum=0, timeout_ms=1)
    assert (time.perf_counter() - t_e4b) * 1000.0 < 150.0 * scale

    co_e4i = CompiledOrg(
        _simple_org(
            [
                *e4_ports,
                PortDecl(port_id="i", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
            ],
            [CompDecl(comp_id="c", footprint=["e0", "e1", "e2", "i"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    iv_4 = co_e4i.port_vars["i"][0]
    e0_ai = co_e4i.enum_constructors["e0"]["a"]
    not20k_i: z3.BoolRef = z3.And(co_e4i.port_vars["e0"][0] == e0_ai, (iv_4 % -3) == 1)
    for _ in range(20000):
        not20k_i = z3.Not(not20k_i)
    t_e4i = time.perf_counter()
    with pytest.raises(TimeoutError):
        projections_equal(co_e4i, ["i"], not20k_i, not20k_i, max_qf_proj_enum=0, timeout_ms=1)
    assert (time.perf_counter() - t_e4i) * 1000.0 < 150.0 * scale

    # 3. _collect_states 128-state real_cache deadline check (real clock + deterministic sub-loop expiry)
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    b7_ports = [PortDecl(port_id=f"b{k}", sort=BoolSort(kind="bool")) for k in range(7)]
    co_cs = CompiledOrg(
        _simple_org(
            [
                *b7_ports,
                PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                PortDecl(port_id="h", sort=r_any),
            ],
            [CompDecl(comp_id="c", footprint=[f"b{k}" for k in range(7)] + ["k", "h"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    hc = co_cs.port_vars["h"][0]
    kc = co_cs.port_vars["k"][0]
    b_cs = [co_cs.port_vars[f"b{k}"][0] for k in range(7)]
    disc_400: z3.BoolRef = z3.And(kc >= 0, kc <= 1)
    for idx in range(200):
        disc_400 = z3.And(disc_400, z3.Or(b_cs[idx % 7], z3.Not(b_cs[idx % 7])))
    phi_128 = z3.And(
        disc_400,
        hc * hc == 2,
        *[z3.Implies(b_cs[idx], hc > -10 - idx) for idx in range(7)],
    )
    t_cs = time.perf_counter()
    with pytest.raises(TimeoutError):
        projections_equal(
            co_cs,
            ["k", "h"],
            phi_128,
            z3.And(kc >= 0, kc <= 1, hc * hc == 2),
            max_qf_proj_enum=0,
            timeout_ms=1,
        )
    assert (time.perf_counter() - t_cs) * 1000.0 < 150.0 * scale

    # Deterministic check that _collect_states aborts inside `for beta in feasible_betas:`
    orig_perf = roles_mod.time.perf_counter
    orig_sub = roles_mod.z3.substitute
    sub_count = {"n": 0}
    fake_offset = {"dt": 0.0}
    t_fixed = orig_perf()
    cs_budget = max(3000, int(round(3000 * scale)))

    def _spy_perf() -> float:
        return t_fixed + fake_offset["dt"]

    def _spy_sub(*args: Any, **kwargs: Any) -> Any:
        sub_count["n"] += 1
        if sub_count["n"] == 3:
            fake_offset["dt"] = max(10.0, cs_budget / 1000.0 + 1.0)
        return orig_sub(*args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(roles_mod.time, "perf_counter", _spy_perf)
        mp.setattr(roles_mod.z3, "substitute", _spy_sub)
        with pytest.raises(TimeoutError):
            projections_equal(
                co_cs,
                ["k", "h"],
                phi_128,
                z3.And(kc >= 0, kc <= 1, hc * hc == 2),
                max_qf_proj_enum=0,
                timeout_ms=cs_budget,
            )
    assert sub_count["n"] == 3

    # 4. _canon_comm_bool O(N log N) equivalence (mixed shared DAGs + unwrapped And(a,a)), N=2000 & N=10000
    ctx_c = co_cs.ctx
    xs = [z3.Bool(f"cx_{idx}", ctx=ctx_c) for idx in range(12)]
    hr = z3.Real("ch", ctx=ctx_c)
    s_chk = z3.SolverFor("QF_NRA", ctx=ctx_c)

    # Unwrapped And(a, a) where a = And(x, x)
    a_dup = z3.And(xs[0], xs[0])
    c_unwrap = _canon_comm_bool(z3.And(a_dup, a_dup), ctx_c)
    assert z3.eq(c_unwrap, xs[0])

    rng_c = random.Random(202612071)
    for _ in range(25):
        pool: list[z3.BoolRef] = [
            xs[0],
            xs[1],
            xs[2],
            hr > 0,
            hr * hr < 4,
            z3.And(xs[3], xs[4]),
            z3.Or(xs[5], hr > 1),
        ]
        for _step in range(12):
            op = rng_c.choice(["and", "or", "not", "imp", "xor", "if"])
            a_n = rng_c.choice(pool)
            b_n = rng_c.choice(pool)
            if op == "and":
                pool.append(z3.And(a_n, b_n))
            elif op == "or":
                pool.append(z3.Or(a_n, b_n))
            elif op == "not":
                pool.append(z3.Not(a_n))
            elif op == "imp":
                pool.append(z3.Implies(a_n, b_n))
            elif op == "xor":
                pool.append(z3.Xor(a_n, b_n))
            else:
                pool.append(z3.If(rng_c.choice(pool), a_n, b_n))
        dag_orig = pool[-1]
        dag_canon = _canon_comm_bool(dag_orig, ctx_c)
        s_chk.push()
        try:
            s_chk.add(dag_orig != dag_canon)
            assert s_chk.check() == z3.unsat
        finally:
            s_chk.pop()

    left2k: z3.BoolRef = z3.Bool("l_0", ctx=ctx_c)
    for idx in range(1, 2000):
        left2k = z3.And(left2k, z3.Bool(f"l_{idx}", ctx=ctx_c))
    t_2k = time.perf_counter()
    c_2k = _canon_comm_bool(left2k, ctx_c)
    assert (time.perf_counter() - t_2k) * 1000.0 < 2500.0 * scale
    assert c_2k.num_args() == 2000

    left10k: z3.BoolRef = z3.Bool("l10_0", ctx=ctx_c)
    for idx in range(1, 10000):
        left10k = z3.And(left10k, z3.Bool(f"l10_{idx}", ctx=ctx_c))
    t_10k = time.perf_counter()
    with pytest.raises(TimeoutError):
        _canon_comm_bool(left10k, ctx_c, deadline=time.perf_counter() - 0.001)
    assert (time.perf_counter() - t_10k) * 1000.0 < 150.0 * scale

    # 5. derive_roles._slice_proj_eq remaining-budget spy
    b_w_def = ExprBuilder()
    b_w_def.and_(
        b_w_def.ge(b_w_def.var("k"), b_w_def.int_const(0)),
        b_w_def.eq(
            b_w_def.var("w"),
            b_w_def.ite(
                b_w_def.eq(b_w_def.var("u"), b_w_def.var("m")),
                b_w_def.mul(b_w_def.int_const(2), b_w_def.var("k")),
                b_w_def.add(b_w_def.mul(b_w_def.int_const(2), b_w_def.var("k")), b_w_def.int_const(1)),
            ),
        ),
    )
    co_sl = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="m", sort=BoolSort(kind="bool")),
                PortDecl(port_id="k", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
                PortDecl(port_id="w", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
            ],
            [
                CompDecl(comp_id="cu", footprint=["u"]),
                CompDecl(comp_id="cm", footprint=["m"]),
                CompDecl(comp_id="cw", footprint=["u", "m", "k", "w"]),
            ],
            [
                RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_w_def.build())),
                RelationEntry(comp_id="cu", edit_id="set_u1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            ],
            edits=[
                EditDecl(
                    edit_id="set_u1",
                    repl=["cu"],
                    edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)]),
                )
            ],
        )
    )
    orig_pe = roles_mod.projections_equal
    orig_solver_set = z3.Solver.set
    pe_slice_records: list[tuple[int, list[int]]] = []
    active_slice_rec: list[list[int]] = []
    in_pe_depth = [0]
    slice_ticks = {"n": 0}
    sl_dt = {"dt": 0.0}
    orig_perf_sl = roles_mod.time.perf_counter
    t_fixed_sl = orig_perf_sl()
    sl_budget = max(300, int(round(400 * scale)))

    def _sl_perf() -> float:
        return t_fixed_sl + sl_dt["dt"]

    def _spy_pe(co_a: Any, ports_a: Any, p1_a: Any, p2_a: Any, **kw: Any) -> bool:
        is_fallback = kw.get("extra_slice") is not None and kw.get("max_qf_proj_enum") == 0
        sv_tos: list[int] = []
        in_pe_depth[0] += 1
        if is_fallback:
            active_slice_rec.append(sv_tos)
        try:
            return orig_pe(co_a, ports_a, p1_a, p2_a, **kw)
        finally:
            in_pe_depth[0] -= 1
            if is_fallback:
                active_slice_rec.pop()
                pe_slice_records.append((int(kw["timeout_ms"]), sv_tos))

    def _spy_solver_set(self: Any, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            if active_slice_rec:
                active_slice_rec[-1].append(int(args[1]))
            elif in_pe_depth[0] == 0 and self.num_scopes() == 2:
                # Advance fake clock deterministically only inside _slice_proj_eq's inner solver loop
                slice_ticks["n"] += 1
                sl_dt["dt"] += 0.0005
        return orig_solver_set(self, *args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(roles_mod.time, "perf_counter", _sl_perf)
        mp.setattr(roles_mod, "projections_equal", _spy_pe)
        mp.setattr(z3.Solver, "set", _spy_solver_set)
        res_sl = derive_roles(
            co_sl,
            [("1", "b0"), ("set_u1", "b0")],
            masking_mode_override="slice",
            timeout_ms=sl_budget,
        )
    assert ("w", "u") in res_sl.downstream_clause1_only
    assert slice_ticks["n"] > 0, "Expected fake clock spy to tick inside _slice_proj_eq loop"
    assert pe_slice_records, "Expected _slice_proj_eq to reach projections_equal fallback"
    for call_to, call_sv_tos in pe_slice_records:
        assert 0 < call_to < sl_budget, f"Unexpected full eff_timeout leak: {pe_slice_records}"
        assert call_sv_tos and all(sv_to <= call_to for sv_to in call_sv_tos), (
            f"Solver timeout exceeded remaining slice budget {call_to}: {call_sv_tos}"
        )

    # 6. QE res_sym == z3.unknown non-Real immediate TimeoutError (call_count == 1)
    co_qe_unk = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="x", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
                PortDecl(port_id="y", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
            ],
            [CompDecl(comp_id="c", footprint=["x", "y"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    xv_u, yv_u = co_qe_unk.port_vars["x"][0], co_qe_unk.port_vars["y"][0]
    calls_unk = {"n": 0}

    def _always_unknown(self: Any, *args: Any, **kwargs: Any) -> Any:
        calls_unk["n"] += 1
        return z3.unknown

    with monkeypatch.context() as mp:
        mp.setattr(z3.Solver, "check", _always_unknown)
        with pytest.raises(TimeoutError):
            projections_equal(
                co_qe_unk,
                ["x"],
                z3.And(xv_u >= 0, yv_u >= 0, xv_u + yv_u == 5),
                z3.And(xv_u >= 0, xv_u <= 4),
                max_qf_proj_enum=0,
                timeout_ms=100,
            )
    assert calls_unk["n"] == 1

    # 7. 40 non-constant mods (< 256 steps) _sanitize_neg_mod_for_qe deadline check
    iv_m, jv_m = co_qe_unk.port_vars["x"][0], co_qe_unk.port_vars["y"][0]
    mod40 = z3.And(*[(iv_m % (jv_m + 1 + k)) == 0 for k in range(40)])
    t_mod = time.perf_counter()
    with pytest.raises(TimeoutError):
        _sanitize_neg_mod_for_qe(mod40, co_qe_unk.ctx, deadline=time.perf_counter() + 0.0001)
    assert (time.perf_counter() - t_mod) * 1000.0 < 50.0 * scale

    # 8. BV(10) N=20k Not chain timeout_ms=50 check
    co_bv10 = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=10)),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            ],
            [CompDecl(comp_id="c", footprint=["bv", "u"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    bv10, u10 = co_bv10.port_vars["bv"][0], co_bv10.port_vars["u"][0]
    bv_chain: z3.BoolRef = z3.And(u10, z3.Extract(0, 0, bv10) == 1)
    for _ in range(20000):
        bv_chain = z3.Not(bv_chain)
    # Deterministic: a clock that advances 30 ms per read passes the 50 ms deadline at the
    # third read on any machine (measured: TimeoutError after 3 reads).
    step_state = {"t": 1000.0, "reads": 0}

    def _stepping_perf() -> float:
        step_state["reads"] += 1
        step_state["t"] += 0.030
        return step_state["t"]

    with monkeypatch.context() as mp:
        mp.setattr(roles_mod.time, "perf_counter", _stepping_perf)
        with pytest.raises(TimeoutError):
            projections_equal(co_bv10, ["u"], bv_chain, bv_chain, max_qf_proj_enum=0, timeout_ms=50)
    assert step_state["reads"] <= 6

    # Real clock: either outcome is correct; the call must stay bounded.
    t_bv = time.perf_counter()
    try:
        assert projections_equal(co_bv10, ["u"], bv_chain, bv_chain, max_qf_proj_enum=0, timeout_ms=50) is True
    except TimeoutError:
        pass
    assert (time.perf_counter() - t_bv) * 1000.0 < 500.0 * scale


def test_roles_r6_prune_dead_real_cond_ite_and_soundness() -> None:
    """Verify roles-R6-PRUNE handles simplified/reordered Real-cond term-Ifs, nested/cross-sort Ifs, and Step 3b/corner cases."""
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    scale = get_sla_scale()
    prune_timeout_ms = max(3000, int(round(3000 * scale)))

    def _build_cfsir_real_dag(cond_builder: Any, use_term_ite: bool, nested_ite: bool = False) -> ExprDAG:
        b = ExprBuilder()
        br1 = b.and_(
            b.var("b_k0"),
            b.eq(b.mul(b.var("h"), b.var("h")), b.real_const(2, 1)),
            b.ge(b.var("c"), b.real_const(1, 1)),
            b.le(b.var("c"), b.real_const(2, 1)),
            b.eq(
                b.var("s"),
                b.ite(
                    b.var("u"),
                    b.add(b.var("h"), b.var("c")),
                    b.neg(b.add(b.var("h"), b.var("c"))),
                ),
            ),
        )
        br2 = b.and_(
            b.var("b_k0"),
            b.iff(b.var("u"), b.var("b_bv0")),
            b.gt(b.var("h"), b.real_const(0, 1)),
            b.gt(b.var("c"), b.real_const(0, 1)),
            b.eq(
                b.add(b.mul(b.var("h"), b.var("h")), b.mul(b.var("c"), b.var("c"))),
                b.real_const(1, 1),
            ),
            b.eq(
                b.var("s"),
                b.ite(
                    b.var("b_bv1"),
                    b.add(b.var("h"), b.var("c")),
                    b.neg(b.add(b.var("h"), b.var("c"))),
                ),
            ),
        )
        cond = cond_builder(b)
        hc = b.mul(b.var("h"), b.var("c"))
        hpc = b.add(b.var("h"), b.var("c"))
        if nested_ite:
            c2 = b.gt(b.var("c"), b.real_const(2, 1))
            if use_term_ite:
                s_rel = b.eq(b.var("s"), b.ite(cond, b.ite(c2, hc, hpc), b.neg(hc)))
            else:
                s_rel = b.ite(
                    cond,
                    b.ite(c2, b.eq(b.var("s"), hc), b.eq(b.var("s"), hpc)),
                    b.eq(b.var("s"), b.neg(hc)),
                )
        else:
            s_rel = (
                b.eq(b.var("s"), b.ite(cond, hc, b.neg(hc)))
                if use_term_ite
                else b.ite(cond, b.eq(b.var("s"), hc), b.eq(b.var("s"), b.neg(hc)))
            )
        br3 = b.and_(
            b.var("b_k1"),
            b.ge(b.var("h"), b.real_const(1, 1)),
            b.le(b.var("h"), b.real_const(2, 1)),
            b.ge(b.var("c"), b.real_const(1, 1)),
            b.le(b.var("c"), b.real_const(3, 1)),
            s_rel,
        )
        b.or_(br1, b.or_(br2, br3))
        return b.build()

    b_disc = ExprBuilder()
    b_disc.and_(
        b_disc.eq(b_disc.var("b_k0"), b_disc.eq(b_disc.var("k"), b_disc.int_const(0))),
        b_disc.eq(b_disc.var("b_k1"), b_disc.eq(b_disc.var("k"), b_disc.int_const(1))),
        b_disc.eq(b_disc.var("b_bv0"), b_disc.in_set(b_disc.int_const(0), b_disc.var("bv"))),
        b_disc.eq(b_disc.var("b_bv1"), b_disc.in_set(b_disc.int_const(1), b_disc.var("bv"))),
    )
    b_disc_dag = b_disc.build()
    b_k0 = ExprBuilder()
    b_k0.eq(b_k0.var("k"), b_k0.int_const(0))
    b_s0 = ExprBuilder()
    b_s0.eq(b_s0.var("s"), b_s0.real_const(0, 1))

    # 1. Challenger 2 exact CFS-IR v1.0 reproducers (gt 3/10, disj Or, conj And, nested term-If)
    cond_specs = [
        ("gt", lambda b: b.gt(b.var("h"), b.real_const(3, 10)), False),
        ("or", lambda b: b.or_(b.gt(b.var("h"), b.real_const(1, 1)), b.gt(b.var("c"), b.real_const(2, 1))), False),
        ("and", lambda b: b.and_(b.gt(b.var("h"), b.real_const(1, 1)), b.gt(b.var("c"), b.real_const(2, 1))), False),
        ("nested", lambda b: b.gt(b.var("h"), b.real_const(3, 2)), True),
    ]
    for label, c_fn, is_nested in cond_specs:
        org = OrganizationIR(
            org_id=f"repro_prune_{label}",
            ports=[
                PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=3)),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=8)),
                PortDecl(port_id="b_k0", sort=BoolSort(kind="bool")),
                PortDecl(port_id="b_k1", sort=BoolSort(kind="bool")),
                PortDecl(port_id="b_bv0", sort=BoolSort(kind="bool")),
                PortDecl(port_id="b_bv1", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="c", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            components=[
                CompDecl(comp_id="ck", footprint=["k"]),
                CompDecl(comp_id="c_disc", footprint=["k", "bv", "b_k0", "b_k1", "b_bv0", "b_bv1"]),
                CompDecl(comp_id="cf", footprint=["b_k0", "b_k1", "b_bv0", "b_bv1", "u", "h", "c", "s"]),
            ],
            boundaries=["b0"],
            identity_edit="1",
            edits=[
                EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(edit_id="e_bool", repl=["cf"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
                EditDecl(edit_id="set_k0", repl=["ck"], edit_tag=EditPortSetTag(kind="port_set", port_id="k", assigned_comp_id="ck", target_values=[int_val(0)])),
                EditDecl(edit_id="set_s0", repl=["cf"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cf", target_values=[real_val(0, 1)])),
            ],
            compose_table=[],
            relations=[
                RelationEntry(comp_id="ck", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="c_disc", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_disc_dag)),
                RelationEntry(comp_id="cf", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_build_cfsir_real_dag(c_fn, True, is_nested))),
                RelationEntry(comp_id="cf", edit_id="e_bool", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_build_cfsir_real_dag(c_fn, False, is_nested))),
                RelationEntry(comp_id="ck", edit_id="set_k0", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_k0.build())),
                RelationEntry(comp_id="cf", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_s0.build())),
            ],
        )
        co = validate_static_and_algebra(org)
        phi_term = co.sol_formula("1", "b0")
        phi_bool = co.sol_formula("e_bool", "b0")
        s_v = co.port_vars["s"][0]
        t_eq = time.perf_counter()
        assert projections_equal(co, ["k", "u", "s"], phi_term, phi_bool, timeout_ms=prune_timeout_ms) is True
        assert (time.perf_counter() - t_eq) * 1000.0 < 2500.0 * scale
        assert projections_equal(co, ["k", "u", "s"], phi_term, z3.And(phi_bool, s_v >= 0), timeout_ms=prune_timeout_ms) is False

    # 2. f_dead == f_clean (offset in 1, 3, 7), Not/Iff/Arith, empty iface_vars, Bool-cond wrapping Real term-If, 3-level nested
    co_m = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=3)),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=["ea", "eb"])),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="c", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
                PortDecl(port_id="__mix_r_m_0", sort=r_any),
            ],
            [CompDecl(comp_id="cm", footprint=["k", "u", "e", "h", "c", "s", "__mix_r_m_0"])],
            [RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    kv, uv, _ev, hv, cv, sv, mix_user = (
        co_m.port_vars[p][0] for p in ("k", "u", "e", "h", "c", "s", "__mix_r_m_0")
    )
    ea_m, eb_m = co_m.enum_constructors["e"]["ea"], co_m.enum_constructors["e"]["eb"]
    dom_m = co_m.all_domain_constraints()
    br_base = z3.And(kv == 0, hv * hv == 2, cv >= 1, cv <= 2, sv == z3.If(uv, hv + cv, -(hv + cv)))
    br_circ = z3.And(kv == 1, hv > 0, cv > 0, hv * hv + cv * cv == 1, sv == z3.If(uv, hv + cv, -(hv + cv)))
    f_clean = z3.And(dom_m, z3.Or(br_base, br_circ))

    for off in (1, 3, 7):
        dead_infeas = z3.And(kv == 2, kv == 3, hv >= 1, cv >= 1, sv == z3.If(hv > z3.RealVal(off, ctx=co_m.ctx) / 10, hv * cv, -hv * cv))
        dead_u = z3.And(kv == 2, uv, z3.Not(uv), hv >= 1, cv >= 1, sv == z3.If(hv > z3.RealVal(off, ctx=co_m.ctx) / 10, hv * cv, -hv * cv))
        assert projections_equal(co_m, ["k", "u", "s"], z3.And(dom_m, z3.Or(br_base, br_circ, dead_infeas)), f_clean, timeout_ms=prune_timeout_ms) is True
        assert projections_equal(co_m, ["k", "u", "s"], z3.And(dom_m, z3.Or(br_base, br_circ, dead_u)), f_clean, timeout_ms=prune_timeout_ms) is True

    # Not / Iff / Arith (s == 1 + If(...))
    f_not_term = z3.And(dom_m, z3.Or(br_base, z3.And(kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 2, sv == 1 + z3.If(z3.Not(hv > z3.RealVal(3, ctx=co_m.ctx) / 10), hv * cv, -hv * cv))))
    f_not_bool = z3.And(dom_m, z3.Or(br_base, z3.And(kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 2, z3.If(z3.Not(hv > z3.RealVal(3, ctx=co_m.ctx) / 10), sv == 1 + hv * cv, sv == 1 - hv * cv))))
    assert projections_equal(co_m, ["k", "u", "s"], f_not_term, f_not_bool, timeout_ms=prune_timeout_ms) is True

    f_iff_term = z3.And(dom_m, z3.Or(br_base, z3.And(kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 2, sv == z3.If((hv > 1) == (cv > 1), hv * cv, -hv * cv))))
    f_iff_bool = z3.And(dom_m, z3.Or(br_base, z3.And(kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 2, z3.If((hv > 1) == (cv > 1), sv == hv * cv, sv == -hv * cv))))
    assert projections_equal(co_m, ["k", "u", "s"], f_iff_term, f_iff_bool, timeout_ms=prune_timeout_ms) is True

    # Empty iface_vars + dead And(False, term-If)
    co_pure_r = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="c", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="cr", footprint=["h", "c", "s"])],
            [RelationEntry(comp_id="cr", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    h_pr, c_pr, s_pr = co_pure_r.port_vars["h"][0], co_pure_r.port_vars["c"][0], co_pure_r.port_vars["s"][0]
    f_empty_iface = z3.Or(
        z3.And(h_pr * h_pr == 2, c_pr >= 1, c_pr <= 2, s_pr == h_pr + c_pr),
        z3.And(z3.BoolVal(False, ctx=co_pure_r.ctx), s_pr == z3.If(h_pr > z3.RealVal(3, ctx=co_pure_r.ctx) / 10, h_pr * c_pr, -h_pr * c_pr)),
    )
    f_empty_clean = z3.And(h_pr * h_pr == 2, c_pr >= 1, c_pr <= 2, s_pr == h_pr + c_pr)
    assert projections_equal(co_pure_r, ["s"], f_empty_iface, f_empty_clean, max_qf_proj_enum=0, timeout_ms=prune_timeout_ms) is True

    # If(u_active, If(h > 0.3, ...), ...) + 3-level nested Real term-If + cond-nested
    f_u_nest_t = z3.And(dom_m, br_base, sv == z3.If(uv, hv + cv, z3.If(hv > z3.RealVal(3, ctx=co_m.ctx) / 10, hv * cv, -hv * cv)))
    f_u_nest_b = z3.And(dom_m, br_base, z3.If(uv, sv == hv + cv, z3.If(hv > z3.RealVal(3, ctx=co_m.ctx) / 10, sv == hv * cv, sv == -hv * cv)))
    assert projections_equal(co_m, ["k", "u", "s"], f_u_nest_t, f_u_nest_b, timeout_ms=prune_timeout_ms) is True

    ite_3lvl = z3.If(
        hv > z3.RealVal(3, ctx=co_m.ctx) / 10,
        z3.If(cv > z3.RealVal(1, ctx=co_m.ctx) / 2, z3.If(hv + cv > 2, hv * cv, hv + cv), -hv * cv),
        hv - cv,
    )
    ite_3lvl_b = z3.If(
        hv > z3.RealVal(3, ctx=co_m.ctx) / 10,
        z3.If(cv > z3.RealVal(1, ctx=co_m.ctx) / 2, z3.If(hv + cv > 2, sv == hv * cv, sv == hv + cv), sv == -hv * cv),
        sv == hv - cv,
    )
    f_3t = z3.And(dom_m, z3.Or(br_base, z3.And(kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 3, sv == ite_3lvl)))
    f_3b = z3.And(dom_m, z3.Or(br_base, z3.And(kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 3, ite_3lvl_b)))
    assert projections_equal(co_m, ["k", "u", "s"], f_3t, f_3b, timeout_ms=prune_timeout_ms) is True

    cond_nest_t = z3.If(z3.If(hv > z3.RealVal(3, ctx=co_m.ctx) / 10, cv, -cv) > z3.RealVal(1, ctx=co_m.ctx) / 2, hv * cv, -hv * cv)
    cond_nest_b = z3.If(z3.If(hv > z3.RealVal(3, ctx=co_m.ctx) / 10, cv > z3.RealVal(1, ctx=co_m.ctx) / 2, -cv > z3.RealVal(1, ctx=co_m.ctx) / 2), sv == hv * cv, sv == -hv * cv)
    f_cnt = z3.And(dom_m, z3.Or(br_base, z3.And(kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 2, sv == cond_nest_t)))
    f_cnb = z3.And(dom_m, z3.Or(br_base, z3.And(kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 2, cond_nest_b)))
    assert projections_equal(co_m, ["k", "u", "s"], f_cnt, f_cnb, timeout_ms=prune_timeout_ms) is True

    # Dead cross-sort d_aux & live cross-sort d_aux(r_aux)
    ev_m = co_m.port_vars["e"][0]
    f_daux_dead = z3.And(dom_m, z3.Or(z3.And(kv == 0, hv * hv == 2), z3.And(kv == 1, uv, z3.Not(uv), ev_m == z3.If(hv > 1, ea_m, eb_m))))
    assert projections_equal(co_m, ["k", "e"], f_daux_dead, z3.And(dom_m, kv == 0, hv * hv == 2), timeout_ms=prune_timeout_ms) is True

    f_daux_live = z3.And(dom_m, hv > 0, hv * hv == 2, ev_m == z3.If(z3.If(hv > z3.RealVal(3, ctx=co_m.ctx) / 10, hv, -hv) > 1, ea_m, eb_m))
    assert projections_equal(co_m, ["e"], f_daux_live, ev_m == ea_m, timeout_ms=prune_timeout_ms) is True
    assert projections_equal(co_m, ["e"], f_daux_live, ev_m == eb_m, timeout_ms=prune_timeout_ms) is False

    # User port literally named __mix_r_m_0 is preserved cleanly
    f_col_t = z3.And(dom_m, hv >= 1, hv <= 2, cv >= 1, cv <= 2, mix_user == hv, sv == z3.If(hv > 1, hv * cv, -hv * cv))
    f_col_b = z3.And(dom_m, hv >= 1, hv <= 2, cv >= 1, cv <= 2, mix_user == hv, z3.If(hv > 1, sv == hv * cv, sv == -hv * cv))
    assert projections_equal(co_m, ["__mix_r_m_0", "s"], f_col_t, f_col_b, timeout_ms=prune_timeout_ms) is True
    assert projections_equal(co_m, ["__mix_r_m_0", "s"], f_col_t, z3.And(f_col_b, mix_user > 2), timeout_ms=prune_timeout_ms) is False

    # Step 3b nested discrete And/Or inside Xor/Implies/If + ToReal(IntVal(2)) & ToReal(k)
    f_s3b = z3.And(
        dom_m,
        z3.Xor(z3.And(kv == 0, uv, ev_m == ea_m), hv > 1),
        z3.Implies(z3.Or(kv == 1, z3.Not(uv)), sv == hv),
        z3.If(z3.And(kv == 0, ev_m == eb_m), sv >= 0, sv <= 10),
    )
    assert projections_equal(co_m, ["k", "s"], f_s3b, f_s3b, timeout_ms=prune_timeout_ms) is True
    assert projections_equal(co_pure_r, [], f_empty_iface, f_empty_clean, timeout_ms=prune_timeout_ms) is True
    assert projections_equal(co_pure_r, [], f_empty_iface, z3.BoolVal(False, ctx=co_pure_r.ctx), timeout_ms=prune_timeout_ms) is False
    with pytest.raises(CFSIRError):
        projections_equal(co_m, ["nonexistent_port"], f_clean, f_clean, timeout_ms=prune_timeout_ms)
    assert projections_equal(co_m, ["s"], z3.And(dom_m, sv == z3.ToReal(z3.IntVal(2, ctx=co_m.ctx))), sv == 2, timeout_ms=prune_timeout_ms) is True
    assert projections_equal(co_m, ["s"], z3.And(dom_m, kv <= 1, sv == z3.ToReal(kv)), z3.Or(sv == 0, sv == 1), timeout_ms=prune_timeout_ms) is True
    assert projections_equal(co_m, ["s"], z3.And(dom_m, kv <= 1, sv == z3.ToReal(kv)), sv == 0, timeout_ms=prune_timeout_ms) is False


def test_roles_r6_prune_negative_controls_and_diff_fuzz(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify negative controls never falsely prune, roles-R5 past-budget unknown raises TimeoutError, and 100-trial differential fuzzing passes."""
    scale = get_sla_scale()
    fuzz_timeout_ms = max(3000, int(round(3000 * scale)))
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    co = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="c", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
                PortDecl(port_id="r", sort=r_any),
            ],
            [CompDecl(comp_id="cp", footprint=["k", "u", "h", "c", "s", "r"])],
            [RelationEntry(comp_id="cp", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    kv, uv, hv, cv, sv, rv = (co.port_vars[p][0] for p in ("k", "u", "h", "c", "s", "r"))
    dom = co.all_domain_constraints()

    # 1. Live Real-cond If perturbation -> False
    f_live_1 = z3.And(dom, kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 3, sv == z3.If(hv > z3.RealVal(3, ctx=co.ctx) / 10, hv * cv, -hv * cv))
    f_live_2 = z3.And(dom, kv == 1, hv >= 1, hv <= 2, cv >= 1, cv <= 3, sv == z3.If(hv > z3.RealVal(3, ctx=co.ctx) / 2, hv * cv, -hv * cv))
    assert projections_equal(co, ["k", "s"], f_live_1, f_live_2, timeout_ms=fuzz_timeout_ms) is False

    # 2. EQ + Or negative control
    f_eq_or = z3.And(dom, hv >= 1, hv <= 2, z3.Or(hv > 1, sv == z3.If(uv, hv, -hv)))
    assert projections_equal(co, ["h", "s"], f_eq_or, z3.And(dom, hv >= 1, hv <= 2, z3.Or(hv > 1, sv == hv)), timeout_ms=fuzz_timeout_ms) is False
    assert projections_equal(co, ["h", "s"], f_eq_or, z3.And(dom, hv >= 1, hv <= 2, z3.Or(hv > 1, z3.If(uv, sv == hv, sv == -hv))), timeout_ms=fuzz_timeout_ms) is True

    # 3. Non-complementary Or pairs in projections_equal (h != 0 constraint)
    f_noncomp = z3.And(hv >= -1, hv <= 1, z3.Or(hv > 0, rv == 1), z3.Or(hv < 0, rv == 2))
    assert projections_equal(co, ["h"], f_noncomp, z3.And(hv >= -1, hv <= 1), max_qf_proj_enum=0, timeout_ms=fuzz_timeout_ms) is False
    assert projections_equal(co, ["h"], f_noncomp, z3.And(hv >= -1, hv <= 1, hv != 0), max_qf_proj_enum=0, timeout_ms=fuzz_timeout_ms) is True
    f_noncomp_2 = z3.And(hv >= 0, hv <= 3, z3.Or(hv > 1, rv == hv), z3.Or(hv > 2, rv == -hv))
    assert projections_equal(co, ["h"], f_noncomp_2, z3.And(hv >= 0, hv <= 3), max_qf_proj_enum=0, timeout_ms=fuzz_timeout_ms) is False

    # 4. Direct _prune_dead_aux_real_expr negative & positive controls + cycle + deadline
    r0 = z3.Real("__aux_r0", ctx=co.ctx)
    r1 = z3.Real("__aux_r1", ctx=co.ctx)
    aux_names = {"__aux_r0", "__aux_r1"}
    rem_ok = lambda: 1000

    neg_exprs = [
        r0 > 0,
        r0 * r0 == -1,
        r0 == r0 + 1,
        z3.And(r0 == -hv, z3.Or(hv > 1, r0 == hv)),
        z3.And(z3.Or(hv > 1, r0 == 1), z3.Or(hv < 0, r0 == 2)),
        z3.And(z3.Or(hv > 2, r0 == 1), z3.Or(z3.Not(hv > 1), r0 == 2)),
        z3.And(z3.Or(r0 > 0, r0 == 1), z3.Or(z3.Not(r0 > 0), r0 == 2)),
        z3.And(z3.Or(r0 == 1, r0 == 2), z3.Or(hv > 0, r0 == 3)),
        z3.And(z3.Or(hv > 0, r0 == r1), z3.Or(hv < 0, r0 == 0)),
    ]
    for ne in neg_exprs:
        pruned_ne = _prune_dead_aux_real_expr(ne, aux_names, co.ctx, rem_ok)
        assert z3.eq(pruned_ne, ne), f"Unexpected pruning on negative control {ne}"

    pos_exprs = [
        z3.And(z3.Or(z3.Not(hv > 0), z3.Not(cv > 0), r0 == 1), z3.Or(z3.And(hv > 0, cv > 0), r0 == 2)),
        z3.And(z3.Or(hv <= 1, r0 == 1), z3.Or(hv > 1, r0 == 2)),
        z3.And(r1 == r0 + 1, z3.Or(hv <= 0, r0 == hv), z3.Or(z3.Not(hv <= 0), r0 == -hv)),
        r0 == hv * cv,
        z3.And(z3.Or(z3.Not(z3.Not(hv > 0)), r0 == 1), z3.Or(z3.Not(hv > 0), r0 == 2)),
    ]
    for pe in pos_exprs:
        pruned_pe = _prune_dead_aux_real_expr(pe, aux_names, co.ctx, rem_ok)
        assert z3.is_true(pruned_pe), f"Expected True after pruning {pe}, got {pruned_pe}"

    with pytest.raises(TimeoutError):
        _prune_dead_aux_real_expr(
            r0 == hv,
            aux_names,
            co.ctx,
            rem_ok,
            deadline=time.perf_counter() - 0.001,
        )

    # 5. roles-R5 past-budget z3.unknown fault injection -> TimeoutError on projections_equal & derive_roles
    import fable_harness.kernel.roles as roles_mod

    co_r5 = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_any),
                PortDecl(port_id="s", sort=r_any),
            ],
            [
                CompDecl(comp_id="cu", footprint=["u"]),
                CompDecl(comp_id="ch", footprint=["u", "h", "s"]),
            ],
            [
                RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_var_dag("s", "h"))),
                RelationEntry(comp_id="cu", edit_id="set_u1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True))),
            ],
            edits=[
                EditDecl(edit_id="set_u1", repl=["cu"], edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[bool_val(True)])),
            ],
        )
    )
    hr5, sr5 = co_r5.port_vars["h"][0], co_r5.port_vars["s"][0]
    orig_perf_r5 = roles_mod.time.perf_counter
    r5_dt = {"dt": 0.0}

    def _r5_perf() -> float:
        return orig_perf_r5() + r5_dt["dt"]

    def _r5_slow_unknown(self: Any, *args: Any, **kwargs: Any) -> Any:
        r5_dt["dt"] += 0.025
        return z3.unknown

    with monkeypatch.context() as mp:
        mp.setattr(roles_mod.time, "perf_counter", _r5_perf)
        mp.setattr(z3.Solver, "check", _r5_slow_unknown)
        with pytest.raises(TimeoutError):
            projections_equal(
                co_r5, ["s"], z3.And(hr5 * hr5 == 2, sr5 == hr5), z3.And(hr5 * hr5 == 2, sr5 == -hr5), timeout_ms=20
            )
        r5_dt["dt"] = 0.0
        with pytest.raises(TimeoutError):
            derive_roles(co_r5, [("1", "b0"), ("set_u1", "b0")], timeout_ms=20)

    # 6. 50-trial term-If == reordered Bool-If + 50-trial randomized differential fuzzing vs exact Z3 elim-term-ite + nlqsat / QF_NRA oracle
    rng = random.Random(2026120702)
    sl_oracle = z3.SolverFor("QF_NRA", ctx=co.ctx)
    elim_ite_tactic = z3.Tactic("elim-term-ite", ctx=co.ctx)
    disc_vals = [(k_i, u_b) for k_i in (0, 1) for u_b in (False, True)]

    def _build_rand_pair() -> tuple[z3.BoolRef, z3.BoolRef]:
        t_branches: list[z3.BoolRef] = []
        b_branches: list[z3.BoolRef] = []
        for _ in range(rng.randint(2, 3)):
            k_i = rng.randint(0, 1)
            u_b = rng.choice([True, False])
            thresh = z3.RealVal(rng.choice([1, 3, 5]), ctx=co.ctx) / 2
            mode_cond = rng.choice(["gt", "or", "and"])
            if mode_cond == "gt":
                c_expr = hv > thresh
            elif mode_cond == "or":
                c_expr = z3.Or(hv > thresh, cv > 2)
            else:
                c_expr = z3.And(hv > thresh, cv > 1)
            sq = rng.choice([2, 3])
            hc_term = hv * cv if rng.random() < 0.5 else hv + cv
            alt_term = -(hv * cv) if rng.random() < 0.5 else hv - cv
            head = [kv == k_i, uv == z3.BoolVal(u_b, ctx=co.ctx), hv >= 1, hv <= 2, cv >= 1, cv <= 3, hv * hv == sq]
            t_branches.append(z3.And(*head, sv == z3.If(c_expr, hc_term, alt_term)))
            b_branches.append(z3.And(*head, z3.If(c_expr, sv == hc_term, sv == alt_term)))
        rng.shuffle(b_branches)
        return z3.And(dom, z3.Or(*t_branches)), z3.And(dom, z3.Or(*b_branches))

    for trial in range(50):
        f_term, f_bool = _build_rand_pair()
        assert projections_equal(co, ["k", "u", "s"], f_term, f_bool, timeout_ms=fuzz_timeout_ms) is True, (
            f"term-If == reordered Bool-If mismatch at trial {trial}"
        )

    def _collect_real_consts(expr: z3.ExprRef) -> list[z3.ExprRef]:
        found: dict[int, z3.ExprRef] = {}
        stack: list[z3.ExprRef] = [expr]
        seen: set[int] = set()
        while stack:
            cur = stack.pop()
            cid = cur.get_id()
            if cid in seen:
                continue
            seen.add(cid)
            if z3.is_app(cur) and cur.decl().kind() == z3.Z3_OP_UNINTERPRETED and cur.num_args() == 0:
                found[cid] = cur
            stack.extend(cur.children())
        return list(found.values())

    def _elim_bool_ite(expr: z3.ExprRef) -> z3.ExprRef:
        if z3.is_app(expr) and expr.decl().kind() == z3.Z3_OP_ITE and z3.is_bool(expr):
            c_e, t_e, f_e = [_elim_bool_ite(x) for x in expr.children()]
            return z3.Or(z3.And(c_e, t_e), z3.And(z3.Not(c_e), f_e))
        ch = expr.children()
        if not ch:
            return expr
        nch = [_elim_bool_ite(x) for x in ch]
        return expr.decl()(*nch) if any(not z3.eq(a, b) for a, b in zip(ch, nch)) else expr

    def _elim_ite_formula(expr: z3.BoolRef) -> z3.BoolRef:
        g_ite = z3.Goal(ctx=co.ctx)
        g_ite.add(_elim_bool_ite(expr))
        res_ite = elim_ite_tactic(g_ite)
        if len(res_ite) == 0:
            return z3.BoolVal(False, ctx=co.ctx)
        return z3.Or(
            *[
                z3.And(*list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=co.ctx)
                for sg in res_ite
            ]
        )

    def _rename_non_s(expr: z3.BoolRef, tag: str) -> tuple[list[z3.ExprRef], z3.BoolRef]:
        q_vars = [v for v in _collect_real_consts(expr) if not z3.eq(v, sv)]
        if not q_vars:
            return [], expr
        fresh_q = [z3.Real(f"__orac_{tag}_{idx}", ctx=co.ctx) for idx in range(len(q_vars))]
        return fresh_q, z3.substitute(expr, list(zip(q_vars, fresh_q)))

    def _check_exists_forall_sat(
        pos_list: list[z3.BoolRef],
        neg_list: list[z3.BoolRef],
    ) -> bool:
        if not pos_list:
            return False
        s_fresh = z3.Real("__orac_s", ctx=co.ctx)
        pos_parts: list[z3.BoolRef] = []
        pos_vars: list[z3.ExprRef] = [s_fresh]
        for idx, e_sub in enumerate(pos_list):
            vs, ren = _rename_non_s(e_sub, f"p{idx}")
            pos_vars.extend(vs)
            pos_parts.append(z3.substitute(ren, [(sv, s_fresh)]))
        pos_body = pos_parts[0] if len(pos_parts) == 1 else z3.Or(*pos_parts)

        if not neg_list:
            sl_oracle.push()
            try:
                sl_oracle.add(pos_body)
                rk = sl_oracle.check()
                assert rk in (z3.sat, z3.unsat)
                return rk == z3.sat
            finally:
                sl_oracle.pop()

        neg_parts: list[z3.BoolRef] = []
        neg_vars: list[z3.ExprRef] = []
        for idx, e_sub in enumerate(neg_list):
            vs, ren = _rename_non_s(e_sub, f"n{idx}")
            neg_vars.extend(vs)
            neg_parts.append(z3.substitute(ren, [(sv, s_fresh)]))
        neg_body = neg_parts[0] if len(neg_parts) == 1 else z3.Or(*neg_parts)
        closed_ef = (
            z3.Exists(pos_vars, z3.ForAll(neg_vars, z3.And(pos_body, z3.Not(neg_body))))
            if neg_vars
            else z3.Exists(pos_vars, z3.And(pos_body, z3.Not(neg_body)))
        )
        fc = z3.Context()
        g_ef = z3.Goal(ctx=fc)
        g_ef.add(closed_ef.translate(fc))
        res_ef = z3.Tactic("nlqsat", ctx=fc)(g_ef)
        if len(res_ef) == 0:
            return False
        for sg in res_ef:
            if len(sg) == 0:
                return True
        out_ef = z3.Or(
            *[
                z3.And(*list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=fc)
                for sg in res_ef
            ]
        )
        if z3.is_true(out_ef):
            return True
        if z3.is_false(out_ef):
            return False
        assert not _has_quantifier(out_ef)
        s_fc = z3.SolverFor("QF_NRA", ctx=fc)
        s_fc.add(out_ef)
        rk2 = s_fc.check()
        assert rk2 in (z3.sat, z3.unsat)
        return rk2 == z3.sat

    for trial in range(50):
        f1, _ = _build_rand_pair()
        _, f2 = _build_rand_pair()
        proj_ps = rng.choice([["k", "s"], ["u", "s"], ["k", "u"]])
        got = projections_equal(co, proj_ps, f1, f2, timeout_ms=fuzz_timeout_ms)

        def _subs_by_dk(phi: z3.BoolRef) -> dict[tuple[Any, ...], list[z3.BoolRef]]:
            grouped: dict[tuple[Any, ...], list[z3.BoolRef]] = {}
            for k_i, u_b in disc_vals:
                sub = z3.simplify(
                    z3.substitute(
                        phi,
                        [(kv, z3.IntVal(k_i, ctx=co.ctx)), (uv, z3.BoolVal(u_b, ctx=co.ctx))],
                    )
                )
                if z3.is_false(sub):
                    continue
                dk = tuple(k_i if p == "k" else u_b for p in proj_ps if p != "s")
                grouped.setdefault(dk, []).append(_elim_ite_formula(sub))
            return grouped

        g1 = _subs_by_dk(f1)
        g2 = _subs_by_dk(f2)
        expected_eq = True
        for dk in set(g1) | set(g2):
            list1 = g1.get(dk, [])
            list2 = g2.get(dk, [])
            if "s" not in proj_ps:
                sat1 = False
                for e_sub in list1:
                    sl_oracle.push()
                    try:
                        sl_oracle.add(e_sub)
                        if sl_oracle.check() == z3.sat:
                            sat1 = True
                            break
                    finally:
                        sl_oracle.pop()
                sat2 = False
                for e_sub in list2:
                    sl_oracle.push()
                    try:
                        sl_oracle.add(e_sub)
                        if sl_oracle.check() == z3.sat:
                            sat2 = True
                            break
                    finally:
                        sl_oracle.pop()
                if sat1 != sat2:
                    expected_eq = False
                    break
            else:
                if _check_exists_forall_sat(list1, list2) or _check_exists_forall_sat(list2, list1):
                    expected_eq = False
                    break
        assert got == expected_eq, f"Differential fuzz mismatch at trial {trial}, ports={proj_ps}"


# ---------------------------------------------------------------------------
# 8. Iteration-9 Regressions: Nested Pure-Real Term-If, nlqsat, and QE Budget
# ---------------------------------------------------------------------------


def test_r9_nested_pure_real_term_ite_nlqsat_and_qe_budget(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify nested pure-Real Term-If lifting, _nlqsat_sat elimination/fallback, C6 QE sub-cap, and tiny/R5 deadlines."""
    import fable_harness.kernel.roles as roles_mod

    scale = get_sla_scale()
    r9_3000 = max(3000, int(round(3000 * scale)))
    r9_5000 = max(5000, int(round(5000 * scale)))
    r_pos = RealSort(kind="real", nonnegative=True, strictly_positive=True)
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)

    # 1. Exact Challenger-2 repro_term vs repro_bool CFS-IR v1.0
    def _build_repro_org(use_term_base: bool) -> OrganizationIR:
        def _mk_repro_dag(term_mode: bool) -> ExprDAG:
            b = ExprBuilder()
            c_a = b.or_(b.gt(b.var("h"), b.real_const(3, 2)), b.gt(b.var("c"), b.real_const(2, 1)))
            c_a2 = b.and_(b.gt(b.var("h"), b.real_const(1, 1)), b.gt(b.var("c"), b.real_const(3, 2)))
            hc = b.mul(b.var("h"), b.var("c"))
            hpc = b.add(b.var("h"), b.var("c"))
            nhc = b.neg(hc)
            if term_mode:
                s_a = b.eq(b.var("s"), b.ite(c_a, b.ite(c_a2, hc, hpc), nhc))
                s_b = b.eq(
                    b.var("s"),
                    b.ite(
                        b.gt(b.var("h"), b.real_const(3, 2)),
                        b.ite(b.gt(b.var("c"), b.real_const(5, 2)), hc, hpc),
                        nhc,
                    ),
                )
            else:
                s_a = b.ite(c_a, b.ite(c_a2, b.eq(b.var("s"), hc), b.eq(b.var("s"), hpc)), b.eq(b.var("s"), nhc))
                s_b = b.ite(
                    b.gt(b.var("h"), b.real_const(3, 2)),
                    b.ite(b.gt(b.var("c"), b.real_const(5, 2)), b.eq(b.var("s"), hc), b.eq(b.var("s"), hpc)),
                    b.eq(b.var("s"), nhc),
                )
            br_a = b.and_(
                b.var("bk1"),
                b.ge(b.var("h"), b.real_const(1, 1)),
                b.le(b.var("h"), b.real_const(2, 1)),
                b.ge(b.var("c"), b.real_const(1, 1)),
                b.le(b.var("c"), b.real_const(3, 1)),
                b.eq(b.mul(b.var("h"), b.var("h")), b.real_const(3, 1)),
                s_a,
            )
            br_b = b.and_(
                b.var("bk1"),
                b.ge(b.var("h"), b.real_const(1, 1)),
                b.le(b.var("h"), b.real_const(2, 1)),
                b.ge(b.var("c"), b.real_const(1, 1)),
                b.le(b.var("c"), b.real_const(3, 1)),
                b.eq(b.mul(b.var("h"), b.var("h")), b.real_const(2, 1)),
                s_b,
            )
            br_c = b.and_(
                b.var("bk0"),
                b.eq(b.mul(b.var("h"), b.var("h")), b.real_const(2, 1)),
                b.ge(b.var("c"), b.real_const(1, 1)),
                b.le(b.var("c"), b.real_const(2, 1)),
                b.eq(b.var("s"), hpc),
            )
            b.or_(br_a, b.or_(br_b, br_c))
            return b.build()

        bd = ExprBuilder()
        bd.and_(
            bd.eq(bd.var("bk0"), bd.eq(bd.var("k"), bd.int_const(0))),
            bd.eq(bd.var("bk1"), bd.eq(bd.var("k"), bd.int_const(1))),
        )
        return OrganizationIR(
            org_id=f"r9_repro_{'term' if use_term_base else 'bool'}",
            ports=[
                PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                PortDecl(port_id="bk0", sort=BoolSort(kind="bool")),
                PortDecl(port_id="bk1", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="c", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            components=[
                CompDecl(comp_id="ck", footprint=["k"]),
                CompDecl(comp_id="ckb", footprint=["k", "bk0", "bk1"]),
                CompDecl(comp_id="cf", footprint=["bk0", "bk1", "h", "c", "s"]),
            ],
            boundaries=["b0"],
            identity_edit="1",
            edits=[
                EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(edit_id="eb", repl=["cf"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
                EditDecl(edit_id="ep", repl=["cf"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
                EditDecl(
                    edit_id="sk0",
                    repl=["ck"],
                    edit_tag=EditPortSetTag(kind="port_set", port_id="k", assigned_comp_id="ck", target_values=[int_val(0)]),
                ),
                EditDecl(
                    edit_id="ss0",
                    repl=["cf"],
                    edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cf", target_values=[real_val(0, 1)]),
                ),
            ],
            compose_table=[],
            relations=[
                RelationEntry(comp_id="ck", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="ckb", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=bd.build())),
                RelationEntry(comp_id="cf", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_mk_repro_dag(use_term_base))),
                RelationEntry(comp_id="cf", edit_id="eb", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_mk_repro_dag(False))),
                RelationEntry(comp_id="cf", edit_id="ep", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
                RelationEntry(comp_id="ck", edit_id="sk0", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("k", 0))),
                RelationEntry(comp_id="cf", edit_id="ss0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
            ],
        )

    co_term = validate_static_and_algebra(_build_repro_org(True), timeout_ms=r9_3000)
    co_bool = validate_static_and_algebra(_build_repro_org(False), timeout_ms=r9_3000)
    pairs_repro = [("1", "b0"), ("sk0", "b0"), ("ss0", "b0")]
    for budget_ms in (r9_3000, r9_5000):
        assert derive_roles(co_term, pairs_repro, timeout_ms=budget_ms).downstream == [("s", "k")]
        assert derive_roles(co_bool, pairs_repro, timeout_ms=budget_ms).downstream == [("s", "k")]
    assert projections_equal(co_term, ["k", "s"], co_term.sol_formula("1", "b0"), co_term.sol_formula("eb", "b0"), timeout_ms=r9_3000) is True
    assert projections_equal(co_term, ["k", "s"], co_term.sol_formula("1", "b0"), co_term.sol_formula("ep", "b0"), timeout_ms=r9_3000) is False

    # 2. 15-trial seed=2026120799 2-level nested pure-Real Term-If sweep
    co_sw = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="k", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                PortDecl(port_id="u", sort=BoolSort(kind="bool")),
                PortDecl(port_id="h", sort=r_pos),
                PortDecl(port_id="c", sort=r_pos),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="cm", footprint=["k", "u", "h", "c", "s"])],
            [RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    kv, uv, hv, cv, sv = (co_sw.port_vars[p][0] for p in ("k", "u", "h", "c", "s"))
    dom_sw = co_sw.all_domain_constraints()
    rng_sw = random.Random(2026120799)
    for trial in range(15):
        t_brs: list[z3.BoolRef] = []
        b_brs: list[z3.BoolRef] = []
        for _ in range(2):
            k_i = rng_sw.randint(0, 1)
            u_b = rng_sw.choice([True, False])
            sq = rng_sw.choice([2, 3, 5])
            c1 = (hv > z3.RealVal(3, ctx=co_sw.ctx) / 2) if rng_sw.random() < 0.5 else z3.Or(hv > 1, cv > 2)
            c2 = (cv > z3.RealVal(5, ctx=co_sw.ctx) / 2) if rng_sw.random() < 0.5 else z3.And(hv > 1, cv > z3.RealVal(3, ctx=co_sw.ctx) / 2)
            t1, t2, t3 = hv * cv, hv + cv, -(hv * cv)
            head = [kv == k_i, uv == z3.BoolVal(u_b, ctx=co_sw.ctx), hv >= 1, hv <= 2, cv >= 1, cv <= 3, hv * hv == sq]
            t_brs.append(z3.And(*head, sv == z3.If(c1, z3.If(c2, t1, t2), t3)))
            b_brs.append(z3.And(*head, z3.If(c1, z3.If(c2, sv == t1, sv == t2), sv == t3)))
        rng_sw.shuffle(b_brs)
        assert (
            projections_equal(
                co_sw,
                ["k", "u", "s"],
                z3.And(dom_sw, z3.Or(*t_brs)),
                z3.And(dom_sw, z3.Or(*b_brs)),
                timeout_ms=r9_3000,
            )
            is True
        ), f"seed=2026120799 trial {trial} failed"

    # 3. 3-level nested 3-branch (h^2 in {2, 3, 5}) mixed discrete/Real (ch_ud=True) + pure-Real (ch_ud=False) + constants/Or/Xor/ToReal controls
    br3_t = [
        z3.And(
            kv == 1,
            hv >= 1,
            hv <= 3,
            cv >= 1,
            cv <= 3,
            hv * hv == sq,
            sv
            == z3.If(
                z3.And(uv, hv > 1),
                z3.If(cv > z3.RealVal(3, ctx=co_sw.ctx) / 2, z3.If(hv + cv > 3, hv * cv, hv + cv), -(hv * cv)),
                z3.If(uv, hv - cv, -(hv + cv)),
            ),
        )
        for sq in (2, 3, 5)
    ]
    br3_b = [
        z3.And(
            kv == 1,
            hv >= 1,
            hv <= 3,
            cv >= 1,
            cv <= 3,
            hv * hv == sq,
            z3.If(
                z3.And(uv, hv > 1),
                z3.If(cv > z3.RealVal(3, ctx=co_sw.ctx) / 2, z3.If(hv + cv > 3, sv == hv * cv, sv == hv + cv), sv == -(hv * cv)),
                z3.If(uv, sv == hv - cv, sv == -(hv + cv)),
            ),
        )
        for sq in (2, 3, 5)
    ]
    f3_t = z3.And(dom_sw, z3.Or(*br3_t))
    f3_b = z3.And(dom_sw, z3.Or(*reversed(br3_b)))
    assert projections_equal(co_sw, ["k", "u", "s"], f3_t, f3_b, timeout_ms=r9_5000) is True
    assert projections_equal(co_sw, ["k", "u", "s"], f3_t, z3.And(dom_sw, *br3_b[:2]), timeout_ms=r9_5000) is False

    # Constants-only If, ToReal(IntVal) inside pure-Real If, mixed Or/Xor, and ForAll+mbqi fallback
    f_const_t = z3.And(
        dom_sw,
        sv == z3.If(z3.RealVal(1, ctx=co_sw.ctx) < 2, z3.ToReal(z3.IntVal(3, ctx=co_sw.ctx)), z3.ToReal(z3.IntVal(4, ctx=co_sw.ctx))),
    )
    assert projections_equal(co_sw, ["s"], f_const_t, sv == 3, timeout_ms=r9_3000) is True
    f_xor_t = z3.And(dom_sw, z3.Xor(uv, sv == z3.If(hv > 1, hv * cv, -hv * cv)), hv * hv == 2, cv >= 1, cv <= 2)
    f_xor_b = z3.And(dom_sw, z3.Xor(uv, z3.If(hv > 1, sv == hv * cv, sv == -hv * cv)), hv * hv == 2, cv >= 1, cv <= 2)
    assert projections_equal(co_sw, ["u", "s"], f_xor_t, f_xor_b, timeout_ms=r9_3000) is True
    f_mbqi_t = z3.And(dom_sw, hv >= 1, hv <= 2, sv == z3.ToReal(kv) + z3.If(hv > 1, hv, -hv))
    f_mbqi_b = z3.And(dom_sw, hv >= 1, hv <= 2, z3.If(hv > 1, sv == z3.ToReal(kv) + hv, sv == z3.ToReal(kv) - hv))
    assert projections_equal(co_sw, ["s"], f_mbqi_t, f_mbqi_b, timeout_ms=r9_3000) is True
    assert projections_equal(co_sw, ["s"], f_mbqi_t, z3.And(dom_sw, hv >= 1, hv <= 2, sv == z3.ToReal(kv) + hv), timeout_ms=r9_3000) is False

    # 4. Pure-Real-only org (_qe_single has_real=True + 8-sibling >32-split QF elim-term-ite fallback)
    co_pr = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="x", sort=r_any),
                PortDecl(port_id="y", sort=r_any),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="cp", footprint=["x", "y", "s"])],
            [RelationEntry(comp_id="cp", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    xp, yp, sp = (co_pr.port_vars[p][0] for p in ("x", "y", "s"))
    sum8 = sum(z3.If(xp > z3.RealVal(i, ctx=co_pr.ctx), z3.RealVal(1, ctx=co_pr.ctx), z3.RealVal(0, ctx=co_pr.ctx)) for i in range(8))
    f_sum8 = z3.And(xp > 0, xp * xp == 121, sp == sum8)
    assert projections_equal(co_pr, ["s"], f_sum8, sp == 8, max_qf_proj_enum=0, timeout_ms=r9_3000) is True
    assert projections_equal(co_pr, ["s"], f_sum8, sp == 7, max_qf_proj_enum=0, timeout_ms=r9_3000) is False

    f_pr_2br_t = z3.Or(
        z3.And(xp >= 1, xp <= 2, yp >= 1, yp <= 3, xp * xp == 3, sp == z3.If(xp > z3.RealVal(3, ctx=co_pr.ctx) / 2, z3.If(yp > 2, xp * yp, xp + yp), -(xp * yp))),
        z3.And(xp >= 1, xp <= 2, yp >= 1, yp <= 3, xp * xp == 2, sp == z3.If(xp > z3.RealVal(3, ctx=co_pr.ctx) / 2, z3.If(yp > z3.RealVal(5, ctx=co_pr.ctx) / 2, xp * yp, xp + yp), -(xp * yp))),
    )
    f_pr_2br_b = z3.Or(
        z3.And(xp >= 1, xp <= 2, yp >= 1, yp <= 3, xp * xp == 3, z3.If(xp > z3.RealVal(3, ctx=co_pr.ctx) / 2, z3.If(yp > 2, sp == xp * yp, sp == xp + yp), sp == -(xp * yp))),
        z3.And(xp >= 1, xp <= 2, yp >= 1, yp <= 3, xp * xp == 2, z3.If(xp > z3.RealVal(3, ctx=co_pr.ctx) / 2, z3.If(yp > z3.RealVal(5, ctx=co_pr.ctx) / 2, sp == xp * yp, sp == xp + yp), sp == -(xp * yp))),
    )
    assert projections_equal(co_pr, ["s"], f_pr_2br_t, f_pr_2br_b, max_qf_proj_enum=0, timeout_ms=r9_3000) is True

    # 5. Direct _nlqsat_sat quantified/alternating/>16-exp fallback + _has_real_term_ite/_lift_real_term_ites_to_bool
    ctx_n = z3.Context()
    xn, yn = z3.Reals("xn yn", ctx=ctx_n)
    assert _nlqsat_sat(z3.ForAll([xn], z3.Implies(xn * xn == 2, z3.If(xn > 0, xn, -xn) > 0)), ctx_n, r9_3000) is True
    assert _nlqsat_sat(z3.Not(z3.ForAll([xn], z3.If(xn > 0, xn, -xn) > 0)), ctx_n, r9_3000) is True
    sum6 = sum(z3.If(xn > i, z3.RealVal(1, ctx=ctx_n), z3.RealVal(0, ctx=ctx_n)) for i in range(6))
    assert _nlqsat_sat(z3.ForAll([xn], z3.Implies(xn > 10, sum6 == 6)), ctx_n, r9_3000) is True
    assert _nlqsat_sat(z3.ForAll([xn], (xn > 10) == (sum6 == 6)), ctx_n, r9_3000) is False
    assert _nlqsat_sat(z3.ForAll([xn], z3.Exists([yn], z3.If(xn >= 0, yn * yn == xn, yn * yn == -xn))), ctx_n, r9_3000) is True
    assert _nlqsat_sat(z3.ForAll([xn], z3.Exists([yn], z3.If(xn >= 0, yn * yn == -1, yn * yn == -xn))), ctx_n, r9_3000) is False

    # 6. Expired-deadline & tiny timeout_ms prompt-abort checks
    expired_dl = time.perf_counter() - 0.001
    sample_ite = z3.And(xn > 0, yn == z3.If(xn > 1, xn, -xn))
    assert _has_real_term_ite(sample_ite) is True
    assert _has_real_term_ite(_lift_real_term_ites_to_bool(sample_ite, ctx_n)) is False
    for helper_fn in (
        lambda: _has_real_term_ite(sample_ite, deadline=expired_dl),
        lambda: _lift_real_term_ites_to_bool(sample_ite, ctx_n, deadline=expired_dl),
        lambda: _elim_real_term_ites_for_nlqsat(sample_ite, ctx_n, deadline=expired_dl),
        lambda: _nlqsat_sat(z3.Exists([xn, yn], sample_ite), ctx_n, 1000, deadline=expired_dl),
    ):
        with pytest.raises(TimeoutError):
            helper_fn()

    repro_org_t = _build_repro_org(True)
    for tiny_ms in (1, 2, 20):
        t_tiny = time.perf_counter()
        with pytest.raises(TimeoutError):
            projections_equal(co_term, ["k", "s"], co_term.sol_formula("1", "b0"), co_term.sol_formula("eb", "b0"), timeout_ms=tiny_ms)
        assert (time.perf_counter() - t_tiny) * 1000.0 < 300.0 * scale

        co_term_uncached = CompiledOrg(repro_org_t)
        t_tiny_dr = time.perf_counter()
        with pytest.raises(TimeoutError):
            derive_roles(co_term_uncached, pairs_repro, timeout_ms=tiny_ms)
        assert (time.perf_counter() - t_tiny_dr) * 1000.0 < 300.0 * scale

    # 7. roles-R5 0.75 * eff_timeout vs 0.81 * eff_timeout z3.unknown fault injection
    orig_perf_r9 = roles_mod.time.perf_counter
    orig_check_r9 = z3.Solver.check
    r9_base = orig_perf_r9()
    r9_dt = {"dt": 0.0}
    r9_calls = {"n": 0}
    r9_budget = 2000

    def _r9_perf() -> float:
        return r9_base + r9_dt["dt"]

    def _make_r9_check(target_frac: float) -> Any:
        def _fake_check(self: Any, *args: Any, **kwargs: Any) -> Any:
            r9_calls["n"] += 1
            if r9_calls["n"] == 1:
                r9_dt["dt"] = target_frac * (r9_budget / 1000.0)
                return z3.unknown
            return orig_check_r9(self, *args, **kwargs)

        return _fake_check

    r9_q1 = z3.And(xp * xp == 2, sp == xp)
    r9_q2 = z3.And(xp * xp == 2, sp == z3.If(xp > 0, xp, xp))
    with monkeypatch.context() as mp:
        mp.setattr(roles_mod.time, "perf_counter", _r9_perf)
        r9_dt["dt"] = 0.0
        r9_calls["n"] = 0
        mp.setattr(z3.Solver, "check", _make_r9_check(0.75))
        assert projections_equal(co_pr, ["s"], r9_q1, r9_q2, max_qf_proj_enum=0, timeout_ms=r9_budget) is True

        r9_dt["dt"] = 0.0
        r9_calls["n"] = 0
        mp.setattr(z3.Solver, "check", _make_r9_check(0.81))
        with pytest.raises(TimeoutError):
            projections_equal(co_pr, ["s"], r9_q1, r9_q2, max_qf_proj_enum=0, timeout_ms=r9_budget)


# ---------------------------------------------------------------------------
# 9. Iteration-10 Regressions: elim-term-ite k!N Skolem Identity & Alternating nlqsat
# ---------------------------------------------------------------------------


def test_r10_elim_term_ite_skolem_collision_and_nlqsat_alternating() -> None:
    """Verify AST-ID symbol tracking against Z3_mk_int_symbol k!N collisions and alternating-quantifier _nlqsat_sat."""
    scale = get_sla_scale()
    r10_3000 = max(3000, int(round(3000 * scale)))
    r10_5000 = max(5000, int(round(5000 * scale)))
    r_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)

    # 1. Repro A: mixed Real+Discrete with port literally named 'k!1'
    co_a = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="d", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                PortDecl(port_id="k!1", sort=r_any),
                PortDecl(port_id="x", sort=r_any),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="c", footprint=["d", "k!1", "x", "s"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    dv_a, k1v_a, xv_a, sv_a = (co_a.port_vars[p][0] for p in ("d", "k!1", "x", "s"))
    s8_a = sum(
        z3.If(xv_a > z3.RealVal(i, ctx=co_a.ctx), z3.RealVal(1, ctx=co_a.ctx), z3.RealVal(0, ctx=co_a.ctx))
        for i in range(8)
    )
    p_a1 = z3.And(dv_a == 0, k1v_a == 5, z3.Or(z3.And(xv_a > 0, xv_a * xv_a == 121), xv_a == 5, xv_a == 2), sv_a == s8_a)
    p_a2 = z3.And(dv_a == 0, k1v_a == 5, z3.Or(sv_a == 8, sv_a == 5, sv_a == 2))
    assert projections_equal(co_a, ["s"], p_a1, p_a2, timeout_ms=r10_3000) is True
    assert projections_equal(co_a, ["k!1", "s"], p_a1, p_a2, timeout_ms=r10_3000) is True
    assert (
        projections_equal(
            co_a,
            ["k!1", "s"],
            p_a1,
            z3.And(dv_a == 0, k1v_a == 6, z3.Or(sv_a == 8, sv_a == 5, sv_a == 2)),
            timeout_ms=r10_3000,
        )
        is False
    )

    # 2. Repro B: Pure-Real with unconstrained port 'k!7' in projection
    co_b = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="k!7", sort=r_any),
                PortDecl(port_id="x", sort=r_any),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="c", footprint=["k!7", "x", "s"])],
            [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    k7v_b, xb, sb = (co_b.port_vars[p][0] for p in ("k!7", "x", "s"))
    s8_b = sum(
        z3.If(xb > z3.RealVal(i, ctx=co_b.ctx), z3.RealVal(1, ctx=co_b.ctx), z3.RealVal(0, ctx=co_b.ctx))
        for i in range(8)
    )
    assert projections_equal(co_b, ["k!7", "s"], z3.And(xb > 0, xb * xb == 121, sb == s8_b), sb == 8, timeout_ms=r10_3000) is True
    assert (
        projections_equal(
            co_b,
            ["k!7", "s"],
            z3.And(xb > 0, xb * xb == 121, sb == s8_b),
            z3.And(k7v_b == 1, sb == 8),
            timeout_ms=r10_3000,
        )
        is False
    )

    # 3. Repro C: Pure CFS-IR validate_static_and_algebra + derive_roles with disconnected port 'k!21'
    b_disc = ExprBuilder()
    b_disc.eq(b_disc.var("bd1"), b_disc.eq(b_disc.var("d"), b_disc.int_const(1)))
    b_law = ExprBuilder()
    s8_expr = b_law.real_const(0, 1)
    for i in range(8):
        cond = b_law.gt(b_law.var("x"), b_law.real_const(i, 1))
        s8_expr = b_law.add(s8_expr, b_law.ite(cond, b_law.real_const(1, 1), b_law.real_const(0, 1)))
    law_dag = b_law.build(
        b_law.and_(
            b_law.or_(
                b_law.and_(
                    b_law.gt(b_law.var("x"), b_law.real_const(0, 1)),
                    b_law.eq(b_law.mul(b_law.var("x"), b_law.var("x")), b_law.real_const(121, 1)),
                ),
                b_law.eq(b_law.var("x"), b_law.real_const(5, 1)),
                b_law.eq(b_law.var("x"), b_law.real_const(2, 1)),
            ),
            b_law.ite(
                b_law.var("bd1"),
                b_law.eq(b_law.var("s"), s8_expr),
                b_law.or_(
                    b_law.and_(b_law.eq(b_law.var("x"), b_law.real_const(11, 1)), b_law.eq(b_law.var("s"), b_law.real_const(8, 1))),
                    b_law.and_(b_law.eq(b_law.var("x"), b_law.real_const(5, 1)), b_law.eq(b_law.var("s"), b_law.real_const(5, 1))),
                    b_law.and_(b_law.eq(b_law.var("x"), b_law.real_const(2, 1)), b_law.eq(b_law.var("s"), b_law.real_const(2, 1))),
                ),
            ),
        )
    )
    co_c = validate_static_and_algebra(
        OrganizationIR(
            org_id="r10_repro_c",
            ports=[
                PortDecl(port_id="d", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                PortDecl(port_id="bd1", sort=BoolSort(kind="bool")),
                PortDecl(port_id="x", sort=r_any),
                PortDecl(port_id="s", sort=r_any),
                PortDecl(port_id="k!21", sort=r_any),
            ],
            components=[
                CompDecl(comp_id="cd", footprint=["d"]),
                CompDecl(comp_id="cbd", footprint=["d", "bd1"]),
                CompDecl(comp_id="cs", footprint=["bd1", "x", "s"]),
                CompDecl(comp_id="ck", footprint=["k!21"]),
            ],
            boundaries=["b0"],
            identity_edit="1",
            edits=[
                EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(edit_id="set_d1", repl=["cd"], edit_tag=EditPortSetTag(kind="port_set", port_id="d", assigned_comp_id="cd", target_values=[int_val(1)])),
                EditDecl(edit_id="set_s0", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[real_val(0, 1)])),
            ],
            compose_table=[],
            relations=[
                RelationEntry(comp_id="cd", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                RelationEntry(comp_id="cbd", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_disc.build())),
                RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=law_dag)),
                RelationEntry(comp_id="ck", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("k!21", real_val(5, 1)))),
                RelationEntry(comp_id="cd", edit_id="set_d1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("d", 1))),
                RelationEntry(comp_id="cs", edit_id="set_s0", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_const_dag("s", real_val(0, 1)))),
            ],
        ),
        timeout_ms=r10_3000,
    )
    pairs_c = [("1", "b0"), ("set_d1", "b0"), ("set_s0", "b0")]
    assert derive_roles(co_c, pairs_c, timeout_ms=r10_5000).downstream == []
    assert derive_roles(co_c, pairs_c, masking_mode_override="slice", timeout_ms=r10_5000).downstream == []

    # 4. Individual & simultaneous collision ports: '__ite_fb_0', 'k!0', 'k!1', 'k!7', 'k!21'
    collision_names = ("__ite_fb_0", "k!0", "k!1", "k!7", "k!21")
    for pname in collision_names:
        co_col = CompiledOrg(
            _simple_org(
                [
                    PortDecl(port_id="d", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                    PortDecl(port_id=pname, sort=r_any),
                    PortDecl(port_id="x", sort=r_any),
                    PortDecl(port_id="s", sort=r_any),
                ],
                [CompDecl(comp_id="c", footprint=["d", pname, "x", "s"])],
                [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
            )
        )
        dc, pc, xc, sc = (co_col.port_vars[p][0] for p in ("d", pname, "x", "s"))
        s8_c = sum(
            z3.If(xc > z3.RealVal(i, ctx=co_col.ctx), z3.RealVal(1, ctx=co_col.ctx), z3.RealVal(0, ctx=co_col.ctx))
            for i in range(8)
        )
        fc1 = z3.And(dc == 0, pc == 9, z3.Or(z3.And(xc > 0, xc * xc == 121), xc == 5, xc == 2), sc == s8_c)
        fc2 = z3.And(dc == 0, pc == 9, z3.Or(sc == 8, sc == 5, sc == 2))
        assert projections_equal(co_col, ["s"], fc1, fc2, timeout_ms=r10_3000) is True
        assert projections_equal(co_col, [pname, "s"], fc1, fc2, timeout_ms=r10_3000) is True
        assert (
            projections_equal(
                co_col,
                [pname, "s"],
                z3.And(dc == 0, z3.Or(z3.And(xc > 0, xc * xc == 121), xc == 5), sc == s8_c),
                z3.And(dc == 0, z3.Or(sc == 8, sc == 5)),
                timeout_ms=r10_3000,
            )
            is True
        )
        assert (
            projections_equal(
                co_col,
                [pname, "s"],
                fc1,
                z3.And(dc == 0, pc == 8, z3.Or(sc == 8, sc == 5, sc == 2)),
                timeout_ms=r10_3000,
            )
            is False
        )

    co_multi = CompiledOrg(
        _simple_org(
            [
                PortDecl(port_id="d", sort=IntRangeSort(kind="int_range", lo=0, hi=1)),
                *(PortDecl(port_id=p, sort=r_any) for p in collision_names),
                PortDecl(port_id="x", sort=r_any),
                PortDecl(port_id="s", sort=r_any),
            ],
            [CompDecl(comp_id="cm", footprint=["d", *collision_names, "x", "s"])],
            [RelationEntry(comp_id="cm", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
        )
    )
    dm, xm, sm = co_multi.port_vars["d"][0], co_multi.port_vars["x"][0], co_multi.port_vars["s"][0]
    s8_m = sum(
        z3.If(xm > z3.RealVal(i, ctx=co_multi.ctx), z3.RealVal(1, ctx=co_multi.ctx), z3.RealVal(0, ctx=co_multi.ctx))
        for i in range(8)
    )
    k_eqs = [co_multi.port_vars[p][0] == idx + 1 for idx, p in enumerate(collision_names)]
    fm1 = z3.And(dm == 0, *k_eqs, z3.Or(z3.And(xm > 0, xm * xm == 121), xm == 5), sm == s8_m)
    fm2 = z3.And(dm == 0, *k_eqs, z3.Or(sm == 8, sm == 5))
    assert projections_equal(co_multi, ["s"], fm1, fm2, timeout_ms=r10_3000) is True
    assert projections_equal(co_multi, [*collision_names, "s"], fm1, fm2, timeout_ms=r10_3000) is True

    # 5. Direct _collect_z3_zero_arity_consts + _elim_real_term_ites_qf_fallback checks
    ctx_fb = z3.Context()
    xfb, sfb = z3.Reals("xfb sfb", ctx=ctx_fb)
    k0_str = z3.Real("k!0", ctx=ctx_fb)
    ifb0_str = z3.Real("__ite_fb_0", ctx=ctx_fb)
    g_k0 = z3.Goal(ctx=ctx_fb)
    g_k0.add(sfb == z3.If(xfb > 0, xfb, -xfb))
    res_k0 = z3.Tactic("elim-term-ite", ctx=ctx_fb)(g_k0)
    k0_int = next(
        v
        for v in _collect_z3_zero_arity_consts(
            z3.And([c for sg in res_k0 for c in sg])
        ).values()
        if v.decl().name() == "k!0"
    )
    both_consts = _collect_z3_zero_arity_consts(z3.And(k0_str == 1, k0_int == 2, ifb0_str == 3))
    assert k0_str.get_id() in both_consts and k0_int.get_id() in both_consts and ifb0_str.get_id() in both_consts
    assert k0_str.get_id() != k0_int.get_id()
    ctx_fb2 = z3.Context()
    xfb2, sfb2 = z3.Reals("xfb2 sfb2", ctx=ctx_fb2)
    k0_str2 = z3.Real("k!0", ctx=ctx_fb2)
    s8_fb = sum(
        z3.If(xfb2 > z3.RealVal(i, ctx=ctx_fb2), z3.RealVal(1, ctx=ctx_fb2), z3.RealVal(0, ctx=ctx_fb2))
        for i in range(8)
    )
    out_fb, vars_fb = _elim_real_term_ites_qf_fallback(
        z3.And(k0_str2 == 5, xfb2 > 0, xfb2 * xfb2 == 121, sfb2 == s8_fb),
        ctx_fb2,
        lambda: r10_3000,
        avoid_names={"__ite_fb_0", "k!0", "k!1", "k!7"},
    )
    assert len(vars_fb) == 8
    out_fb_consts = _collect_z3_zero_arity_consts(out_fb)
    assert k0_str2.get_id() in out_fb_consts
    assert all(not v.decl().name().startswith("k!") for v in vars_fb)
    assert all(v.decl().name() != "__ite_fb_0" for v in vars_fb)

    # 6. Alternating ForAll([x], Exists([y], ...)) _nlqsat_sat cases (Reviewer 2 §5 Finding 1)
    ctx_n = z3.Context()
    xn, yn = z3.Reals("xn yn", ctx=ctx_n)
    assert _nlqsat_sat(z3.ForAll([xn], z3.Exists([yn], yn == z3.If(xn >= 0, z3.If(xn > 1, xn, 2 * xn), -xn))), ctx_n, r10_3000) is True
    assert _nlqsat_sat(z3.ForAll([xn], z3.Exists([yn], z3.If(xn >= 0, z3.If(xn > 1, yn == xn, yn == 2 * xn), yn == -xn))), ctx_n, r10_3000) is True
    assert _nlqsat_sat(z3.ForAll([xn], z3.Exists([yn], yn == xn * xn + z3.If(xn > 0, xn, -xn))), ctx_n, r10_3000) is True
    assert _nlqsat_sat(z3.ForAll([xn], z3.Exists([yn], yn == xn / 2)), ctx_n, r10_3000) is True
    assert _nlqsat_sat(z3.ForAll([xn], z3.Exists([yn], yn * yn == xn)), ctx_n, r10_3000) is False
    assert _nlqsat_sat(z3.ForAll([xn], z3.Exists([yn], z3.If(xn >= 0, z3.If(xn > 1, yn * yn == -1, yn == 2 * xn), yn == -xn))), ctx_n, r10_3000) is False
