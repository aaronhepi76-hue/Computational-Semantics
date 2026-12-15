"""OrganizationIR, RelationSpec, AlgebraicReparamDecl, and partial edit algebra models."""

from __future__ import annotations

from typing import Annotated, Any, Literal, Union

from pydantic import Field, model_validator

from fable_harness.ir.base import StrictModel, ensure_clean_identifier, ensure_unique_keys
from fable_harness.ir.errors import CFSIRError, FragmentViolationError
from fable_harness.ir.expr_dag import ExprDAG
from fable_harness.ir.sorts import (
    GroundVal,
    PortDecl,
    validate_ground_val_against_sort,
)


class ExtRel(StrictModel):
    """Explicit tuple table relation over a component's footprint."""

    kind: Literal["ext_rel"]
    rows: list[list[GroundVal]]


class SymFiniteRel(StrictModel):
    """Symbolic quantifier-free relation over finite port sorts."""

    kind: Literal["sym_finite_rel"]
    expr: ExprDAG


SMTFragment = Literal["QF_LIA", "QF_LRA", "QF_NRA", "QF_BV"]


class SMTRel(StrictModel):
    """Decidable quantifier-free SMT constraint over a declared fragment."""

    kind: Literal["smt_rel"]
    fragment: SMTFragment
    expr: ExprDAG


class FullRel(StrictModel):
    """Total footprint relation used for component deletion and exogenous inputs."""

    kind: Literal["full_rel"]


class UnstatedRel(StrictModel):
    """Explicit placeholder indicating a component law has not yet been stated."""

    kind: Literal["unstated_rel"]
    reason: Annotated[str, Field(min_length=1)]


RelationSpec = Union[ExtRel, SymFiniteRel, SMTRel, FullRel, UnstatedRel]


class AlgebraicReparamDecl(StrictModel):
    """Order-isomorphic algebraic reparameterization declaration for transcendental laws."""

    orig_expr_desc: Annotated[str, Field(min_length=1)]
    auxiliary_port_id: Annotated[str, Field(min_length=1)]
    monotonic_domain_guard: Annotated[str, Field(min_length=1)]
    isomorphism_rationale: Annotated[str, Field(min_length=1)]


class CompDecl(StrictModel):
    """Component declaration fixing an ordered unique port footprint V_j."""

    comp_id: Annotated[str, Field(min_length=1)]
    footprint: Annotated[list[str], Field(min_length=1)]
    assigns: list[str]

    @model_validator(mode="before")
    @classmethod
    def _assigns_absent_is_empty(cls, data: Any) -> Any:
        if isinstance(data, dict) and "assigns" not in data:
            return {**data, "assigns": []}
        return data

    @model_validator(mode="after")
    def _unique_footprint(self) -> CompDecl:
        ensure_clean_identifier(self.comp_id, label="comp_id")
        ensure_unique_keys(self.footprint, label=f"footprint port in component {self.comp_id!r}")
        ensure_unique_keys(self.assigns, label=f"assigned port in component {self.comp_id!r}")
        outside = [p for p in self.assigns if p not in self.footprint]
        if outside:
            raise CFSIRError(
                f"Component {self.comp_id!r} assigns port(s) {outside} outside its footprint "
                f"{list(self.footprint)}.",
                comp_id=self.comp_id,
                port_id=outside[0],
            )
        return self


class EditIdentityTag(StrictModel):
    """Identity edit tag (valid solely for identity_edit with empty repl)."""

    kind: Literal["identity"]


class EditPortSetTag(StrictModel):
    """Single-component port-setting edit tag triggering Z3 cylinder validation."""

    kind: Literal["port_set"]
    port_id: str
    assigned_comp_id: str
    target_values: Annotated[list[GroundVal], Field(min_length=1)]


class EditReportingTag(StrictModel):
    """Reporting-relation edit tag altering reported_port_id without setting source_port_id."""

    kind: Literal["reporting_edit"]
    reported_port_id: str
    source_port_id: str
    reporting_comp_id: str

    @model_validator(mode="after")
    def _distinct_reported_source(self) -> EditReportingTag:
        if self.reported_port_id == self.source_port_id:
            raise CFSIRError(
                f"EditReportingTag requires reported_port_id != source_port_id "
                f"(both are {self.reported_port_id!r}).",
                comp_id=self.reporting_comp_id,
                port_id=self.reported_port_id,
            )
        return self


