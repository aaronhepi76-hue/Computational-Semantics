"""Graded standards (FS)/(T2), typed CounterexamplePayloads, and VerdictEnvelope."""

from __future__ import annotations

from collections.abc import Iterable
import math
from typing import Annotated, Literal, Union

from pydantic import Field, ValidationInfo, field_validator, model_validator

from fable_harness.ir.base import StrictModel, SemanticsMode, ensure_unique_keys
from fable_harness.ir.errors import CFSIRError
from fable_harness.ir.primitives import DeclaredIndices
from fable_harness.ir.sorts import GroundVal


def _require_finite_float(val: float, field_label: str) -> float:
    if not math.isfinite(val):
        raise CFSIRError(
            f"{field_label} must be a finite float (got {val!r}).",
            details={"field": field_label, "value": repr(val)},
        )
    return val


class PairWeight(StrictModel):
    """Positive measure weight assigned to a contract pair (edit_id, boundary_id)."""

    edit_id: str
    boundary_id: str
    weight: Annotated[float, Field(gt=0.0)]

    @field_validator("weight", mode="after")
    @classmethod
    def _finite_weight(cls, val: float) -> float:
        return _require_finite_float(val, "PairWeight.weight")


class ContrastClass(StrictModel):
    """Named contrast class K <= C for per-class (FS) assessment."""

    class_id: Annotated[str, Field(min_length=1)]
    pairs: Annotated[list[tuple[str, str]], Field(min_length=1)]


class GradedStandardFS(StrictModel):
    """CFS Part V graded standard (w, K, epsilon) with full-coverage strictness toggle."""

    standard_id: Annotated[str, Field(min_length=1)]
    weights: list[PairWeight]
    contrast_classes: Annotated[list[ContrastClass], Field(min_length=1)]
    epsilon: Annotated[float, Field(ge=0.0)]
    require_full_coverage: bool

    @field_validator("epsilon", mode="after")
    @classmethod
    def _finite_epsilon(cls, val: float) -> float:
        return _require_finite_float(val, "GradedStandardFS.epsilon")

    @model_validator(mode="after")
    def _validate_weights_and_classes(self) -> GradedStandardFS:
        ensure_unique_keys(
            [(pw.edit_id, pw.boundary_id) for pw in self.weights],
            label="PairWeight (edit_id, boundary_id)",
        )
        ensure_unique_keys(
            [kc.class_id for kc in self.contrast_classes],
            label="ContrastClass class_id",
        )
        weighted_pairs = {(pw.edit_id, pw.boundary_id) for pw in self.weights}
        for kc in self.contrast_classes:
            for pair in kc.pairs:
                if pair not in weighted_pairs:
                    raise CFSIRError(
                        f"ContrastClass {kc.class_id!r} pair {pair!r} lacks a positive PairWeight.",
                        details={"class_id": kc.class_id, "pair": pair},
                    )
        return self


class ClassErrorEntry(StrictModel):
    """Per-contrast-class error fraction Err_w(t; K) <= epsilon summary."""

    class_id: Annotated[str, Field(min_length=1)]
    class_weight: Annotated[float, Field(gt=0.0)]
    error_fraction: Annotated[float, Field(ge=0.0, le=1.0)]
    passes: bool

    @field_validator("class_weight", "error_fraction", mode="after")
    @classmethod
    def _finite_floats(cls, val: float, info: ValidationInfo) -> float:
        return _require_finite_float(val, f"ClassErrorEntry.{info.field_name}")


class FSAssessment(StrictModel):
    """Result of evaluating GradedStandardFS including uncovered measure telemetry."""

    standard_id: Annotated[str, Field(min_length=1)]
    passes_fs: bool
    per_class_errors: list[ClassErrorEntry]
    aggregate_error: Annotated[float, Field(ge=0.0, le=1.0)]
    uncovered_measure_fraction: Annotated[float, Field(ge=0.0, le=1.0)]
    uncovered_pairs: list[tuple[str, str]]

    @field_validator("aggregate_error", "uncovered_measure_fraction", mode="after")
    @classmethod
    def _finite_floats(cls, val: float, info: ValidationInfo) -> float:
        return _require_finite_float(val, f"FSAssessment.{info.field_name}")


