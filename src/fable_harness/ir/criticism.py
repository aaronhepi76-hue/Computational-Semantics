"""CriticismIR (K1), ReasonUseRecord, and open-world 3-valued (K2)/(K3) receipt schemas."""

from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field

from fable_harness.ir.base import StrictModel


class CriticismIR(StrictModel):
    """Structured criticism kappa = (z, delta, g, p_delta, E_kappa) for Bearing (K1)."""

    criticism_id: Annotated[str, Field(min_length=1)]
    target_id: Annotated[str, Field(min_length=1)]
    defect_desc: Annotated[str, Field(min_length=1)]
    grounds_desc: Annotated[str, Field(min_length=1)]
    connection_desc: Annotated[str, Field(min_length=1)]
    defect_question_handle: Annotated[str, Field(min_length=1)]
    defect_account_handle: Annotated[str, Field(min_length=1)]


class ReasonUseRecord(StrictModel):
    """Part IX structural-map and connection-reversal record for genuine reason use."""

    criticism_id: Annotated[str, Field(min_length=1)]
    response_event_id: Annotated[str, Field(min_length=1)]
    active_route_id: Annotated[str, Field(min_length=1)]
    role_bindings_preserved: bool
    recoding_invariance_ok: bool
    connection_reversal_sensitive: bool
    produced_after_response: bool

    def is_valid_reason_use(self) -> bool:
        """Return True iff structural mapping holds and is not post-hoc rationalization."""
        return (
            self.role_bindings_preserved
            and self.recoding_invariance_ok
            and self.connection_reversal_sensitive
            and (not self.produced_after_response)
        )


class ClaimLiteral(StrictModel):
    """Flat bounded-polarity literal preventing recursive neg(neg(...)) grounding."""

    polarity: Literal["pos", "neg"]
    claim_id: str


class ReceiptEntry(StrictModel):
    """Open-world 3-valued receipt entry for Clingo RECEIPTS_ASP_CORE."""

    receipt_id: str
    subject_id: str
    claim: ClaimLiteral
    receipt_kind: Literal[
        "pos_leaf",
        "neg_leaf",
        "derived_from",
        "received_leaf",
        "reconstructed_from",
    ]
    scope_kind: Literal["test", "derivation"]
    scope_ref: str
    child_receipt_ids: list[str]
    source_id: str | None
    domain_kind: str | None
    reliability_receipt_id: str | None


class PremiseStatusEntry(StrictModel):
    """Liveness entry Live_s(psi; u) for an essential argument premise."""

    premise_id: str
    live: bool


class ArgumentStandingEntry(StrictModel):
    """Part IX (K2) argument usability record without closed-world falsification."""

    subject_id: str
    arg_id: str
    licensed: bool
    scope_ok: bool
    essential_premises: list[PremiseStatusEntry]


class ImplicationRuleK3(StrictModel):
    """Part IX (K3) Duhem-Quine rule T & B & I => O with confirmed conjunct exemptions."""

    theory_id: str
    background_id: str
    setup_id: str
    observation_claim: ClaimLiteral
    confirmed_components: list[str]


class TrustedSourceContradictionK3(StrictModel):
    """Part IX (K3) testimony contradiction refuting reliable(source, domain) & held_claim."""

    subject_id: str
    held_claim: ClaimLiteral
    source_id: str
    domain_kind: str
    received_receipt_id: str
    reliability_receipt_id: str


__all__ = [
    "CriticismIR",
    "ReasonUseRecord",
    "ClaimLiteral",
    "ReceiptEntry",
    "PremiseStatusEntry",
    "ArgumentStandingEntry",
    "ImplicationRuleK3",
    "TrustedSourceContradictionK3",
]
