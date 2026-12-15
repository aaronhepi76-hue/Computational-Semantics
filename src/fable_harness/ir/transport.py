"""TransportIR and CandidateAccountIR models with map uniqueness and background checks."""

from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, model_validator

from fable_harness.ir.base import StrictModel, SemanticsMode, ensure_unique_keys
from fable_harness.ir.errors import CFSIRError, FootprintViolationError
from fable_harness.ir.expr_dag import ExprDAG
from fable_harness.ir.organization import OrganizationIR
from fable_harness.ir.sorts import GroundVal


class EditMapEntry(StrictModel):
    """Transport edit map entry tau(src_edit) = dst_edit."""

    src_edit: str
    dst_edit: str


class BoundaryMapEntry(StrictModel):
    """Transport boundary map entry sigma(src_boundary) = dst_boundary."""

    src_boundary: str
    dst_boundary: str


class AnchorMapEntry(StrictModel):
    """Transport anchor map entry lambda(model_comp) = target_comps."""

    model_comp: str
    target_comps: list[str]


class PortMapEntry(StrictModel):
    """Port translation map pi_w reading declared source_ports via value_map or expr_map."""

    target_port: str
    source_ports: list[str]
    value_map: list[tuple[list[GroundVal], GroundVal]] | None
    expr_map: ExprDAG | None

    @model_validator(mode="after")
    def _validate_port_map(self) -> PortMapEntry:
        if self.expr_map is None and (self.value_map is None or len(self.value_map) == 0):
            raise CFSIRError(
                f"PortMapEntry for target_port {self.target_port!r} must supply an expr_map "
                "or a non-empty value_map.",
                port_id=self.target_port,
            )
        src_set = set(self.source_ports)
        if self.expr_map is not None:
            free = self.expr_map.free_vars()
            extra = sorted(free - src_set)
            if extra:
                raise FootprintViolationError(
                    f"PortMapEntry {self.target_port!r} expr_map references ports {extra} "
                    f"outside declared source_ports {self.source_ports}.",
                    port_id=self.target_port,
                    details={
                        "offending_ports": extra,
                        "source_ports": list(self.source_ports),
                    },
                )
        if self.value_map is not None:
            expected_arity = len(self.source_ports)
            for idx, (src_vals, _) in enumerate(self.value_map):
                if len(src_vals) != expected_arity:
                    raise CFSIRError(
                        f"PortMapEntry {self.target_port!r} value_map entry {idx} has "
                        f"{len(src_vals)} source values, expected {expected_arity} "
                        f"for source_ports {self.source_ports}.",
                        port_id=self.target_port,
                        details={"entry_idx": idx, "expected_arity": expected_arity},
                    )
        return self


class TransportIR(StrictModel):
    """CFS Part IV transport t = (tau, sigma, lambda, pi) from D to E."""

    transport_id: str
    src_org_id: str
    dst_org_id: str
    tau: list[EditMapEntry]
    sigma: list[BoundaryMapEntry]
    lam: list[AnchorMapEntry]
    pi: list[PortMapEntry]

    @model_validator(mode="after")
    def _unique_map_keys(self) -> TransportIR:
        ensure_unique_keys([e.src_edit for e in self.tau], label="tau src_edit")
        ensure_unique_keys([b.src_boundary for b in self.sigma], label="sigma src_boundary")
        ensure_unique_keys([a.model_comp for a in self.lam], label="lam model_comp")
        ensure_unique_keys([p.target_port for p in self.pi], label="pi target_port")
        return self


class RestatementJudgment(StrictModel):
    """The claimant's stated judgment of structural non-restatement (declared input; never assessed)."""

    judgment: Literal["no_component_restates", "component_restates"]
    stated_by: Annotated[str, Field(min_length=1)]
    statement: Annotated[str, Field(min_length=1)]
    restating_components: list[str]

    @model_validator(mode="after")
    def _judgment_matches_components(self) -> RestatementJudgment:
        if self.judgment == "no_component_restates" and self.restating_components:
            raise CFSIRError("A judgment that no component restates the answer names no restating component.")
        if self.judgment == "component_restates" and not self.restating_components:
            raise CFSIRError("A judgment that a component restates the answer names at least one component.")
        return self


