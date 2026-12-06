"""Unit and Hypothesis property tests for CFS-IR v1.0, Z3 compiler, and algebra checks."""

from __future__ import annotations

from collections.abc import Callable
import json

from hypothesis import HealthCheck, given, settings, strategies as st
from pydantic import ValidationError
import pytest
import z3

from fable_harness.ir import (
    AnchorMapEntry,
    ArgumentStandingEntry,
    AssociativityError,
    BoolSort,
    BoundaryBaselineClosureError,
    BoundaryMapEntry,
    CausalEdge,
    CFSIRError,
    ClaimLiteral,
    CompDecl,
    ComposeEntry,
    ConstructionWitness,
    ContrastClass,
    DeclaredIndices,
    DefineOrganizationInput,
    DeploymentRecord,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditPortSetTag,
    EditRelationReplaceTag,
    EditReportingTag,
    EmptyDomainError,
    EnumSort,
    ExposureDefect,
    ExprBinOp,
    ExprBuilder,
    ExprConst,
    ExprDAG,
    ExprFiniteForAll,
    ExprIte,
    ExprTupleProj,
    ExprUnOp,
    ExprVar,
    ExtRel,
    FiniteSetSort,
    FootprintViolationError,
    FragmentViolationError,
    FullRel,
    GradedStandardFS,
    GroundBitSet,
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundReal,
    GroundTuple,
    HistoryRecord,
    InductionThetaRecord,
    IntRangeSort,
    IntSort,
    OrganizationIR,
    PairWeight,
    PortDecl,
    PortMapEntry,
    PortSetCylinderError,
    PostFailureNarrowingError,
    PremiseStatusEntry,
    RealSort,
    ReasonUseRecord,
    RelationEntry,
    ReportingEditInvarianceError,
    ScalarPortSort,
    ScopeAndNormalLedger,
    ScopeExclusion,
    ScopeLedgerEntry,
    SelectionThetaRecord,
    SMTRel,
    SymFiniteRel,
    ThetaInterface,
    TopologicalCycleError,
    TrajectoryBoundT2,
    TransportIR,
    TupleSort,
    bitset_val,
    bool_val,
    classify_ledger_transition,
    compute_ir_handle,
    enum_val,
    eq_const_dag,
    eq_real_dag,
    evaluate_fs_standard,
    evaluate_provenance,
    int_val,
    real_val,
    tuple_val,
    validate_ground_val_against_sort,
)
from fable_harness.ir.organization import AlgebraicReparamDecl
from fable_harness.kernel import (
    CompiledOrg,
    check_boundary_baseline_closure,
    check_exposure_completeness,
    derive_roles,
    validate_and_echo_organization,
    validate_static_and_algebra,
)


def _simple_single_comp_org(
    ports: list[PortDecl],
    comp_id: str,
    footprint: list[str],
    spec: SymFiniteRel | SMTRel | ExtRel | FullRel,
) -> OrganizationIR:
    return OrganizationIR(
        org_id="test_org",
        ports=ports,
        components=[CompDecl(comp_id=comp_id, footprint=footprint)],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[RelationEntry(comp_id=comp_id, edit_id="1", boundary_id="b0", spec=spec)],
    )


# ---------------------------------------------------------------------------
# 1. All 7 PortSort variants, GroundVal validation, TupleSort, EnumSort
# ---------------------------------------------------------------------------