class EditCompDeleteTag(StrictModel):
    """Component-deletion edit tag matching deleted_comp_ids to repl."""

    kind: Literal["comp_delete"]
    deleted_comp_ids: Annotated[list[str], Field(min_length=1)]


class EditRelationReplaceTag(StrictModel):
    """Arbitrary component relation replacement edit tag."""

    kind: Literal["rel_replace"]


class EditNoOpTag(StrictModel):
    """No-op edit tag leaving all component laws at their baseline identity relations."""

    kind: Literal["no_op"]


AtomicEditTag = Union[
    EditPortSetTag,
    EditReportingTag,
    EditCompDeleteTag,
    EditRelationReplaceTag,
    EditNoOpTag,
]


class EditCompositeTag(StrictModel):
    """Non-recursive composite edit tag combining atomic sub-tags."""

    kind: Literal["composite"]
    sub_tags: list[AtomicEditTag]


EditKindTag = Union[
    EditIdentityTag,
    EditPortSetTag,
    EditReportingTag,
    EditCompDeleteTag,
    EditRelationReplaceTag,
    EditNoOpTag,
    EditCompositeTag,
]


class EditDecl(StrictModel):
    """Admitted edit declaration specifying replaced components Repl(a) and edit tag."""

    edit_id: Annotated[str, Field(min_length=1)]
    repl: list[str]
    edit_tag: EditKindTag

    @model_validator(mode="after")
    def _clean_edit_id(self) -> EditDecl:
        ensure_clean_identifier(self.edit_id, label="edit_id")
        return self


class ComposeEntry(StrictModel):
    """Partial monoid entry encoding second_edit o first_edit = result_edit."""

    second_edit: str
    first_edit: str
    result_edit: str


class RelationEntry(StrictModel):
    """Component relation specification for (comp_id, edit_id, boundary_id)."""

    comp_id: str
    edit_id: str
    boundary_id: str
    spec: RelationSpec


