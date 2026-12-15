"""QuestionIR, ScopeExclusion, and closed 5-variant QueryAST."""

from __future__ import annotations

from fractions import Fraction
from typing import Annotated, Any, Literal, Union

from pydantic import Field, model_validator

from fable_harness.ir.base import StrictModel, SemanticsMode, ensure_clean_identifier, ensure_unique_keys
from fable_harness.ir.errors import CFSIRError
from fable_harness.ir.expr_dag import ExprDAG
from fable_harness.ir.sorts import GroundVal


def _ground_val_partition_key(gv: Any) -> Any:
    """Hashable key under which equal ground values coincide (reals by rational value)."""
    kind = getattr(gv, "kind", None)
    if kind == "real":
        den = int(gv.den)
        return ("real", Fraction(int(gv.num), den)) if den != 0 else ("real", gv.num, gv.den)
    if kind == "finite_set":
        return ("finite_set", tuple(sorted({int(el) for el in gv.elements})))
    if kind == "tuple":
        return ("tuple", tuple(_ground_val_partition_key(item) for item in gv.items))
    return gv.model_dump_json()


class ScopeExclusion(StrictModel):
    """Explicit pre-failure scope exclusion rationale for an admitted edit outside C."""

    edit_id: str
    reason_kind: Literal[
        "physical_scope",
        "formal_scope",
        "normal_condition",
        "omission_role_limit",
        "fairness_criterion",
    ]
    rationale: Annotated[str, Field(min_length=1)]

    @model_validator(mode="after")
    def _nonempty_edit_id(self) -> ScopeExclusion:
        if not self.edit_id:
            raise CFSIRError(
                "ScopeExclusion edit_id must be non-empty.",
                details={"reason_kind": self.reason_kind},
            )
        ensure_clean_identifier(self.edit_id, label="ScopeExclusion edit_id")
        return self


class QProd(StrictModel):
    """Production query evaluating projected solutions or quotient partitions over target_ports."""

    kind: Literal["production"]
    target_ports: Annotated[list[str], Field(min_length=1)]
    partition_map: list[tuple[list[GroundVal], str]] | None

    @model_validator(mode="after")
    def _validate_partition_map_consistency(self) -> QProd:
        if self.partition_map is not None:
            seen_labels: dict[tuple[Any, ...], str] = {}
            for vals, label in self.partition_map:
                key = tuple(_ground_val_partition_key(v) for v in vals)
                prev = seen_labels.get(key)
                if prev is not None and prev != label:
                    raise CFSIRError(
                        f"Conflicting partition_map labels {prev!r} vs {label!r} for identical tuple.",
                        details={"prev_label": prev, "new_label": label},
                    )
                seen_labels[key] = label
        return self


class QId(StrictModel):
    """Identification query evaluating observation fibres, feature images, or (I1)/(I2) truth."""

    kind: Literal["identification"]
    obs_ports: Annotated[list[str], Field(min_length=1)]
    feature_expr: ExprDAG
    obs_value: list[GroundVal] | None
    mode: Literal["fibre", "feature_set", "identified_bool"]


class QObs(StrictModel):
    """Obstruction query evaluating (O1) step-invariant separation from start to goal."""

    kind: Literal["obstruction"]
    start_pred: ExprDAG
    goal_pred: ExprDAG
    step_comp: str
    invariant_expr: ExprDAG | None


class QRule(StrictModel):
    """Rule-status query evaluating constitutive Rule(a, b) status fibres."""

    kind: Literal["rule_status"]
    rule_comp: str
    state_ports: Annotated[list[str], Field(min_length=1)]
    status_ports: Annotated[list[str], Field(min_length=1)]
    query_state: list[GroundVal] | None


class QPurposeAR(StrictModel):
    """Purpose-achievement query evaluating (AR) strictly independently of N."""

    kind: Literal["purpose_achievement"]
    effect_ports: Annotated[list[str], Field(min_length=1)]
    action_port: str
    context_port: str
    action_val: GroundVal
    context_val: GroundVal
    goal_pred: ExprDAG


class QConsistent(StrictModel):
    """Joint satisfiability of a component axiom subset under each edit pair."""

    kind: Literal["consistency"]
    axiom_comps: Annotated[list[str], Field(min_length=1)]


class QAttribute(StrictModel):
    """Attribution query identifying candidate components changing outcome_ports."""

    kind: Literal["attribution"]
    candidate_comps: Annotated[list[str], Field(min_length=1)]
    outcome_ports: Annotated[list[str], Field(min_length=1)]


QueryAST = Union[QProd, QId, QObs, QRule, QPurposeAR, QConsistent, QAttribute]

RespectKind = Literal[
    "production",
    "identification",
    "obstruction",
    "rule_status",
    "purpose_achievement",
    "consistency",
    "attribution",
    "misposed",
]


class QuestionIR(StrictModel):
    """CFS Part III question p = (D, C, b_0, Q, O_p, rho_p)."""

    question_id: Annotated[str, Field(min_length=1)]
    org_handle: Annotated[str, Field(min_length=1)]
    baseline_boundary: Annotated[str, Field(min_length=1)]
    contract_pairs: Annotated[list[tuple[str, str]], Field(min_length=1)]
    scope_exclusions: list[ScopeExclusion]
    query: QueryAST
    obligations_O: list[str]
    contract_provenance: Literal["declared", "selected", "constructed", "induced"]
    inferred_respect: RespectKind
    cfs_semantics_mode: SemanticsMode

    @model_validator(mode="after")
    def _validate_scope_exclusions(self) -> QuestionIR:
        ensure_clean_identifier(self.question_id, label="question_id")
        ensure_clean_identifier(self.org_handle, label="org_handle")
        ensure_clean_identifier(self.baseline_boundary, label="baseline_boundary")
        ensure_unique_keys(
            [se.edit_id for se in self.scope_exclusions],
            label="scope_exclusion edit_id",
        )
        return self


__all__ = [
    "ScopeExclusion",
    "QProd",
    "QId",
    "QObs",
    "QRule",
    "QPurposeAR",
    "QConsistent",
    "QAttribute",
    "QueryAST",
    "RespectKind",
    "QuestionIR",
]