def test_all_seven_portsorts_ground_vals_and_tuple_flattening() -> None:
    """Cover all 7 PortSort variants, GroundVal validation, and TupleSort {pid}__f{i} flattening."""
    bool_s = BoolSort(kind="bool")
    enum_s = EnumSort(kind="enum", symbols=["red", "green", "blue"])
    int_r_s = IntRangeSort(kind="int_range", lo=1, hi=5)
    fset_s = FiniteSetSort(kind="finite_set", universe_size=4)
    int_s = IntSort(kind="int", lower_bound=-10, upper_bound=10)
    real_s = RealSort(kind="real", nonnegative=False, strictly_positive=True)
    tup_s = TupleSort(
        kind="tuple",
        field_sorts=[ScalarPortSort(sort=bool_s), ScalarPortSort(sort=int_r_s), ScalarPortSort(sort=enum_s)],
    )

    # Valid GroundVal checks
    validate_ground_val_against_sort(bool_val(True), bool_s, "p_bool")
    validate_ground_val_against_sort(enum_val("green"), enum_s, "p_enum")
    validate_ground_val_against_sort(int_val(3), int_r_s, "p_range")
    validate_ground_val_against_sort(bitset_val(0, 3), fset_s, "p_set")
    validate_ground_val_against_sort(int_val(-5), int_s, "p_int")
    validate_ground_val_against_sort(real_val(3, 4), real_s, "p_real")
    validate_ground_val_against_sort(
        tuple_val(bool_val(False), int_val(2), enum_val("red")),
        tup_s,
        "p_tup",
    )

    # Mismatch checks
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(int_val(1), bool_s, "p_bool")
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(enum_val("purple"), enum_s, "p_enum")
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(int_val(6), int_r_s, "p_range")
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(bitset_val(4), fset_s, "p_set")
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(int_val(11), int_s, "p_int")
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(real_val(0, 1), real_s, "p_real")
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(real_val(-1, 2), RealSort(kind="real", nonnegative=True, strictly_positive=False), "p_nn")
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(tuple_val(bool_val(True), int_val(2)), tup_s, "p_tup")
    with pytest.raises(FragmentViolationError):
        validate_ground_val_against_sort(
            tuple_val(bool_val(True), int_val(9), enum_val("red")),
            tup_s,
            "p_tup",
        )

    # Compile organization containing all 7 PortSorts and verify TupleSort flattening + decoding
    b_tup = ExprBuilder()
    t_var = b_tup.var("p_tup")
    c_b = b_tup.eq(b_tup.tuple_proj(t_var, 0), b_tup.bool_const(True))
    c_i = b_tup.eq(b_tup.tuple_proj(t_var, 1), b_tup.int_const(4))
    c_e = b_tup.eq(b_tup.tuple_proj(t_var, 2), b_tup.enum_const("blue"))
    b_tup.and_(c_b, c_i, c_e)

    b_set = ExprBuilder()
    b_set.eq(b_set.var("p_set"), b_set.const(bitset_val(1, 2)))

    b_real = ExprBuilder()
    b_real.eq(b_real.var("p_real"), b_real.real_const(5, 2))

    org = OrganizationIR(
        org_id="all_sorts",
        ports=[
            PortDecl(port_id="p_bool", sort=bool_s),
            PortDecl(port_id="p_enum", sort=enum_s),
            PortDecl(port_id="p_range", sort=int_r_s),
            PortDecl(port_id="p_set", sort=fset_s),
            PortDecl(port_id="p_int", sort=int_s),
            PortDecl(port_id="p_real", sort=real_s),
            PortDecl(port_id="p_tup", sort=tup_s),
        ],
        components=[
            CompDecl(comp_id="c_tup", footprint=["p_tup"]),
            CompDecl(comp_id="c_set", footprint=["p_set"]),
            CompDecl(comp_id="c_real", footprint=["p_real"]),
            CompDecl(comp_id="c_other", footprint=["p_bool", "p_enum", "p_range", "p_int"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="c_tup", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_tup.build())),
            RelationEntry(comp_id="c_set", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_set.build())),
            RelationEntry(comp_id="c_real", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_real.build())),
            RelationEntry(comp_id="c_other", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    co = validate_static_and_algebra(org)
    assert [v.decl().name() for v in co.port_vars["p_tup"]] == ["p_tup__f0", "p_tup__f1", "p_tup__f2"]

    s = z3.Solver(ctx=co.ctx)
    s.add(co.sol_formula("1", "b0"))
    assert s.check() == z3.sat
    m = s.model()
    assert co.decode_port_val(m, "p_tup") == tuple_val(bool_val(True), int_val(4), enum_val("blue"))
    assert co.decode_port_val(m, "p_set") == bitset_val(1, 2)
    assert co.decode_port_val(m, "p_real") == real_val(5, 2)


def test_enum_sort_shared_vs_distinct_comparison_rules() -> None:
    """Identical EnumSort symbol lists share one Z3 sort; distinct symbol lists reject eq."""
    ports_shared = [
        PortDecl(port_id="e1", sort=EnumSort(kind="enum", symbols=["a", "b"])),
        PortDecl(port_id="e2", sort=EnumSort(kind="enum", symbols=["a", "b"])),
    ]
    b_eq = ExprBuilder()
    b_eq.eq(b_eq.var("e1"), b_eq.var("e2"))
    org_shared = _simple_single_comp_org(
        ports_shared,
        "c_eq",
        ["e1", "e2"],
        SymFiniteRel(kind="sym_finite_rel", expr=b_eq.build()),
    )
    co_shared = validate_static_and_algebra(org_shared)
    s = z3.Solver(ctx=co_shared.ctx)
    s.add(co_shared.sol_formula("1", "b0"))
    s.add(co_shared.eq_port_val("e1", enum_val("b")))
    assert s.check() == z3.sat
    assert co_shared.decode_port_val(s.model(), "e2") == enum_val("b")

    # Distinct symbol lists cannot be compared for equality
    ports_distinct = [
        PortDecl(port_id="e1", sort=EnumSort(kind="enum", symbols=["a", "b"])),
        PortDecl(port_id="e2", sort=EnumSort(kind="enum", symbols=["x", "y"])),
    ]
    org_distinct = _simple_single_comp_org(
        ports_distinct,
        "c_eq",
        ["e1", "e2"],
        SymFiniteRel(kind="sym_finite_rel", expr=b_eq.build()),
    )
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(org_distinct)


# ---------------------------------------------------------------------------
# 2. All Error Classes
# ---------------------------------------------------------------------------


def _assert_pydantic_error(exc_cls: type[CFSIRError], fn: Callable[[], object]) -> None:
    """Assert fn() raises exc_cls directly or wrapped inside Pydantic ValidationError."""
    with pytest.raises((exc_cls, ValidationError)) as exc_info:
        fn()
    err = exc_info.value
    if isinstance(err, ValidationError):
        inner = [entry.get("ctx", {}).get("error") for entry in err.errors()]
        assert any(isinstance(e, exc_cls) for e in inner), (
            f"Expected wrapped {exc_cls.__name__}, got {err!r}"
        )


def test_topological_cycle_errors() -> None:
    """Cover TopologicalCycleError: forward ref, OOB root, body_nodes cycle, span > 64."""
    _assert_pydantic_error(
        TopologicalCycleError,
        lambda: ExprDAG(
            nodes=[
                ExprUnOp(kind="unop", op="not", arg=1),
                ExprVar(kind="var", port_id="x"),
            ],
            root_idx=0,
        ),
    )

    _assert_pydantic_error(
        TopologicalCycleError,
        lambda: ExprDAG(nodes=[ExprVar(kind="var", port_id="x")], root_idx=1),
    )

    _assert_pydantic_error(
        TopologicalCycleError,
        lambda: ExprFiniteForAll(
            kind="finite_forall",
            bound_var="i",
            lo=0,
            hi=3,
            body_nodes=[
                ExprBinOp(kind="binop", op="eq", left=0, right=1),
                ExprVar(kind="var", port_id="i"),
            ],
            body_root=0,
        ),
    )

    _assert_pydantic_error(
        TopologicalCycleError,
        lambda: ExprFiniteForAll(
            kind="finite_forall",
            bound_var="i",
            lo=0,
            hi=64,  # span = 65 > 64
            body_nodes=[ExprConst(kind="const", val=bool_val(True))],
            body_root=0,
        ),
    )

    # Also verify raw TopologicalCycleError raised by Z3 compiler when bypassing Pydantic
    bad_dag = ExprDAG.model_construct(
        nodes=[
            ExprUnOp(kind="unop", op="not", arg=1),
            ExprVar(kind="var", port_id="x"),
        ],
        root_idx=0,
    )
    bad_org = _simple_single_comp_org(
        [PortDecl(port_id="x", sort=BoolSort(kind="bool"))],
        "cx",
        ["x"],
        SymFiniteRel.model_construct(kind="sym_finite_rel", expr=bad_dag),
    )
    with pytest.raises(TopologicalCycleError):
        validate_static_and_algebra(bad_org)


def test_empty_domain_errors() -> None:
    """Cover EmptyDomainError statically and via Z3 solver check."""
    _assert_pydantic_error(
        EmptyDomainError,
        lambda: IntRangeSort(kind="int_range", lo=5, hi=2),
    )

    _assert_pydantic_error(
        EmptyDomainError,
        lambda: IntSort(kind="int", lower_bound=4, upper_bound=3),
    )

    bad_range = IntRangeSort.model_construct(kind="int_range", lo=5, hi=2)
    bad_port = PortDecl.model_construct(port_id="x", sort=bad_range)
    bad_org = OrganizationIR.model_construct(
        org_id="bad_dom",
        ports=[bad_port],
        components=[CompDecl(comp_id="cx", footprint=["x"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    with pytest.raises(EmptyDomainError):
        validate_static_and_algebra(bad_org)


def test_footprint_violation_errors() -> None:
    """Cover FootprintViolationError for unbound port outside footprint and bound_var collision."""
    ports = [
        PortDecl(port_id="x", sort=IntRangeSort(kind="int_range", lo=0, hi=3)),
        PortDecl(port_id="y", sort=IntRangeSort(kind="int_range", lo=0, hi=3)),
    ]
    # Component cx has footprint ["x"] but expression reads "y"
    org_unbound = _simple_single_comp_org(
        ports,
        "cx",
        ["x"],
        SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("y", 1)),
    )
    with pytest.raises(FootprintViolationError):
        validate_static_and_algebra(org_unbound)

    # Bound var name collides with declared port "y"
    b = ExprBuilder()
    b.finite_forall("y", 0, 2, lambda sb: sb.eq(sb.var("x"), sb.var("y")))
    org_collision = _simple_single_comp_org(
        ports,
        "cx",
        ["x"],
        SymFiniteRel(kind="sym_finite_rel", expr=b.build()),
    )
    with pytest.raises(FootprintViolationError):
        validate_static_and_algebra(org_collision)

    # PortMapEntry referencing port outside source_ports
    _assert_pydantic_error(
        FootprintViolationError,
        lambda: PortMapEntry(
            target_port="w",
            source_ports=["x"],
            value_map=None,
            expr_map=eq_const_dag("y", 1),
        ),
    )


def test_fragment_violation_errors() -> None:
    """Cover FragmentViolationError across QF_LIA, QF_LRA, QF_NRA, SymFiniteRel, and reparams."""
    real_ports = [
        PortDecl(port_id="r1", sort=RealSort(kind="real", nonnegative=False, strictly_positive=False)),
        PortDecl(port_id="r2", sort=RealSort(kind="real", nonnegative=False, strictly_positive=False)),
    ]
    int_ports = [
        PortDecl(port_id="i1", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
        PortDecl(port_id="i2", sort=IntSort(kind="int", lower_bound=0, upper_bound=None)),
    ]

    # Real in QF_LIA
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(
            _simple_single_comp_org(
                real_ports,
                "c",
                ["r1"],
                SMTRel(kind="smt_rel", fragment="QF_LIA", expr=eq_real_dag("r1", 1)),
            )
        )

    # Non-linear mul in QF_LIA
    b_nl_int = ExprBuilder()
    b_nl_int.eq(b_nl_int.mul(b_nl_int.var("i1"), b_nl_int.var("i2")), b_nl_int.int_const(4))
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(
            _simple_single_comp_org(
                int_ports,
                "c",
                ["i1", "i2"],
                SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_nl_int.build()),
            )
        )

    # Non-linear mul in QF_LRA
    b_nl_real = ExprBuilder()
    b_nl_real.eq(b_nl_real.mul(b_nl_real.var("r1"), b_nl_real.var("r2")), b_nl_real.real_const(4))
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(
            _simple_single_comp_org(
                real_ports,
                "c",
                ["r1", "r2"],
                SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_nl_real.build()),
            )
        )

    # mod in QF_LRA and QF_NRA
    b_mod_real = ExprBuilder()
    b_mod_real.eq(b_mod_real.mod(b_mod_real.var("r1"), b_mod_real.real_const(3)), b_mod_real.real_const(1))
    for frag in ("QF_LRA", "QF_NRA"):
        with pytest.raises(FragmentViolationError):
            validate_static_and_algebra(
                _simple_single_comp_org(
                    real_ports,
                    "c",
                    ["r1"],
                    SMTRel(kind="smt_rel", fragment=frag, expr=b_mod_real.build()),
                )
            )

    # Zero and variable mod divisor in QF_LIA
    b_mod_zero = ExprBuilder()
    b_mod_zero.eq(b_mod_zero.mod(b_mod_zero.var("i1"), b_mod_zero.int_const(0)), b_mod_zero.int_const(0))
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(
            _simple_single_comp_org(
                int_ports,
                "c",
                ["i1"],
                SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_mod_zero.build()),
            )
        )

    b_mod_var = ExprBuilder()
    b_mod_var.eq(b_mod_var.mod(b_mod_var.var("i1"), b_mod_var.var("i2")), b_mod_var.int_const(1))
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(
            _simple_single_comp_org(
                int_ports,
                "c",
                ["i1", "i2"],
                SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_mod_var.build()),
            )
        )

    # Unbounded IntSort / RealSort in SymFiniteRel
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(
            _simple_single_comp_org(
                int_ports,
                "c",
                ["i1"],
                SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("i1", 1)),
            )
        )
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(
            _simple_single_comp_org(
                real_ports,
                "c",
                ["r1"],
                SymFiniteRel(kind="sym_finite_rel", expr=eq_real_dag("r1", 1)),
            )
        )

    # Unknown auxiliary_port_id in AlgebraicReparamDecl
    valid_org = _simple_single_comp_org(
        real_ports[:1],
        "c",
        ["r1"],
        SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_real_dag("r1", 1)),
    )
    with pytest.raises(FragmentViolationError):
        validate_static_and_algebra(
            valid_org,
            reparameterizations=[
                AlgebraicReparamDecl(
                    orig_expr_desc="desc",
                    auxiliary_port_id="missing_port",
                    monotonic_domain_guard="guard",
                    isomorphism_rationale="rationale",
                )
            ],
        )