def evaluate_fs_standard(
    fid_pairs: set[tuple[str, str]],
    std: GradedStandardFS,
    contract_pairs: Iterable[tuple[str, str]] | None = None,
) -> FSAssessment:
    """Evaluate per-contrast-class (FS) error and uncovered contract measure fraction."""
    w_map = {(pw.edit_id, pw.boundary_id): pw.weight for pw in std.weights}
    if contract_pairs is None:
        all_pairs = list(w_map.keys())
    else:
        all_pairs = list(dict.fromkeys(contract_pairs))
        missing_weights = [p for p in all_pairs if p not in w_map]
        if missing_weights:
            raise CFSIRError(
                f"Contract pairs {missing_weights} lack weights in GradedStandardFS {std.standard_id!r}.",
                details={"standard_id": std.standard_id, "missing_weights": missing_weights},
            )
        all_pair_set = set(all_pairs)
        for kc in std.contrast_classes:
            out_of_contract = [p for p in dict.fromkeys(kc.pairs) if p not in all_pair_set]
            if out_of_contract:
                raise CFSIRError(
                    f"ContrastClass {kc.class_id!r} references pair(s) {out_of_contract} "
                    f"outside contract_pairs in GradedStandardFS {std.standard_id!r}.",
                    details={
                        "standard_id": std.standard_id,
                        "class_id": kc.class_id,
                        "out_of_contract_pairs": out_of_contract,
                    },
                )

    total_w = sum(w_map[p] for p in all_pairs)
    if not math.isfinite(total_w):
        raise CFSIRError(
            f"Total contract pair weight overflowed to non-finite {total_w!r} in GradedStandardFS {std.standard_id!r}.",
            details={"standard_id": std.standard_id, "total_weight": repr(total_w)},
        )
    covered_set: set[tuple[str, str]] = set()
    per_class_errors: list[ClassErrorEntry] = []
    all_classes_pass = True

    for kc in std.contrast_classes:
        unique_kc_pairs = list(dict.fromkeys(kc.pairs))
        covered_set.update(unique_kc_pairs)
        wk = sum(w_map[p] for p in unique_kc_pairs)
        if not math.isfinite(wk):
            raise CFSIRError(
                f"ContrastClass {kc.class_id!r} weight overflowed to non-finite {wk!r} in GradedStandardFS {std.standard_id!r}.",
                details={
                    "standard_id": std.standard_id,
                    "class_id": kc.class_id,
                    "class_weight": repr(wk),
                },
            )
        err_num = sum(w_map[p] for p in unique_kc_pairs if p not in fid_pairs)
        if not math.isfinite(err_num):
            raise CFSIRError(
                f"ContrastClass {kc.class_id!r} error numerator overflowed to non-finite {err_num!r}.",
                details={"standard_id": std.standard_id, "class_id": kc.class_id},
            )
        err_raw = err_num / wk
        err_k = min(1.0, max(0.0, err_raw))
        passes_k = err_raw <= std.epsilon
        if not passes_k:
            all_classes_pass = False
        per_class_errors.append(
            ClassErrorEntry(
                class_id=kc.class_id,
                class_weight=wk,
                error_fraction=err_k,
                passes=passes_k,
            )
        )

    uncovered_pairs = sorted(p for p in all_pairs if p not in covered_set)
    if total_w > 0.0:
        agg_raw = sum(w_map[p] for p in all_pairs if p not in fid_pairs) / total_w
        uncovered_raw = sum(w_map[p] for p in uncovered_pairs) / total_w
        agg_err = min(1.0, max(0.0, agg_raw))
        uncovered_frac = min(1.0, max(0.0, uncovered_raw))
    else:
        agg_err = 0.0
        uncovered_frac = 0.0

    passes_fs = all_classes_pass
    if std.require_full_coverage and (uncovered_frac > 0.0 or bool(uncovered_pairs)):
        passes_fs = False

    return FSAssessment(
        standard_id=std.standard_id,
        passes_fs=passes_fs,
        per_class_errors=per_class_errors,
        aggregate_error=agg_err,
        uncovered_measure_fraction=uncovered_frac,
        uncovered_pairs=uncovered_pairs,
    )


class TrajectoryBoundT2(StrictModel):
    """CFS Part VIII (T2) Lipschitz trajectory error bound with 0^0 := 1."""

    metric_name: Annotated[str, Field(min_length=1)]
    lipschitz_lambda: Annotated[float, Field(ge=0.0)]
    step_defect_eps: Annotated[float, Field(ge=0.0)]
    initial_error_e0: Annotated[float, Field(ge=0.0)]
    steps_n: Annotated[int, Field(ge=0)]
    reactive_step_index: int | None

    @field_validator("lipschitz_lambda", "step_defect_eps", "initial_error_e0", mode="after")
    @classmethod
    def _finite_floats(cls, val: float, info: ValidationInfo) -> float:
        return _require_finite_float(val, f"TrajectoryBoundT2.{info.field_name}")

    def compute_bound(self) -> float:
        """Compute Lambda^n * e0 + eps * sum_{k < n} Lambda^k with 0^0 := 1."""
        if self.steps_n == 0:
            return float(self.initial_error_e0)
        lam = self.lipschitz_lambda
        lam_n = 1.0 if self.steps_n == 0 else lam ** self.steps_n
        series = sum(1.0 if k == 0 else lam ** k for k in range(self.steps_n))
        return float(lam_n * self.initial_error_e0 + self.step_defect_eps * series)


