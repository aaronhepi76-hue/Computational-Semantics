"""Normative 12-tool MCP input/output schemas, tool registry, and phase schedule."""

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field

from fable_harness.ir.base import StrictModel, SemanticsMode
from fable_harness.ir.criticism import (
    ArgumentStandingEntry,
    ImplicationRuleK3,
    ReceiptEntry,
    TrustedSourceContradictionK3,
)
from fable_harness.ir.organization import AlgebraicReparamDecl, OrganizationIR
from fable_harness.ir.primitives import (
    ConstructionWitness,
    NormativeInterface,
    ObligationOutcomeEntry,
    ScopeLedgerEntry,
    ThetaInterface,
)
from fable_harness.ir.question import QueryAST, ScopeExclusion
from fable_harness.ir.transport import TransportIR
from fable_harness.ir.verdicts import GradedStandardFS, TrajectoryBoundT2, VerdictEnvelope


class ToolHandleOutput(StrictModel):
    """Canonical handle-issuing output for MCP registration and analysis tools."""

    handle: str
    is_error: bool
    summary: str
    echo_json: str


class ReplayLogEntry(StrictModel):
    """Deterministic JSONL audit log entry emitted on every MCP tool invocation."""

    seq_no: Annotated[int, Field(ge=0)]
    timestamp_utc: Annotated[str, Field(min_length=1)]
    tool_name: Annotated[str, Field(min_length=1)]
    cfs_semantics_mode: SemanticsMode
    input_sha256: Annotated[str, Field(min_length=64, max_length=64)]
    input_payload_json: str
    output_sha256: Annotated[str, Field(min_length=64, max_length=64)]
    output_handle: str
    verdict_status: Literal[
        "handle_ok",
        "certified",
        "conditional_certified",
        "refuted",
        "unsettled",
        "timeout",
        "tool_error",
    ]
    is_error: bool
    random_seed: int | None
    runtime_versions: str


class RegisterThetaInput(StrictModel):
    """Tool 1 input: ingest external physical module Theta."""

    theta: ThetaInterface


class RegisterNormativeInput(StrictModel):
    """Tool 2 input: ingest external normative relation N."""

    normative: NormativeInterface


class DeclareIndicesInput(StrictModel):
    """Tool 3 input: declare indices, ScopeLedgerEntry, standards, and reparameterizations."""

    ledger_entry: ScopeLedgerEntry
    prior_entries: list[ScopeLedgerEntry]
    graded_standard: GradedStandardFS | None
    trajectory_bound: TrajectoryBoundT2 | None
    reparameterizations: list[AlgebraicReparamDecl]


class DefineOrganizationInput(StrictModel):
    """Tool 4 input: register OrganizationIR D and algebraic reparameterizations."""

    organization: OrganizationIR
    reparameterizations: list[AlgebraicReparamDecl]


class DeriveRolesInput(StrictModel):
    """Tool 5 input: derive IsInput, IsDownstream, IsOutput, and IsObservation."""

    org_handle: str
    contract_pairs: Annotated[list[tuple[str, str]], Field(min_length=1)]
    use_interventional_masking: bool
    cfs_semantics_mode: SemanticsMode


class PoseQuestionInput(StrictModel):
    """Tool 6 input: register CFS Part III question p = (D, C, b_0, Q, O_p, rho_p)."""

    org_handle: str
    question_id: str
    baseline_boundary: str
    contract_pairs: Annotated[list[tuple[str, str]], Field(min_length=1)]
    scope_exclusions: list[ScopeExclusion]
    query: QueryAST
    obligations_O: list[str]
    contract_provenance: Literal["declared", "selected", "constructed", "induced"]
    cfs_semantics_mode: SemanticsMode


class ProposeAccountInput(StrictModel):
    """Tool 7 input: propose explanatory account E = (E, p, t, Gamma)."""

    question_handle: str
    model_org: OrganizationIR
    transport: TransportIR
    active_gamma: Annotated[list[str], Field(min_length=1)]
    subnetwork_background: list[str]
    assembly_background: list[str]
    boundary_ans_ports_e: list[str]
    author_boundary_tag: Literal["inside_beta", "outside_beta"]
    cfs_semantics_mode: SemanticsMode


class CheckAccountInput(StrictModel):
    """Tool 8 input: verify (F1), (F2)+tau, (A), NC++, NonVacuous, and metamorphic gate."""

    account_handle: str
    ledger_handle: str
    run_metamorphic_relabelling_trials: Annotated[int, Field(ge=0, le=200)]
    per_call_timeout_ms: Annotated[int, Field(ge=100, le=60000)]
    per_loop_timeout_ms: Annotated[int, Field(ge=100, le=300000)]