class CandidateAccountIR(StrictModel):
    """Explanatory candidate account E = (E, p, t, Gamma) with disjoint background scoping."""

    candidate_id: Annotated[str, Field(min_length=1)]
    question_handle: Annotated[str, Field(min_length=1)]
    model_org: OrganizationIR
    transport: TransportIR
    active_gamma: Annotated[list[str], Field(min_length=1)]
    subnetwork_background: list[str]
    assembly_background: list[str]
    boundary_ans_ports_e: list[str]
    author_boundary_tag: Literal["inside_beta", "outside_beta"]
    cfs_semantics_mode: SemanticsMode
    restatement_judgment: Annotated[list[RestatementJudgment], Field(max_length=1)]

    @model_validator(mode="before")
    @classmethod
    def _judgment_absent_is_empty(cls, data: Any) -> Any:
        if isinstance(data, dict) and "restatement_judgment" not in data:
            return {**data, "restatement_judgment": []}
        return data

    @model_validator(mode="after")
    def _validate_component_and_port_sets(self) -> CandidateAccountIR:
        comp_ids = {c.comp_id for c in self.model_org.components}
        port_ids = {p.port_id for p in self.model_org.ports}

        ensure_unique_keys(self.active_gamma, label="active_gamma component")
        ensure_unique_keys(self.subnetwork_background, label="subnetwork_background component")
        ensure_unique_keys(self.assembly_background, label="assembly_background component")
        ensure_unique_keys(self.boundary_ans_ports_e, label="boundary_ans_ports_e port")

        for group_name, group in (
            ("active_gamma", self.active_gamma),
            ("subnetwork_background", self.subnetwork_background),
            ("assembly_background", self.assembly_background),
        ):
            unknown = sorted(set(group) - comp_ids)
            if unknown:
                raise CFSIRError(
                    f"CandidateAccountIR {group_name} references unknown components {unknown} "
                    f"not in model_org {self.model_org.org_id!r}.",
                    details={"group": group_name, "unknown_components": unknown},
                )

        gamma_set = set(self.active_gamma)
        sub_bg_set = set(self.subnetwork_background)
        asm_bg_set = set(self.assembly_background)

        if not gamma_set.isdisjoint(sub_bg_set):
            overlap = sorted(gamma_set & sub_bg_set)
            raise CFSIRError(
                f"active_gamma and subnetwork_background must be disjoint; overlap={overlap}.",
                details={"overlap": overlap},
            )
        if not gamma_set.isdisjoint(asm_bg_set):
            overlap = sorted(gamma_set & asm_bg_set)
            raise CFSIRError(
                f"active_gamma and assembly_background must be disjoint; overlap={overlap}.",
                details={"overlap": overlap},
            )
        if not sub_bg_set.isdisjoint(asm_bg_set):
            overlap = sorted(sub_bg_set & asm_bg_set)
            raise CFSIRError(
                f"subnetwork_background and assembly_background must be disjoint; overlap={overlap}.",
                details={"overlap": overlap},
            )

        for jd in self.restatement_judgment:
            unknown = sorted(set(jd.restating_components) - comp_ids)
            if unknown:
                raise CFSIRError(
                    f"restatement_judgment names unknown components {unknown}.",
                    details={"unknown_components": unknown},
                )

        unknown_ports = sorted(set(self.boundary_ans_ports_e) - port_ids)
        if unknown_ports:
            raise CFSIRError(
                f"boundary_ans_ports_e references unknown ports {unknown_ports} "
                f"not in model_org {self.model_org.org_id!r}.",
                details={"unknown_ports": unknown_ports},
            )

        return self

    def has_subnetwork_background_coupling(self) -> bool:
        """Return True iff any subnetwork_background component shares a port with V_Gamma."""
        if not self.subnetwork_background:
            return False
        comp_fps = {c.comp_id: set(c.footprint) for c in self.model_org.components}
        gamma_ports: set[str] = set()
        for cid in self.active_gamma:
            gamma_ports.update(comp_fps[cid])
        for bg_cid in self.subnetwork_background:
            if not gamma_ports.isdisjoint(comp_fps[bg_cid]):
                return True
        return False


__all__ = [
    "EditMapEntry",
    "BoundaryMapEntry",
    "AnchorMapEntry",
    "PortMapEntry",
    "TransportIR",
    "CandidateAccountIR",
    "RestatementJudgment",
]
