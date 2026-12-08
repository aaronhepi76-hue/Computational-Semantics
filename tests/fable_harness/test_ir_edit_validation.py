"""Structural validation of relation entries against the edit's repl (audit L5-01, spec 02 section 2.4)."""

from __future__ import annotations

from collections.abc import Callable

from pydantic import ValidationError
import pytest

from fable_harness.ir import (
    BoolSort,
    CFSIRError,
    CompDecl,
    EditDecl,
    EditIdentityTag,
    EditPortSetTag,
    EditRelationReplaceTag,
    ExtRel,
    FullRel,
    OrganizationIR,
    PortDecl,
    RelationEntry,
    RelationSpec,
    SymFiniteRel,
    bool_val,
    eq_var_dag,
)
from fable_harness.kernel import validate_static_and_algebra


def _org(*, edits: list[EditDecl], relations: list[RelationEntry]) -> OrganizationIR:
    """Two Bool ports x, y; cx over [x] (FullRel), cxy over [x, y] (x == y); boundary b0; identity "1"."""
    return OrganizationIR(
        org_id="edit_validation",
        ports=[
            PortDecl(port_id="x", sort=BoolSort(kind="bool")),
            PortDecl(port_id="y", sort=BoolSort(kind="bool")),
        ],
        components=[
            CompDecl(comp_id="cx", footprint=["x"]),
            CompDecl(comp_id="cxy", footprint=["x", "y"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")), *edits],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="cxy",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_var_dag("x", "y")),
            ),
            *relations,
        ],
    )


def _rel_replace(edit_id: str, *, repl: list[str]) -> EditDecl:
    return EditDecl(edit_id=edit_id, repl=repl, edit_tag=EditRelationReplaceTag(kind="rel_replace"))


def _port_set(edit_id: str, *, port: str, comp: str, value: bool) -> EditDecl:
    return EditDecl(
        edit_id=edit_id,
        repl=[comp],
        edit_tag=EditPortSetTag(
            kind="port_set", port_id=port, assigned_comp_id=comp, target_values=[bool_val(value)]
        ),
    )


def _entry(comp: str, edit: str, spec: RelationSpec) -> RelationEntry:
    return RelationEntry(comp_id=comp, edit_id=edit, boundary_id="b0", spec=spec)


def _x_neq_y() -> ExtRel:
    return ExtRel(
        kind="ext_rel",
        rows=[[bool_val(False), bool_val(True)], [bool_val(True), bool_val(False)]],
    )


def _x_is(value: bool) -> ExtRel:
    return ExtRel(kind="ext_rel", rows=[[bool_val(value)]])


def _structural_error(build: Callable[[], OrganizationIR]) -> CFSIRError:
    """Return the CFSIRError build() raises, directly or wrapped in pydantic's ValidationError."""
    with pytest.raises((CFSIRError, ValidationError)) as exc_info:
        build()
    err = exc_info.value
    if isinstance(err, ValidationError):
        inner = [entry.get("ctx", {}).get("error") for entry in err.errors()]
        wrapped = [e for e in inner if isinstance(e, CFSIRError)]
        assert wrapped, f"Expected a wrapped CFSIRError, got {err!r}"
        return wrapped[0]
    assert isinstance(err, CFSIRError)
    return err


def test_relation_entry_for_component_outside_repl_is_rejected() -> None:
    # audit repro L5/repro_dead_rel.py: a new relation for cxy under edit "m", repl left empty
    err = _structural_error(lambda: _org(
        edits=[_rel_replace("m", repl=[])],
        relations=[_entry("cxy", "m", _x_neq_y())]))
    assert (err.comp_id, err.edit_id, err.boundary_id) == ("cxy", "m", "b0")


def test_relation_entry_inside_repl_is_accepted_and_used() -> None:
    co = validate_static_and_algebra(_org(
        edits=[_rel_replace("m", repl=["cxy"])],
        relations=[_entry("cxy", "m", _x_neq_y())]))
    assert co.get_effective_rel_spec("cxy", "m", "b0") != co.get_effective_rel_spec("cxy", "1", "b0")


def test_port_set_edit_with_entry_for_another_component_is_rejected() -> None:
    err = _structural_error(lambda: _org(
        edits=[_port_set("set_x", port="x", comp="cx", value=True)],
        relations=[_entry("cx", "set_x", _x_is(True)), _entry("cxy", "set_x", _x_neq_y())]))
    assert (err.comp_id, err.edit_id) == ("cxy", "set_x")


def test_noop_rel_replace_without_entries_stays_valid() -> None:
    co = validate_static_and_algebra(_org(edits=[_rel_replace("ignored", repl=[])], relations=[]))
    assert co.get_effective_rel_spec("cxy", "ignored", "b0") == co.get_effective_rel_spec("cxy", "1", "b0")