class CheckSupportInput(StrictModel):
    """Tool 9 input: evaluate Part VI (S), (B), (D), Pres(F), and open-world receipts."""

    account_handle: str
    subnetwork_background: list[str]
    assembly_background: list[str]
    organization_edits_V_handles: list[str]
    additional_job_question_handles: list[str]
    receipts: list[ReceiptEntry]
    argument_standings: list[ArgumentStandingEntry]
    k3_implications: list[ImplicationRuleK3]
    k3_source_contradictions: list[TrustedSourceContradictionK3]


class ComposeTransportsInput(StrictModel):
    """Tool 10 input: compose t' o t with Derivation 11 and Account checks."""

    first_account_handle: str
    second_transport: TransportIR
    second_model_org: OrganizationIR
    second_active_gamma: Annotated[list[str], Field(min_length=1)]
    second_subnetwork_background: list[str]
    second_assembly_background: list[str]
    cfs_semantics_mode: SemanticsMode
    first_ledger_handle: str
    second_ledger_handle: str


class RecordConstructionWitnessInput(StrictModel):
    """Tool 11 input: evaluate ordered provenance, relay test, (New), (G), (P), and (EK)."""

    theta_handle: str
    witness: ConstructionWitness
    target_system_id: str
    history_id: str
    content_kind: Literal["organization", "transport", "contract"]
    question_handle: str
    account_handle: str
    protected_P: list[str]
    state_xi: str
    state_xi_prime: str
    obligation_outcomes: list[ObligationOutcomeEntry]
    source_org_handle: str
    encoded_pairs: list[tuple[str, str]]
    unencoded_pairs: list[tuple[str, str]]
    prior_candidate_handles: list[str]
    cfs_semantics_mode: SemanticsMode


class SubmitCriticismInput(StrictModel):
    """Tool 12 input: evaluate (K1) Bearing and Clingo (K2)/(K3) open-world receipts."""

    criticism_id: str
    target_id: str
    defect_desc: str
    grounds_desc: str
    connection_desc: str
    defect_question_handle: str
    defect_account_handle: str
    receipts: list[ReceiptEntry]
    argument_standings: list[ArgumentStandingEntry]
    k3_implications: list[ImplicationRuleK3]
    k3_source_contradictions: list[TrustedSourceContradictionK3]


MCP_TOOLS: dict[str, tuple[type[StrictModel], type[StrictModel]]] = {
    "register_theta_inputs": (RegisterThetaInput, ToolHandleOutput),
    "register_normative_relation": (RegisterNormativeInput, ToolHandleOutput),
    "declare_indices": (DeclareIndicesInput, VerdictEnvelope),
    "define_organization": (DefineOrganizationInput, ToolHandleOutput),
    "derive_roles": (DeriveRolesInput, ToolHandleOutput),
    "pose_question": (PoseQuestionInput, ToolHandleOutput),
    "propose_account": (ProposeAccountInput, ToolHandleOutput),
    "check_account": (CheckAccountInput, VerdictEnvelope),
    "check_support": (CheckSupportInput, VerdictEnvelope),
    "compose_transports": (ComposeTransportsInput, VerdictEnvelope),
    "record_construction_witness": (RecordConstructionWitnessInput, VerdictEnvelope),
    "submit_criticism": (SubmitCriticismInput, VerdictEnvelope),
}

MCP_PHASE_SCHEDULE: dict[str, list[str]] = {
    "phase_a": [
        "register_theta_inputs",
        "register_normative_relation",
        "declare_indices",
    ],
    "phase_b": [
        "define_organization",
        "derive_roles",
    ],
    "phase_c": [
        "pose_question",
    ],
    "phase_d_propose": [
        "propose_account",
    ],
    "phase_d_check": [
        "check_account",
    ],
    "phase_e_evaluate": [
        "check_support",
        "record_construction_witness",
        "submit_criticism",
    ],
    "phase_e_compose": [
        "compose_transports",
    ],
}


__all__ = [
    "ToolHandleOutput",
    "ReplayLogEntry",
    "RegisterThetaInput",
    "RegisterNormativeInput",
    "DeclareIndicesInput",
    "DefineOrganizationInput",
    "DeriveRolesInput",
    "PoseQuestionInput",
    "ProposeAccountInput",
    "CheckAccountInput",
    "CheckSupportInput",
    "ComposeTransportsInput",
    "RecordConstructionWitnessInput",
    "SubmitCriticismInput",
    "MCP_TOOLS",
    "MCP_PHASE_SCHEDULE",
]