class PortValueBinding(StrictModel):
    """Typed port-to-ground-value witness binding."""

    port_id: str
    value: GroundVal


class F1Counterexample(StrictModel):
    """Cardinality-minimal (F1) counterexample witness."""

    kind: Literal["f1_counterexample"]
    subset_U: list[str]
    raw_subset: list[str]
    edit_id: str
    boundary_id: str
    direction: Literal["forward", "backward", "empty_anchor"]
    y_witness: list[PortValueBinding]
    z_witness: list[PortValueBinding] | None


class F2TauCounterexample(StrictModel):
    """Global fidelity (F2) or partial-monoid tau homomorphism counterexample."""

    kind: Literal["f2_tau_counterexample"]
    defect_kind: Literal["tau_identity", "tau_homomorphism", "f2_forward", "f2_backward"]
    edit_id: str
    boundary_id: str
    second_edit_id: str | None
    witness_vals: list[PortValueBinding]


class ExposureDefect(StrictModel):
    """Anchor exposure completeness or empty-anchor defect."""

    kind: Literal["exposure_defect"]
    model_comp: str
    target_port: str
    offending_source_ports: list[str]
    reason: str


class QueryPushforwardCounterexample(StrictModel):
    """Query fidelity (A) pullback factorization collapse, answer mismatch, or misposed respect."""

    kind: Literal["query_pushforward_cex"]
    defect_kind: Literal["factorization_collapse", "answer_mismatch", "misposed_respect"]
    edit_id: str | None
    boundary_id: str | None
    z1_witness: list[PortValueBinding]
    z2_witness: list[PortValueBinding]
    pi_val: str | None
    psi_z1: str
    psi_z2: str


class NonCircularityDefect(StrictModel):
    """NonCircular (NC++ or strict_baseline) failure witness."""

    kind: Literal["non_circularity_defect"]
    failed_clause: Literal["NC-1", "NC-2a", "NC-2b", "NC-3", "Clause1", "Clause2"]
    factor_comps: list[str]
    clamping_comps: list[str]
    reason: str


class NonVacuityDefect(StrictModel):
    """NonVacuous or ScopeAndNormalLedger failure witness."""

    kind: Literal["non_vacuity_defect"]
    defect_kind: Literal[
        "empty_baseline",
        "missing_b0",
        "silent_exclusions",
        "post_failure_narrowing",
        "relabelling_only",
    ]
    missing_edits: list[str]
    reason: str


class RelabellingInvarianceError(StrictModel):
    """Metamorphic random-relabelling gate divergence diagnostic."""

    kind: Literal["relabelling_invariance_error"]
    trial_index: Annotated[int, Field(ge=0)]
    baseline_status: str
    relabelled_status: str
    perm_summary: str


class TimeoutDiagnostic(StrictModel):
    """Resource-cap or solver timeout diagnostic payload."""

    kind: Literal["timeout_diagnostic"]
    stage: str
    elapsed_ms: Annotated[float, Field(ge=0.0)]
    limit_ms: Annotated[float, Field(ge=0.0)]
    partial_subset_checked: list[str]

    @field_validator("elapsed_ms", "limit_ms", mode="after")
    @classmethod
    def _finite_floats(cls, val: float, info: ValidationInfo) -> float:
        return _require_finite_float(val, f"TimeoutDiagnostic.{info.field_name}")


CounterexamplePayload = Union[
    F1Counterexample,
    F2TauCounterexample,
    ExposureDefect,
    QueryPushforwardCounterexample,
    NonCircularityDefect,
    NonVacuityDefect,
    RelabellingInvarianceError,
    TimeoutDiagnostic,
]


class GivenDependency(StrictModel):
    """Recorded external primitive or declared input dependency in VerdictEnvelope.given."""

    source_kind: Literal["theta_given", "normative_given", "declared_input", "stipulated"]
    field_path: str
    summary: str


class VerdictEnvelope(StrictModel):
    """Canonical verification verdict output envelope across MCP tools 3 and 8-12."""

    claim_name: str
    status: Literal["certified", "conditional_certified", "refuted", "unsettled", "timeout"]
    indices: DeclaredIndices
    cfs_semantics_mode: SemanticsMode
    given: list[GivenDependency]
    unsettled_reasons: list[str]
    counterexample: CounterexamplePayload | None
    details_json: str


__all__ = [
    "PairWeight",
    "ContrastClass",
    "GradedStandardFS",
    "ClassErrorEntry",
    "FSAssessment",
    "evaluate_fs_standard",
    "TrajectoryBoundT2",
    "PortValueBinding",
    "F1Counterexample",
    "F2TauCounterexample",
    "ExposureDefect",
    "QueryPushforwardCounterexample",
    "NonCircularityDefect",
    "NonVacuityDefect",
    "RelabellingInvarianceError",
    "TimeoutDiagnostic",
    "CounterexamplePayload",
    "GivenDependency",
    "VerdictEnvelope",
]
