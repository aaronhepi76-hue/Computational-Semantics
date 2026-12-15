"""Structured exception hierarchy for CFS-IR validation and compilation."""

from __future__ import annotations

from typing import Any


class CFSIRError(ValueError):
    """Base error for CFS-IR structural, algebraic, and fragment violations."""

    def __init__(
        self,
        message: str,
        *,
        node_idx: int | None = None,
        comp_id: str | None = None,
        port_id: str | None = None,
        edit_id: str | None = None,
        boundary_id: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.node_idx = node_idx
        self.comp_id = comp_id
        self.port_id = port_id
        self.edit_id = edit_id
        self.boundary_id = boundary_id
        self.details: dict[str, Any] = dict(details) if details is not None else {}


class StaleCompiledOrgError(CFSIRError):
    """Raised when a CompiledOrg's organization no longer matches the fingerprint taken at compilation."""


class TopologicalCycleError(CFSIRError):
    """Raised when an ExprDAG or HistoryRecord violates topological acyclicity."""


class EmptyDomainError(CFSIRError):
    """Raised when a declared port domain X_v is empty."""


class FootprintViolationError(CFSIRError):
    """Raised when an expression or port map reads a port outside its declared footprint."""


class FragmentViolationError(CFSIRError):
    """Raised when a sort, ground value, operator, or relation violates fragment discipline."""


class AssociativityError(CFSIRError):
    """Raised when an organization edit composition table violates identity or Kleene associativity."""


class PortSetCylinderError(CFSIRError):
    """Raised when a port-setting edit relation is not a pure cylinder over its target port."""


class ReportingEditInvarianceError(CFSIRError):
    """Raised when a reporting edit alters the source port or fails to alter the reported port."""


class BoundaryBaselineClosureError(CFSIRError):
    """Raised when a contract violates boundary-baseline closure (a, b) in C => (1, b) in C."""


class PostFailureNarrowingError(CFSIRError):
    """Raised when post-failure contract narrowing reuses an existing contract_id."""

    error_code: str = "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING"


__all__ = [
    "CFSIRError",
    "StaleCompiledOrgError",
    "TopologicalCycleError",
    "EmptyDomainError",
    "FootprintViolationError",
    "FragmentViolationError",
    "AssociativityError",
    "PortSetCylinderError",
    "ReportingEditInvarianceError",
    "BoundaryBaselineClosureError",
    "PostFailureNarrowingError",
]