class OrganizationIR(StrictModel):
    """Fixed-wiring organization D = (V, (X_v), J, B, A, L) with structural validators."""

    org_id: str
    ports: Annotated[list[PortDecl], Field(min_length=1)]
    components: Annotated[list[CompDecl], Field(min_length=1)]
    boundaries: Annotated[list[str], Field(min_length=1)]
    identity_edit: str
    edits: Annotated[list[EditDecl], Field(min_length=1)]
    compose_table: list[ComposeEntry]
    relations: list[RelationEntry]

    @model_validator(mode="after")
    def _validate_structure(self) -> OrganizationIR:
        ensure_clean_identifier(self.org_id, label="org_id")
        ensure_unique_keys([p.port_id for p in self.ports], label="port_id")
        ensure_unique_keys([c.comp_id for c in self.components], label="comp_id")
        ensure_unique_keys([e.edit_id for e in self.edits], label="edit_id")
        ensure_unique_keys(self.boundaries, label="boundary_id")

        for b in self.boundaries:
            if not b:
                raise CFSIRError("Boundary identifier must be non-empty.")
            ensure_clean_identifier(b, label="boundary_id")

        port_map = {p.port_id: p for p in self.ports}
        comp_map = {c.comp_id: c for c in self.components}
        edit_map = {e.edit_id: e for e in self.edits}
        boundary_set = set(self.boundaries)

        if self.identity_edit not in edit_map:
            raise CFSIRError(
                f"identity_edit {self.identity_edit!r} not found in edits.",
                edit_id=self.identity_edit,
                details={"available_edits": list(edit_map.keys())},
            )

        for comp in self.components:
            for pid in comp.footprint:
                if pid not in port_map:
                    raise CFSIRError(
                        f"Component {comp.comp_id!r} references unknown footprint port {pid!r}.",
                        comp_id=comp.comp_id,
                        port_id=pid,
                        details={"available_ports": list(port_map.keys())},
                    )

        assigner_of: dict[str, str] = {}
        for comp in self.components:
            for pid in comp.assigns:
                if pid in assigner_of:
                    raise CFSIRError(
                        f"Port {pid!r} is assigned by two components, {assigner_of[pid]!r} and "
                        f"{comp.comp_id!r}.",
                        comp_id=comp.comp_id,
                        port_id=pid,
                    )
                assigner_of[pid] = comp.comp_id

        def _validate_port_set_tag(tag: EditPortSetTag, edit_id: str) -> set[str]:
            if tag.assigned_comp_id not in comp_map:
                raise CFSIRError(
                    f"Edit {edit_id!r} port_set references unknown assigned_comp_id "
                    f"{tag.assigned_comp_id!r}.",
                    edit_id=edit_id,
                    comp_id=tag.assigned_comp_id,
                )
            comp = comp_map[tag.assigned_comp_id]
            if tag.port_id not in port_map:
                raise CFSIRError(
                    f"Edit {edit_id!r} port_set references unknown port_id {tag.port_id!r}.",
                    edit_id=edit_id,
                    port_id=tag.port_id,
                )
            if tag.port_id not in comp.footprint:
                raise CFSIRError(
                    f"Edit {edit_id!r} port_set port {tag.port_id!r} is not in footprint of "
                    f"component {tag.assigned_comp_id!r} ({comp.footprint}).",
                    edit_id=edit_id,
                    comp_id=tag.assigned_comp_id,
                    port_id=tag.port_id,
                )
            psort = port_map[tag.port_id].sort
            for tv in tag.target_values:
                validate_ground_val_against_sort(tv, psort, port_id=tag.port_id)
            return {tag.assigned_comp_id}

        def _validate_reporting_tag(tag: EditReportingTag, edit_id: str) -> set[str]:
            if tag.reported_port_id == tag.source_port_id:
                raise CFSIRError(
                    f"Edit {edit_id!r} reporting_edit must have reported_port_id != source_port_id.",
                    edit_id=edit_id,
                    port_id=tag.reported_port_id,
                )
            if tag.reported_port_id not in port_map:
                raise CFSIRError(
                    f"Edit {edit_id!r} reporting_edit references unknown reported_port_id "
                    f"{tag.reported_port_id!r}.",
                    edit_id=edit_id,
                    port_id=tag.reported_port_id,
                )
            if tag.source_port_id not in port_map:
                raise CFSIRError(
                    f"Edit {edit_id!r} reporting_edit references unknown source_port_id "
                    f"{tag.source_port_id!r}.",
                    edit_id=edit_id,
                    port_id=tag.source_port_id,
                )
            if tag.reporting_comp_id not in comp_map:
                raise CFSIRError(
                    f"Edit {edit_id!r} reporting_edit references unknown reporting_comp_id "
                    f"{tag.reporting_comp_id!r}.",
                    edit_id=edit_id,
                    comp_id=tag.reporting_comp_id,
                )
            rep_comp = comp_map[tag.reporting_comp_id]
            if tag.reported_port_id not in rep_comp.footprint:
                raise CFSIRError(
                    f"Edit {edit_id!r} reporting_edit requires reported_port_id "
                    f"{tag.reported_port_id!r} in footprint of {tag.reporting_comp_id!r} "
                    f"({rep_comp.footprint}).",
                    edit_id=edit_id,
                    comp_id=tag.reporting_comp_id,
                    port_id=tag.reported_port_id,
                )
            return {tag.reporting_comp_id}

        for edit in self.edits:
            ensure_unique_keys(edit.repl, label=f"repl component in edit {edit.edit_id!r}")
            for cid in edit.repl:
                if cid not in comp_map:
                    raise CFSIRError(
                        f"Edit {edit.edit_id!r} repl references unknown component {cid!r}.",
                        edit_id=edit.edit_id,
                        comp_id=cid,
                    )

            tag = edit.edit_tag
            if edit.edit_id == self.identity_edit:
                if not isinstance(tag, EditIdentityTag):
                    raise CFSIRError(
                        f"identity_edit {self.identity_edit!r} must use EditIdentityTag, "
                        f"got {type(tag).__name__}.",
                        edit_id=edit.edit_id,
                    )
                if edit.repl:
                    raise CFSIRError(
                        f"identity_edit {self.identity_edit!r} must have repl == [], "
                        f"got {edit.repl}.",
                        edit_id=edit.edit_id,
                    )
                continue

            if isinstance(tag, EditIdentityTag):
                raise CFSIRError(
                    f"Non-identity edit {edit.edit_id!r} must not use EditIdentityTag.",
                    edit_id=edit.edit_id,
                )

            if isinstance(tag, EditPortSetTag):
                _validate_port_set_tag(tag, edit.edit_id)
                if edit.repl != [tag.assigned_comp_id]:
                    raise CFSIRError(
                        f"PortSet edit {edit.edit_id!r} must have repl == "
                        f"[{tag.assigned_comp_id!r}], got {edit.repl}.",
                        edit_id=edit.edit_id,
                        comp_id=tag.assigned_comp_id,
                        port_id=tag.port_id,
                    )
            elif isinstance(tag, EditReportingTag):
                _validate_reporting_tag(tag, edit.edit_id)
                if tag.reporting_comp_id not in edit.repl:
                    raise CFSIRError(
                        f"Reporting edit {edit.edit_id!r} requires reporting_comp_id "
                        f"{tag.reporting_comp_id!r} in repl {edit.repl}.",
                        edit_id=edit.edit_id,
                        comp_id=tag.reporting_comp_id,
                        port_id=tag.reported_port_id,
                    )
            elif isinstance(tag, EditCompDeleteTag):
                for cid in tag.deleted_comp_ids:
                    if cid not in comp_map:
                        raise CFSIRError(
                            f"CompDelete edit {edit.edit_id!r} references unknown component {cid!r}.",
                            edit_id=edit.edit_id,
                            comp_id=cid,
                        )
                if set(tag.deleted_comp_ids) != set(edit.repl):
                    raise CFSIRError(
                        f"CompDelete edit {edit.edit_id!r} requires set(deleted_comp_ids) == "
                        f"set(repl) ({sorted(tag.deleted_comp_ids)} vs {sorted(edit.repl)}).",
                        edit_id=edit.edit_id,
                    )
            elif isinstance(tag, EditCompositeTag):
                if not tag.sub_tags:
                    raise CFSIRError(
                        f"Composite edit {edit.edit_id!r} must contain at least one sub-tag.",
                        edit_id=edit.edit_id,
                    )
                sub_comps: set[str] = set()
                has_rel_replace = False
                has_no_op = False
                for st in tag.sub_tags:
                    if isinstance(st, EditPortSetTag):
                        sub_comps.update(_validate_port_set_tag(st, edit.edit_id))
                    elif isinstance(st, EditReportingTag):
                        sub_comps.update(_validate_reporting_tag(st, edit.edit_id))
                    elif isinstance(st, EditCompDeleteTag):
                        for cid in st.deleted_comp_ids:
                            if cid not in comp_map:
                                raise CFSIRError(
                                    f"Composite edit {edit.edit_id!r} sub-tag references unknown "
                                    f"component {cid!r}.",
                                    edit_id=edit.edit_id,
                                    comp_id=cid,
                                )
                        sub_comps.update(st.deleted_comp_ids)
                    elif isinstance(st, EditRelationReplaceTag):
                        has_rel_replace = True
                    elif isinstance(st, EditNoOpTag):
                        has_no_op = True
                if has_rel_replace:
                    if not sub_comps.issubset(set(edit.repl)) or not edit.repl:
                        raise CFSIRError(
                            f"Composite edit {edit.edit_id!r} repl {edit.repl} must include "
                            f"sub-tag components {sorted(sub_comps)} and be nonempty.",
                            edit_id=edit.edit_id,
                        )
                elif has_no_op:
                    if not sub_comps.issubset(set(edit.repl)):
                        raise CFSIRError(
                            f"Composite edit {edit.edit_id!r} repl {edit.repl} must include "
                            f"sub-tag components {sorted(sub_comps)}.",
                            edit_id=edit.edit_id,
                        )
                elif set(edit.repl) != sub_comps:
                    raise CFSIRError(
                        f"Composite edit {edit.edit_id!r} repl {sorted(edit.repl)} must equal "
                        f"union of sub-tag components {sorted(sub_comps)}.",
                        edit_id=edit.edit_id,
                    )

        seen_compose: set[tuple[str, str]] = set()
        for ce in self.compose_table:
            if ce.second_edit not in edit_map:
                raise CFSIRError(
                    f"compose_table entry references unknown second_edit {ce.second_edit!r}.",
                    edit_id=ce.second_edit,
                )
            if ce.first_edit not in edit_map:
                raise CFSIRError(
                    f"compose_table entry references unknown first_edit {ce.first_edit!r}.",
                    edit_id=ce.first_edit,
                )
            if ce.result_edit not in edit_map:
                raise CFSIRError(
                    f"compose_table entry references unknown result_edit {ce.result_edit!r}.",
                    edit_id=ce.result_edit,
                )
            key = (ce.second_edit, ce.first_edit)
            if key in seen_compose:
                raise CFSIRError(
                    f"Duplicate compose_table entry for (second_edit={ce.second_edit!r}, "
                    f"first_edit={ce.first_edit!r}).",
                    edit_id=ce.second_edit,
                )
            seen_compose.add(key)

        seen_rel: set[tuple[str, str, str]] = set()
        for rel in self.relations:
            if rel.comp_id not in comp_map:
                raise CFSIRError(
                    f"Relation entry references unknown comp_id {rel.comp_id!r}.",
                    comp_id=rel.comp_id,
                    edit_id=rel.edit_id,
                    boundary_id=rel.boundary_id,
                )
            if rel.edit_id not in edit_map:
                raise CFSIRError(
                    f"Relation entry references unknown edit_id {rel.edit_id!r}.",
                    comp_id=rel.comp_id,
                    edit_id=rel.edit_id,
                    boundary_id=rel.boundary_id,
                )
            if rel.boundary_id not in boundary_set:
                raise CFSIRError(
                    f"Relation entry references unknown boundary_id {rel.boundary_id!r}.",
                    comp_id=rel.comp_id,
                    edit_id=rel.edit_id,
                    boundary_id=rel.boundary_id,
                )
            if (
                rel.edit_id != self.identity_edit
                and isinstance(edit_map[rel.edit_id].edit_tag, EditNoOpTag)
            ):
                raise CFSIRError(
                    f"Relation entry for ({rel.comp_id!r}, {rel.edit_id!r}, {rel.boundary_id!r}) "
                    f"cannot override baseline relation on EditNoOpTag edit {rel.edit_id!r}.",
                    comp_id=rel.comp_id,
                    edit_id=rel.edit_id,
                    boundary_id=rel.boundary_id,
                )
            if rel.edit_id != self.identity_edit and rel.comp_id not in edit_map[rel.edit_id].repl:
                raise CFSIRError(
                    f"Relation entry for ({rel.comp_id!r}, {rel.edit_id!r}, {rel.boundary_id!r}) "
                    f"names component {rel.comp_id!r}, which is not in repl "
                    f"{edit_map[rel.edit_id].repl} of edit {rel.edit_id!r}; the kernel would "
                    f"ignore this entry and use the baseline relation.",
                    comp_id=rel.comp_id,
                    edit_id=rel.edit_id,
                    boundary_id=rel.boundary_id,
                    details={"repl": list(edit_map[rel.edit_id].repl)},
                )
            rkey = (rel.comp_id, rel.edit_id, rel.boundary_id)
            if rkey in seen_rel:
                raise CFSIRError(
                    f"Duplicate relation entry for (comp_id={rel.comp_id!r}, "
                    f"edit_id={rel.edit_id!r}, boundary_id={rel.boundary_id!r}).",
                    comp_id=rel.comp_id,
                    edit_id=rel.edit_id,
                    boundary_id=rel.boundary_id,
                )
            seen_rel.add(rkey)

            if isinstance(rel.spec, ExtRel):
                fp = comp_map[rel.comp_id].footprint
                for row_idx, row in enumerate(rel.spec.rows):
                    if len(row) != len(fp):
                        raise FragmentViolationError(
                            f"ExtRel row {row_idx} for ({rel.comp_id!r}, {rel.edit_id!r}, "
                            f"{rel.boundary_id!r}) has arity {len(row)}, expected {len(fp)} "
                            f"for footprint {fp}.",
                            comp_id=rel.comp_id,
                            edit_id=rel.edit_id,
                            boundary_id=rel.boundary_id,
                            details={"row_idx": row_idx, "expected_arity": len(fp)},
                        )
                    for gv, pid in zip(row, fp):
                        validate_ground_val_against_sort(gv, port_map[pid].sort, port_id=pid)

        for cid in comp_map:
            for bid in self.boundaries:
                if (cid, self.identity_edit, bid) not in seen_rel:
                    raise CFSIRError(
                        f"Missing baseline relation for component {cid!r} at "
                        f"(edit_id={self.identity_edit!r}, boundary_id={bid!r}).",
                        comp_id=cid,
                        edit_id=self.identity_edit,
                        boundary_id=bid,
                    )

        return self


__all__ = [
    "ExtRel",
    "SymFiniteRel",
    "SMTFragment",
    "SMTRel",
    "FullRel",
    "UnstatedRel",
    "RelationSpec",
    "AlgebraicReparamDecl",
    "CompDecl",
    "EditIdentityTag",
    "EditPortSetTag",
    "EditReportingTag",
    "EditCompDeleteTag",
    "EditRelationReplaceTag",
    "EditNoOpTag",
    "AtomicEditTag",
    "EditCompositeTag",
    "EditKindTag",
    "EditDecl",
    "ComposeEntry",
    "RelationEntry",
    "OrganizationIR",
]