def test_associativity_error() -> None:
    """Cover AssociativityError for non-empty repl on identity and partial A^3 counterexample."""
    ports = [PortDecl(port_id="x", sort=BoolSort(kind="bool"))]
    comps = [CompDecl(comp_id="cx", footprint=["x"])]

    # Non-empty repl on identity edit via model_construct
    bad_id_org = OrganizationIR.model_construct(
        org_id="bad_id",
        ports=ports,
        components=comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=["cx"], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    with pytest.raises(AssociativityError):
        validate_static_and_algebra(bad_id_org)

    # Partial associativity counterexample in A^3: (a o a) o a = b != a o (a o a) = a
    org_bad_assoc = OrganizationIR(
        org_id="bad_assoc",
        ports=ports,
        components=comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="a", repl=["cx"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="b", repl=["cx"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="ab", repl=["cx"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[
            ComposeEntry(second_edit="a", first_edit="a", result_edit="ab"),
            ComposeEntry(second_edit="ab", first_edit="a", result_edit="a"),
            ComposeEntry(second_edit="a", first_edit="ab", result_edit="b"),
        ],
        relations=[RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    with pytest.raises(AssociativityError):
        validate_static_and_algebra(org_bad_assoc)


def test_port_set_cylinder_error() -> None:
    """Cover PortSetCylinderError when EditPortSetTag conjoins extra constraint on another port."""
    ports = [
        PortDecl(port_id="x", sort=BoolSort(kind="bool")),
        PortDecl(port_id="y", sort=BoolSort(kind="bool")),
    ]
    b_non_cyl = ExprBuilder()
    b_non_cyl.and_(
        b_non_cyl.eq(b_non_cyl.var("x"), b_non_cyl.bool_const(True)),
        b_non_cyl.eq(b_non_cyl.var("y"), b_non_cyl.bool_const(False)),
    )
    org = OrganizationIR(
        org_id="non_cyl",
        ports=ports,
        components=[CompDecl(comp_id="cxy", footprint=["x", "y"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_x",
                repl=["cxy"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="x",
                    assigned_comp_id="cxy",
                    target_values=[bool_val(True)],
                ),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cxy", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="cxy",
                edit_id="set_x",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=b_non_cyl.build()),
            ),
        ],
    )
    with pytest.raises(PortSetCylinderError):
        validate_static_and_algebra(org)


def test_reporting_edit_invariance_error() -> None:
    """Cover ReportingEditInvarianceError when source port changes or reported port stays invariant."""
    ports = [
        PortDecl(port_id="u", sort=IntRangeSort(kind="int_range", lo=0, hi=2)),
        PortDecl(port_id="v", sort=IntRangeSort(kind="int_range", lo=0, hi=2)),
    ]
    # Case 1: reporting edit alters source port u
    b_alter_u = ExprBuilder()
    b_alter_u.and_(
        b_alter_u.eq(b_alter_u.var("u"), b_alter_u.int_const(1)),
        b_alter_u.eq(b_alter_u.var("v"), b_alter_u.int_const(1)),
    )
    org_alter_u = OrganizationIR(
        org_id="rep_alter_u",
        ports=ports,
        components=[
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="crep", footprint=["u", "v"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="rep_bad",
                repl=["crep"],
                edit_tag=EditReportingTag(
                    kind="reporting_edit",
                    reported_port_id="v",
                    source_port_id="u",
                    reporting_comp_id="crep",
                ),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="crep",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(
                    kind="sym_finite_rel",
                    expr=(lambda b: (b.eq(b.var("v"), b.var("u")), b.build())[1])(ExprBuilder()),
                ),
            ),
            RelationEntry(
                comp_id="crep",
                edit_id="rep_bad",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=b_alter_u.build()),
            ),
        ],
    )
    with pytest.raises(ReportingEditInvarianceError):
        validate_static_and_algebra(org_alter_u)

    # Case 2: reporting edit leaves reported port v completely unchanged
    b_same_v = ExprBuilder()
    b_same_v.eq(b_same_v.var("v"), b_same_v.var("u"))
    org_same_v = OrganizationIR(
        org_id="rep_same_v",
        ports=ports,
        components=[
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="crep", footprint=["u", "v"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="rep_noop",
                repl=["crep"],
                edit_tag=EditReportingTag(
                    kind="reporting_edit",
                    reported_port_id="v",
                    source_port_id="u",
                    reporting_comp_id="crep",
                ),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="crep",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=b_same_v.build()),
            ),
            RelationEntry(
                comp_id="crep",
                edit_id="rep_noop",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=b_same_v.build()),
            ),
        ],
    )
    with pytest.raises(ReportingEditInvarianceError):
        validate_static_and_algebra(org_same_v)


def test_boundary_baseline_closure_modes() -> None:
    """Cover BoundaryBaselineClosureError under strengthened_v1 vs warning in strict_baseline."""
    org = OrganizationIR(
        org_id="bbc",
        ports=[PortDecl(port_id="x", sort=BoolSort(kind="bool"))],
        components=[CompDecl(comp_id="cx", footprint=["x"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_x",
                repl=["cx"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="x",
                    assigned_comp_id="cx",
                    target_values=[bool_val(True)],
                ),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("x", False))),
            RelationEntry(comp_id="cx", edit_id="set_x", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("x", True))),
        ],
    )
    co = validate_static_and_algebra(org)
    missing_base_contract = [("set_x", "b0")]

    with pytest.raises(BoundaryBaselineClosureError):
        check_boundary_baseline_closure(co, missing_base_contract, "strengthened_v1")
    with pytest.raises(BoundaryBaselineClosureError):
        derive_roles(co, missing_base_contract, cfs_semantics_mode="strengthened_v1")

    warnings = check_boundary_baseline_closure(co, missing_base_contract, "strict_baseline")
    assert warnings == ["NON_CONTRACT_BASELINE_READ"]
    res_strict = derive_roles(co, missing_base_contract, cfs_semantics_mode="strict_baseline")
    assert "NON_CONTRACT_BASELINE_READ" in res_strict.warnings


def test_exposure_defect_empty_anchor_and_unexposed_source() -> None:
    """Cover ExposureDefect on empty anchor and unexposed source port outside partial-lambda(k)."""
    d_org = OrganizationIR(
        org_id="D",
        ports=[
            PortDecl(port_id="x", sort=BoolSort(kind="bool")),
            PortDecl(port_id="z", sort=BoolSort(kind="bool")),
        ],
        components=[
            CompDecl(comp_id="j1", footprint=["x"]),
            CompDecl(comp_id="j2", footprint=["z"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    e_org = OrganizationIR(
        org_id="E",
        ports=[PortDecl(port_id="y", sort=BoolSort(kind="bool"))],
        components=[CompDecl(comp_id="k1", footprint=["y"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    co_d = CompiledOrg(d_org)
    co_e = CompiledOrg(e_org)

    # Empty anchor lambda(k1) = []
    t_empty = TransportIR(
        transport_id="t_empty",
        src_org_id="D",
        dst_org_id="E",
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k1", target_comps=[])],
        pi=[PortMapEntry(target_port="y", source_ports=["x"], value_map=None, expr_map=(lambda b: (b.var("x"), b.build())[1])(ExprBuilder()))],
    )
    defect_empty = check_exposure_completeness(co_d, co_e, t_empty, ["k1"])
    assert isinstance(defect_empty, ExposureDefect)
    assert defect_empty.model_comp == "k1"

    # Unexposed source port z outside lambda(k1) = ["j1"]
    b_unexp = ExprBuilder()
    b_unexp.and_(b_unexp.var("x"), b_unexp.var("z"))
    t_unexp = TransportIR(
        transport_id="t_unexp",
        src_org_id="D",
        dst_org_id="E",
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k1", target_comps=["j1"])],
        pi=[PortMapEntry(target_port="y", source_ports=["x", "z"], value_map=None, expr_map=b_unexp.build())],
    )
    defect_unexp = check_exposure_completeness(co_d, co_e, t_unexp, ["k1"])
    assert isinstance(defect_unexp, ExposureDefect)
    assert defect_unexp.offending_source_ports == ["z"]
    assert defect_unexp.target_port == "y"


# ---------------------------------------------------------------------------
# 3. Part XIV / Ledger / Provenance / Verdicts
# ---------------------------------------------------------------------------


def test_history_record_cycles_and_selection_reactive_time_index() -> None:
    """Cover HistoryRecord DAG cycle detection and SelectionThetaRecord reactive time_index."""
    valid_h = HistoryRecord(
        history_id="h_ok",
        events=["e0", "e1", "e2"],
        precedes=[
            CausalEdge(before_event="e0", after_event="e1"),
            CausalEdge(before_event="e1", after_event="e2"),
        ],
        active_routes=[],
    )
    assert valid_h.predecessors("e2") == {"e0", "e1"}
    assert valid_h.is_strict_predecessor("e0", "e2") is True
    assert valid_h.is_strict_predecessor("e2", "e0") is False

    _assert_pydantic_error(
        TopologicalCycleError,
        lambda: HistoryRecord(
            history_id="h_cyc",
            events=["e0", "e1", "e2"],
            precedes=[
                CausalEdge(before_event="e0", after_event="e1"),
                CausalEdge(before_event="e1", after_event="e2"),
                CausalEdge(before_event="e2", after_event="e0"),
            ],
            active_routes=[],
        ),
    )

    _assert_pydantic_error(
        CFSIRError,
        lambda: SelectionThetaRecord(
            transport_id="t_react",
            population_id="pop",
            population_members=["t_react"],
            variation_op_desc="mutate",
            history_pairs=[("1", "b0")],
            retention_cond_desc="filter",
            history_represents_t_H_rho=False,
            retention_depended_on_tracking=True,
            feedback_reactive=True,
            time_index=None,
        ),
    )

    sel_ok = SelectionThetaRecord(
        transport_id="t_react",
        population_id="pop",
        population_members=["t_react"],
        variation_op_desc="mutate",
        history_pairs=[("1", "b0")],
        retention_cond_desc="filter",
        history_represents_t_H_rho=False,
        retention_depended_on_tracking=True,
        feedback_reactive=True,
        time_index=3,
    )
    assert sel_ok.time_index == 3


def test_scope_and_normal_ledger_narrowing_guard() -> None:
    """Cover ScopeAndNormalLedger post-failure narrowing guard."""
    e0 = ScopeLedgerEntry(
        entry_id="L0",
        timestamp_event="e0",
        indices=DeclaredIndices(
            grain_l="cell",
            boundary_beta="sys",
            continuity_omega="persist",
            contract_id="C_ext",
            standard_or_metric=None,
        ),
        contract_pairs=[("1", "b0"), ("occlude(2)", "b0")],
        scope_exclusions=[],
        normal_conditions_desc="all",
        failure_events_preceding=[],
    )
    e_same_idx = ScopeLedgerEntry(
        entry_id="L1_illegal",
        timestamp_event="e2",
        indices=DeclaredIndices(
            grain_l="cell",
            boundary_beta="sys",
            continuity_omega="persist",
            contract_id="C_ext",
            standard_or_metric=None,
        ),
        contract_pairs=[("1", "b0")],
        scope_exclusions=[
            ScopeExclusion(edit_id="occlude(2)", reason_kind="normal_condition", rationale="post-failure rescue")
        ],
        normal_conditions_desc="no occlusion",
        failure_events_preceding=["fail_occ2"],
    )
    e_new_idx = ScopeLedgerEntry(
        entry_id="L1_new",
        timestamp_event="e2",
        indices=DeclaredIndices(
            grain_l="cell",
            boundary_beta="sys",
            continuity_omega="persist",
            contract_id="C_unoccluded_v2",
            standard_or_metric=None,
        ),
        contract_pairs=[("1", "b0")],
        scope_exclusions=[
            ScopeExclusion(edit_id="occlude(2)", reason_kind="normal_condition", rationale="new index claim")
        ],
        normal_conditions_desc="no occlusion",
        failure_events_preceding=["fail_occ2"],
    )
    e_consistent = ScopeLedgerEntry(
        entry_id="L1_same",
        timestamp_event="e1",
        indices=e0.indices,
        contract_pairs=[("1", "b0"), ("occlude(2)", "b0"), ("swap", "b0")],
        scope_exclusions=[],
        normal_conditions_desc="extended",
        failure_events_preceding=[],
    )

    assert classify_ledger_transition(e0, e_same_idx) == "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING"
    assert classify_ledger_transition(e0, e_new_idx) == "NEW_INDEX_CLAIM"
    assert classify_ledger_transition(e0, e_consistent) == "CONSISTENT"

    ledger = ScopeAndNormalLedger([e0])
    assert ledger.append(e_consistent) == "CONSISTENT"
    with pytest.raises(PostFailureNarrowingError):
        ledger.append(e_same_idx)
    assert ledger.append(e_new_idx) == "NEW_INDEX_CLAIM"


def test_part_iv_provenance_order_and_reason_use_record() -> None:
    """Cover strict Sel -> Con -> Ind -> Dec -> Acc -> unsettled order and ReasonUseRecord."""
    theta = ThetaInterface(
        occurrences=[],
        histories=[],
        selection_episodes=[
            SelectionThetaRecord(
                transport_id="t_hill",
                population_id="pop1",
                population_members=["t_hill"],
                variation_op_desc="generate_and_filter",
                history_pairs=[("1", "b0")],
                retention_cond_desc="solver_score",
                history_represents_t_H_rho=False,
                retention_depended_on_tracking=True,
                feedback_reactive=False,
                time_index=None,
            ),
            SelectionThetaRecord(
                transport_id="t_fallthrough",
                population_id="pop1",
                population_members=["t_fallthrough"],
                variation_op_desc="critic_guided",
                history_pairs=[("1", "b0")],
                retention_cond_desc="critic",
                history_represents_t_H_rho=True,
                retention_depended_on_tracking=True,
                feedback_reactive=False,
                time_index=None,
            ),
        ],
        construction_witnesses=[
            ConstructionWitness(
                episode_id="ep1",
                transport_id="t_fallthrough",
                carrier_occ_id="occ1",
                owner_system_id="sys",
                delimiter_event_e="e2",
                controlled_processes=["proc"],
                incoming_carriers=["c0"],
                bindings_constructed=["b1"],
                resulting_representation="S1",
                target_available_to_critic=True,
                non_transfer_witness="unencoded",
                inside_boundary_beta=True,
                nontrivial_binding_beyond_slot_fill=True,
                provenance_source="theta_given",
            ),
            ConstructionWitness(
                episode_id="ep_outside",
                transport_id="t_outside_con",
                carrier_occ_id="occ2",
                owner_system_id="ext",
                delimiter_event_e="e2",
                controlled_processes=["proc"],
                incoming_carriers=["c0"],
                bindings_constructed=["b1"],
                resulting_representation="S1",
                target_available_to_critic=True,
                non_transfer_witness="unencoded",
                inside_boundary_beta=False,
                nontrivial_binding_beyond_slot_fill=True,
                provenance_source="theta_given",
            ),
        ],
        induction_episodes=[
            InductionThetaRecord(
                transport_id="t_ind_sel",
                builder_id="b_sel",
                builder_provenance="selected",
                carrier_history_events=["e0"],
                provenance_source="theta_given",
            ),
            InductionThetaRecord(
                transport_id="t_ind_con",
                builder_id="b_con",
                builder_provenance="constructed",
                carrier_history_events=["e1"],
                provenance_source="theta_given",
            ),
        ],
        deployments=[],
    )

    assert evaluate_provenance("t_hill", None)["provenance"] == "unsettled"
    res_hill = evaluate_provenance("t_hill", theta)
    assert res_hill["provenance"] == "Selected"
    assert res_hill["directed"] is True

    res_con = evaluate_provenance("t_fallthrough", theta)
    assert res_con["provenance"] == "Constructed"

    res_ind_sel = evaluate_provenance("t_ind_sel", theta)
    assert res_ind_sel["provenance"] == "Selected-Induced"
    res_ind_con = evaluate_provenance("t_ind_con", theta)
    assert res_ind_con["provenance"] == "Constructed-Induced"

    res_dec = evaluate_provenance("t_decl", theta, declared_transport_ids=["t_decl"])
    assert res_dec["provenance"] == "Declared"
    assert res_dec["blocks_g_ek_r"] is True

    res_acc = evaluate_provenance("t_acc", theta, accidental_transport_ids=["t_acc"])
    assert res_acc["provenance"] == "Accidental"
    assert res_acc["represents"] is False

    # Failed ConstructionWitness (outside beta) does not certify Constructed
    assert evaluate_provenance("t_outside_con", theta)["provenance"] == "unsettled"

    r_ok = ReasonUseRecord(
        criticism_id="k1",
        response_event_id="resp1",
        active_route_id="route1",
        role_bindings_preserved=True,
        recoding_invariance_ok=True,
        connection_reversal_sensitive=True,
        produced_after_response=False,
    )
    assert r_ok.is_valid_reason_use() is True
    r_posthoc = ReasonUseRecord(
        criticism_id="k1",
        response_event_id="resp1",
        active_route_id="route1",
        role_bindings_preserved=True,
        recoding_invariance_ok=True,
        connection_reversal_sensitive=True,
        produced_after_response=True,
    )
    assert r_posthoc.is_valid_reason_use() is False


def test_fs_uncovered_measure_and_t2_trajectory_bounds() -> None:
    """Cover (FS) uncovered_measure_fraction + require_full_coverage, and (T2) 0^0=1 + multi-regime."""
    weights = [
        PairWeight(edit_id="a_common", boundary_id="b0", weight=0.70),
        PairWeight(edit_id="a_rare", boundary_id="b0", weight=0.10),
        PairWeight(edit_id="a_omitted", boundary_id="b0", weight=0.20),
    ]
    classes = [
        ContrastClass(class_id="K_common", pairs=[("a_common", "b0")]),
        ContrastClass(class_id="K_rare", pairs=[("a_rare", "b0")]),
    ]
    contract_pairs = [("a_common", "b0"), ("a_rare", "b0"), ("a_omitted", "b0")]

    std_partial_ok = GradedStandardFS(
        standard_id="fs_partial",
        weights=weights,
        contrast_classes=classes,
        epsilon=0.15,
        require_full_coverage=False,
    )
    # Rare class passes, uncovered measure = 0.20
    res_ok = evaluate_fs_standard({("a_common", "b0"), ("a_rare", "b0")}, std_partial_ok, contract_pairs)
    assert res_ok.passes_fs is True
    assert abs(res_ok.uncovered_measure_fraction - 0.20) < 1e-9
    assert res_ok.uncovered_pairs == [("a_omitted", "b0")]

    # Require full coverage flips passes_fs to False
    std_full_req = GradedStandardFS(
        standard_id="fs_full_req",
        weights=weights,
        contrast_classes=classes,
        epsilon=0.15,
        require_full_coverage=True,
    )
    res_full = evaluate_fs_standard({("a_common", "b0"), ("a_rare", "b0")}, std_full_req, contract_pairs)
    assert res_full.passes_fs is False

    # Rare contrast fails even when aggregate_error <= epsilon
    res_rare_fail = evaluate_fs_standard({("a_common", "b0"), ("a_omitted", "b0")}, std_partial_ok, contract_pairs)
    assert res_rare_fail.aggregate_error <= 0.15
    assert res_rare_fail.passes_fs is False

    # (T2) steps_n=0 (0^0 = 1) and multi-regime lambda
    t2_zero_zero = TrajectoryBoundT2(
        metric_name="L2",
        lipschitz_lambda=0.0,
        step_defect_eps=0.5,
        initial_error_e0=0.25,
        steps_n=0,
        reactive_step_index=None,
    )
    assert t2_zero_zero.compute_bound() == pytest.approx(0.25)

    t2_contracting = TrajectoryBoundT2(
        metric_name="L2",
        lipschitz_lambda=0.5,
        step_defect_eps=0.2,
        initial_error_e0=1.0,
        steps_n=2,
        reactive_step_index=2,
    )
    # 0.5^2 * 1.0 + 0.2 * (1.0 + 0.5) = 0.25 + 0.30 = 0.55
    assert t2_contracting.compute_bound() == pytest.approx(0.55)

    t2_unit = TrajectoryBoundT2(
        metric_name="L2",
        lipschitz_lambda=1.0,
        step_defect_eps=0.1,
        initial_error_e0=0.2,
        steps_n=4,
        reactive_step_index=None,
    )
    assert t2_unit.compute_bound() == pytest.approx(0.6)

    t2_expanding = TrajectoryBoundT2(
        metric_name="L2",
        lipschitz_lambda=1.5,
        step_defect_eps=0.1,
        initial_error_e0=0.2,
        steps_n=3,
        reactive_step_index=3,
    )
    assert t2_expanding.compute_bound() == pytest.approx(1.15)


# ---------------------------------------------------------------------------
# 4. Hypothesis Property Tests
# ---------------------------------------------------------------------------


@st.composite
def valid_expr_dag_and_ports(draw: st.DrawStrategy[object]) -> tuple[list[PortDecl], ExprDAG]:
    """Generate a valid topological ExprDAG over 2-3 finite ports."""
    use_int = draw(st.booleans())
    n_ports = draw(st.integers(min_value=2, max_value=3))
    if use_int:
        ports = [
            PortDecl(port_id=f"p{i}", sort=IntRangeSort(kind="int_range", lo=0, hi=5))
            for i in range(n_ports)
        ]
    else:
        ports = [
            PortDecl(port_id=f"p{i}", sort=BoolSort(kind="bool"))
            for i in range(n_ports)
        ]

    b = ExprBuilder()
    bool_idxs: list[int] = []
    if use_int:
        int_idxs = [b.var(p.port_id) for p in ports]
        n_steps = draw(st.integers(min_value=1, max_value=4))
        for _ in range(n_steps):
            op = draw(st.sampled_from(["add", "sub"]))
            l_i = draw(st.sampled_from(int_idxs))
            r_i = draw(st.sampled_from(int_idxs))
            int_idxs.append(b.binop(op, l_i, r_i))
        cmp_op = draw(st.sampled_from(["eq", "neq", "lt", "le", "gt", "ge"]))
        lhs = draw(st.sampled_from(int_idxs))
        rhs = draw(st.sampled_from(int_idxs))
        bool_idxs.append(b.binop(cmp_op, lhs, rhs))
        if draw(st.booleans()):
            target = draw(st.integers(min_value=0, max_value=5))
            bool_idxs.append(
                b.finite_forall(
                    "k_idx",
                    0,
                    2,
                    lambda sb, t=target: sb.implies(sb.eq(sb.var("k_idx"), sb.int_const(0)), sb.le(sb.var("p0"), sb.int_const(t))),
                )
            )
    else:
        bool_idxs = [b.var(p.port_id) for p in ports]
        n_steps = draw(st.integers(min_value=1, max_value=4))
        for _ in range(n_steps):
            kind = draw(st.sampled_from(["not", "and", "or", "xor", "implies", "ite"]))
            if kind == "not":
                bool_idxs.append(b.not_(draw(st.sampled_from(bool_idxs))))
            elif kind == "ite":
                c = draw(st.sampled_from(bool_idxs))
                t = draw(st.sampled_from(bool_idxs))
                e = draw(st.sampled_from(bool_idxs))
                bool_idxs.append(b.ite(c, t, e))
            else:
                l_i = draw(st.sampled_from(bool_idxs))
                r_i = draw(st.sampled_from(bool_idxs))
                bool_idxs.append(b.binop(kind, l_i, r_i))

    if len(bool_idxs) >= 2:
        b.and_(bool_idxs[-2], bool_idxs[-1])
    return ports, b.build()


@settings(max_examples=20, deadline=None, suppress_health_check=[HealthCheck.too_slow])
@given(data=valid_expr_dag_and_ports())
def test_hypothesis_acyclic_expr_dag_and_isolated_z3_context(
    data: tuple[list[PortDecl], ExprDAG],
) -> None:
    """Property test: valid acyclic ExprDAGs compile in isolated Z3 contexts and round-trip JSON."""
    ports, dag = data
    dumped = dag.model_dump_json()
    restored = ExprDAG.model_validate_json(dumped)
    assert restored == dag
    assert dag.free_vars().issubset({p.port_id for p in ports})

    org = OrganizationIR(
        org_id="hyp_dag_org",
        ports=ports,
        components=[CompDecl(comp_id="c0", footprint=[p.port_id for p in ports])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="c0",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=restored),
            )
        ],
    )
    co1 = CompiledOrg(org)
    co2 = CompiledOrg(org)
    assert co1.ctx is not co2.ctx
    expr1 = co1.compile_component_rel("c0", "1", "b0")
    expr2 = co2.compile_component_rel("c0", "1", "b0")
    assert expr1.ctx is co1.ctx
    assert expr2.ctx is co2.ctx


@st.composite
def valid_finite_organization_ir(draw: st.DrawStrategy[object]) -> OrganizationIR:
    """Generate valid finite OrganizationIR instances with random PortSorts and PortSet edits."""
    n_ports = draw(st.integers(min_value=1, max_value=3))
    ports: list[PortDecl] = []
    base_vals: list[object] = []
    alt_vals: list[object] = []
    for i in range(n_ports):
        sort_choice = draw(st.sampled_from(["bool", "int_range", "enum"]))
        pid = f"v{i}"
        if sort_choice == "bool":
            ports.append(PortDecl(port_id=pid, sort=BoolSort(kind="bool")))
            b0 = draw(st.booleans())
            base_vals.append(bool_val(b0))
            alt_vals.append(bool_val(not b0))
        elif sort_choice == "int_range":
            lo = draw(st.integers(min_value=0, max_value=2))
            hi = lo + draw(st.integers(min_value=1, max_value=3))
            ports.append(PortDecl(port_id=pid, sort=IntRangeSort(kind="int_range", lo=lo, hi=hi)))
            base_vals.append(int_val(lo))
            alt_vals.append(int_val(hi))
        else:
            ports.append(PortDecl(port_id=pid, sort=EnumSort(kind="enum", symbols=["s0", "s1"])))
            base_vals.append(enum_val("s0"))
            alt_vals.append(enum_val("s1"))

    comps = [CompDecl(comp_id="c0", footprint=[ports[0].port_id])]
    if n_ports >= 2:
        comps.append(CompDecl(comp_id="c_rel", footprint=[p.port_id for p in ports]))

    edits: list[EditDecl] = [EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))]
    rels: list[RelationEntry] = [
        RelationEntry(
            comp_id="c0",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(ports[0].port_id, base_vals[0])),  # type: ignore[arg-type]
        )
    ]
    if n_ports >= 2:
        use_full = draw(st.booleans())
        if use_full:
            spec_rel: FullRel | SymFiniteRel = FullRel(kind="full_rel")
        else:
            b = ExprBuilder()
            b.eq(b.var(ports[1].port_id), b.const(base_vals[1]))  # type: ignore[arg-type]
            spec_rel = SymFiniteRel(kind="sym_finite_rel", expr=b.build())
        rels.append(RelationEntry(comp_id="c_rel", edit_id="1", boundary_id="b0", spec=spec_rel))

    if draw(st.booleans()):
        edits.append(
            EditDecl(
                edit_id="set_v0",
                repl=["c0"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id=ports[0].port_id,
                    assigned_comp_id="c0",
                    target_values=[alt_vals[0]],  # type: ignore[list-item]
                ),
            )
        )
        rels.append(
            RelationEntry(
                comp_id="c0",
                edit_id="set_v0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(ports[0].port_id, alt_vals[0])),  # type: ignore[arg-type]
            )
        )

    return OrganizationIR(
        org_id="hyp_org",
        ports=ports,
        components=comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=edits,
        compose_table=[],
        relations=rels,
    )


@settings(max_examples=20, deadline=None, suppress_health_check=[HealthCheck.too_slow])
@given(org=valid_finite_organization_ir())
def test_hypothesis_organization_ir_roundtrip_and_echo_consistency(org: OrganizationIR) -> None:
    """Property test: finite OrganizationIR round-trips JSON and echo matches static validation."""
    roundtrip = OrganizationIR.model_validate_json(org.model_dump_json())
    assert roundtrip == org
    assert compute_ir_handle("org", roundtrip) == compute_ir_handle("org", org)

    co = validate_static_and_algebra(roundtrip)
    assert co.ctx is not None

    out = validate_and_echo_organization(DefineOrganizationInput(organization=roundtrip, reparameterizations=[]))
    assert out.is_error is False
    assert out.handle == compute_ir_handle("org", org)
    echo = json.loads(out.echo_json)
    assert echo["sol_d_1_b0_satisfiable"] is True
    assert len(echo["sol_d_1_b0_sample_witnesses"]) >= 1
