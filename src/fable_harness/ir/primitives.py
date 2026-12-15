"""External primitives (Theta, N), ScopeAndNormalLedger, and ordered provenance."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import Annotated, Any, Literal

from pydantic import Field, model_validator

from fable_harness.ir.base import StrictModel, SemanticsMode, ensure_unique_keys
from fable_harness.ir.errors import (
    CFSIRError,
    PostFailureNarrowingError,
    TopologicalCycleError,
)
from fable_harness.ir.question import ScopeExclusion


class CausalEdge(StrictModel):
    """Directed causal precedence edge before_event <_h after_event inside a history."""

    before_event: str
    after_event: str


class ActiveRouteRecord(StrictModel):
    """Part IX active causal route record from input port to operative response event."""

    route_id: str
    event_ids: list[str]
    input_port: str
    operative_result_event: str
    nonconstant_under_contrasts: bool

    @model_validator(mode="after")
    def _validate_active_route(self) -> ActiveRouteRecord:
        if not self.route_id.strip():
            raise CFSIRError(
                "ActiveRouteRecord route_id must be non-empty.",
                details={"route_id": self.route_id},
            )
        if not self.input_port.strip():
            raise CFSIRError(
                f"ActiveRouteRecord {self.route_id!r} input_port must be non-empty.",
                port_id=self.input_port,
                details={"route_id": self.route_id, "input_port": self.input_port},
            )
        if not self.operative_result_event.strip():
            raise CFSIRError(
                f"ActiveRouteRecord {self.route_id!r} operative_result_event must be non-empty.",
                details={
                    "route_id": self.route_id,
                    "operative_result_event": self.operative_result_event,
                },
            )
        if not self.event_ids:
            raise CFSIRError(
                f"ActiveRouteRecord {self.route_id!r} event_ids must be non-empty.",
                details={"route_id": self.route_id},
            )
        for ev in self.event_ids:
            if not ev.strip():
                raise CFSIRError(
                    f"ActiveRouteRecord {self.route_id!r} event_ids entries must be non-empty.",
                    details={"route_id": self.route_id, "event_id": ev},
                )
        ensure_unique_keys(
            self.event_ids,
            label=f"event_id in ActiveRouteRecord {self.route_id!r}",
        )
        if self.operative_result_event not in self.event_ids:
            raise CFSIRError(
                f"ActiveRouteRecord {self.route_id!r} operative_result_event "
                f"{self.operative_result_event!r} must be in event_ids.",
                details={
                    "route_id": self.route_id,
                    "operative_result_event": self.operative_result_event,
                    "event_ids": list(self.event_ids),
                },
            )
        return self


class HistoryRecord(StrictModel):
    """Acyclic causal-precedence history (h, <_h) with active route declarations."""

    history_id: str
    events: list[str]
    precedes: list[CausalEdge]
    active_routes: list[ActiveRouteRecord]

    @model_validator(mode="after")
    def _acyclic_precedence(self) -> HistoryRecord:
        ensure_unique_keys(self.events, label=f"event in HistoryRecord {self.history_id!r}")
        adj: dict[str, list[str]] = {e: [] for e in self.events}
        for edge in self.precedes:
            if edge.before_event not in adj or edge.after_event not in adj:
                raise CFSIRError(
                    f"HistoryRecord {self.history_id!r} edge ({edge.before_event!r} -> "
                    f"{edge.after_event!r}) references unknown event.",
                    details={
                        "history_id": self.history_id,
                        "before_event": edge.before_event,
                        "after_event": edge.after_event,
                    },
                )
            adj[edge.before_event].append(edge.after_event)

        color: dict[str, int] = {e: 0 for e in self.events}

        def dfs(u: str) -> None:
            color[u] = 1
            for v in adj[u]:
                if color[v] == 1:
                    raise TopologicalCycleError(
                        f"Cycle detected in causal precedence of HistoryRecord "
                        f"{self.history_id!r} involving event {v!r}.",
                        details={"history_id": self.history_id, "event": v},
                    )
                if color[v] == 0:
                    dfs(v)
            color[u] = 2

        for ev in self.events:
            if color[ev] == 0:
                dfs(ev)

        ensure_unique_keys(
            [r.route_id for r in self.active_routes],
            label=f"route_id in HistoryRecord {self.history_id!r}",
        )
        event_set = set(self.events)
        for route in self.active_routes:
            if not route.route_id.strip():
                raise CFSIRError(
                    f"HistoryRecord {self.history_id!r} active_route must have non-empty route_id.",
                    details={"history_id": self.history_id, "route_id": route.route_id},
                )
            if not route.input_port.strip():
                raise CFSIRError(
                    f"HistoryRecord {self.history_id!r} active_route {route.route_id!r} "
                    "must have non-empty input_port.",
                    port_id=route.input_port,
                    details={"history_id": self.history_id, "route_id": route.route_id},
                )
            if not route.operative_result_event.strip():
                raise CFSIRError(
                    f"HistoryRecord {self.history_id!r} active_route {route.route_id!r} "
                    "must have non-empty operative_result_event.",
                    details={"history_id": self.history_id, "route_id": route.route_id},
                )
            if not route.event_ids:
                raise CFSIRError(
                    f"HistoryRecord {self.history_id!r} active_route {route.route_id!r} "
                    "must have non-empty event_ids.",
                    details={"history_id": self.history_id, "route_id": route.route_id},
                )
            for ev in route.event_ids:
                if not ev.strip():
                    raise CFSIRError(
                        f"HistoryRecord {self.history_id!r} active_route {route.route_id!r} "
                        "event_ids entries must be non-empty.",
                        details={"history_id": self.history_id, "route_id": route.route_id, "event_id": ev},
                    )
            ensure_unique_keys(
                route.event_ids,
                label=f"event_id in active_route {route.route_id!r}",
            )
            unknown_route_events = [ev for ev in route.event_ids if ev not in event_set]
            if unknown_route_events:
                raise CFSIRError(
                    f"HistoryRecord {self.history_id!r} active_route {route.route_id!r} "
                    f"references unknown events {unknown_route_events}.",
                    details={
                        "history_id": self.history_id,
                        "route_id": route.route_id,
                        "unknown_events": unknown_route_events,
                    },
                )
            if route.operative_result_event not in route.event_ids:
                raise CFSIRError(
                    f"HistoryRecord {self.history_id!r} active_route {route.route_id!r} "
                    f"operative_result_event {route.operative_result_event!r} must be in event_ids.",
                    details={
                        "history_id": self.history_id,
                        "route_id": route.route_id,
                        "operative_result_event": route.operative_result_event,
                    },
                )
            preds = self.predecessors(route.operative_result_event)
            non_preceding = [
                ev for ev in route.event_ids
                if ev != route.operative_result_event and ev not in preds
            ]
            if non_preceding:
                raise CFSIRError(
                    f"HistoryRecord {self.history_id!r} active_route {route.route_id!r} "
                    f"has event(s) {non_preceding} that do not strictly precede "
                    f"operative_result_event {route.operative_result_event!r}.",
                    details={
                        "history_id": self.history_id,
                        "route_id": route.route_id,
                        "operative_result_event": route.operative_result_event,
                        "non_preceding_events": non_preceding,
                    },
                )

        return self

    def predecessors(self, event: str) -> set[str]:
        """Return all transitive predecessors {xi in events : xi <_h event}."""
        if event not in self.events:
            return set()
        rev: dict[str, list[str]] = {e: [] for e in self.events}
        for edge in self.precedes:
            rev[edge.after_event].append(edge.before_event)
        visited: set[str] = set()
        stack = list(rev[event])
        while stack:
            cur = stack.pop()
            if cur not in visited:
                visited.add(cur)
                stack.extend(rev[cur])
        return visited

    def is_strict_predecessor(self, before_event: str, after_event: str) -> bool:
        """Return True iff before_event <_h after_event holds transitively."""
        return before_event in self.predecessors(after_event)


class OccurrenceThetaRecord(StrictModel):
    """External physical occurrence interpretation Org_{l, beta}(o)."""

    occ_id: str
    production_org_id: str
    current_org_id: str
    grain_l: str
    boundary_beta: str
    continuity_omega: str
    provenance_source: Literal["theta_given", "stipulated"]


class SelectionThetaRecord(StrictModel):
    """External selection-episode record for Part IV Selected provenance."""

    transport_id: str
    population_id: str
    population_members: list[str]
    variation_op_desc: str
    history_pairs: list[tuple[str, str]]
    retention_cond_desc: str
    history_represents_t_H_rho: bool
    retention_depended_on_tracking: bool
    feedback_reactive: bool
    time_index: int | None

    @model_validator(mode="after")
    def _reactive_requires_time_index(self) -> SelectionThetaRecord:
        if self.feedback_reactive and self.time_index is None:
            raise CFSIRError(
                f"SelectionThetaRecord for transport {self.transport_id!r} has "
                "feedback_reactive=True and requires a non-null time_index (CFS-S09).",
                details={"transport_id": self.transport_id},
            )
        return self


class ConstructionWitness(StrictModel):
    """External construction witness for Part IV Constructed provenance."""

    episode_id: str
    transport_id: str
    carrier_occ_id: str
    owner_system_id: str
    delimiter_event_e: str
    controlled_processes: list[str]
    incoming_carriers: list[str]
    bindings_constructed: list[str]
    resulting_representation: str
    target_available_to_critic: bool
    non_transfer_witness: str
    inside_boundary_beta: bool
    nontrivial_binding_beyond_slot_fill: bool
    provenance_source: Literal["theta_given", "stipulated"]


class InductionThetaRecord(StrictModel):
    """External induction-episode record inheriting builder provenance."""

    transport_id: str
    builder_id: str
    builder_provenance: Literal["selected", "constructed"]
    carrier_history_events: list[str]
    provenance_source: Literal["theta_given", "stipulated"]


class DeploymentRecord(StrictModel):
    """External deployment and (CT1) retention record for RepSet_{<e}."""

    system_id: str
    content_id: str
    state_xi: str
    use_task_U: str
    retained_under_CT1: bool
    exec_nonempty_on_all_legitimate_inputs: bool
    domain_nonempty: bool
    provenance_source: Literal["theta_given", "stipulated"]


class ThetaInterface(StrictModel):
    """Strictly external physical module primitive Theta."""

    occurrences: list[OccurrenceThetaRecord]
    histories: list[HistoryRecord]
    selection_episodes: list[SelectionThetaRecord]
    construction_witnesses: list[ConstructionWitness]
    induction_episodes: list[InductionThetaRecord]
    deployments: list[DeploymentRecord]


class NormativeTuple(StrictModel):
    """External normative tuple (action, context, reason, value) in N."""

    action: str
    context: str
    reason: str
    value: str


class NormativeInterface(StrictModel):
    """Strictly external normative relation N <= Act x K x Rsn x V_A."""

    relation_id: str
    tuples: list[NormativeTuple]
    provenance_source: Literal["normative_given", "stipulated"]

    @model_validator(mode="after")
    def _nonempty_relation_id(self) -> NormativeInterface:
        if not self.relation_id:
            raise CFSIRError("NormativeInterface relation_id must be non-empty.")
        return self


class DeclaredIndices(StrictModel):
    """Declared claim indices (l, beta, Omega, contract_id, standard_or_metric)."""

    grain_l: Annotated[str, Field(min_length=1)]
    boundary_beta: Annotated[str, Field(min_length=1)]
    continuity_omega: Annotated[str, Field(min_length=1)]
    contract_id: Annotated[str, Field(min_length=1)]
    standard_or_metric: str | None


class ScopeLedgerEntry(StrictModel):
    """Append-only ledger snapshot recording contract scope and preceding failure events."""

    entry_id: Annotated[str, Field(min_length=1)]
    timestamp_event: Annotated[str, Field(min_length=1)]
    indices: DeclaredIndices
    contract_pairs: list[tuple[str, str]]
    scope_exclusions: list[ScopeExclusion]
    normal_conditions_desc: str
    failure_events_preceding: list[str]


LedgerTransitionStatus = Literal[
    "CONSISTENT",
    "NEW_INDEX_CLAIM",
    "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING",
]


def scope_exclusion_key(
    exclusions: Sequence[ScopeExclusion],
) -> tuple[tuple[str, str, str], ...]:
    """Sorted (edit_id, reason_kind, rationale) triples of the stated scope exclusions."""
    return tuple(sorted((se.edit_id, se.reason_kind, se.rationale) for se in exclusions))


def classify_ledger_transition(
    prior: ScopeLedgerEntry,
    new: ScopeLedgerEntry,
) -> LedgerTransitionStatus:
    """Classify a transition from prior to new ScopeLedgerEntry under the post-failure guard."""
    narrowed = bool(set(prior.contract_pairs) - set(new.contract_pairs))
    if not narrowed:
        if (
            new.failure_events_preceding
            and new.indices.contract_id == prior.indices.contract_id
            and scope_exclusion_key(new.scope_exclusions) != scope_exclusion_key(prior.scope_exclusions)
        ):
            return "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING"
        return "CONSISTENT"
    if new.indices.contract_id == prior.indices.contract_id:
        return "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING"
    return "NEW_INDEX_CLAIM"


class ScopeAndNormalLedger:
    """Append-only ledger enforcing post-failure contract narrowing hygiene."""

    def __init__(self, entries: Sequence[ScopeLedgerEntry] | None = None) -> None:
        self._entries: list[ScopeLedgerEntry] = []
        if entries is not None:
            for entry in entries:
                self.append(entry)

    @property
    def entries(self) -> list[ScopeLedgerEntry]:
        """Return deep copy of recorded ledger entries."""
        return [e.model_copy(deep=True) for e in self._entries]

    def evaluate_append(self, new_entry: ScopeLedgerEntry) -> LedgerTransitionStatus:
        """Classify appending new_entry against all prior ledger entries without mutating."""
        if not self._entries:
            return "CONSISTENT"

        saw_new_index_claim = False
        for prior in self._entries:
            status = classify_ledger_transition(prior, new_entry)
            if status == "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING":
                return "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING"
            if status == "NEW_INDEX_CLAIM":
                saw_new_index_claim = True
        return "NEW_INDEX_CLAIM" if saw_new_index_claim else "CONSISTENT"

    def append(self, new_entry: ScopeLedgerEntry) -> Literal["CONSISTENT", "NEW_INDEX_CLAIM"]:
        """Validate and append new_entry, raising PostFailureNarrowingError on illegal narrowing."""
        if any(e.entry_id == new_entry.entry_id for e in self._entries):
            raise CFSIRError(
                f"Duplicate ScopeLedgerEntry entry_id {new_entry.entry_id!r}.",
                details={"entry_id": new_entry.entry_id},
            )
        status = self.evaluate_append(new_entry)
        if status == "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING":
            raise PostFailureNarrowingError(
                f"NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING: entry {new_entry.entry_id!r} "
                f"narrows contract_pairs or changes the stated scope after failure events {new_entry.failure_events_preceding} "
                f"while reusing contract_id {new_entry.indices.contract_id!r}. Assign a distinct "
                "new contract_id in DeclaredIndices.",
                details={
                    "entry_id": new_entry.entry_id,
                    "contract_id": new_entry.indices.contract_id,
                    "failure_events_preceding": list(new_entry.failure_events_preceding),
                },
            )
        if status == "NEW_INDEX_CLAIM":
            for prior in self._entries:
                if (
                    bool(set(prior.contract_pairs) - set(new_entry.contract_pairs))
                    and new_entry.indices.contract_id == prior.indices.contract_id
                ):
                    raise PostFailureNarrowingError(
                        f"Narrowing contract_pairs from prior entry {prior.entry_id!r} requires "
                        f"a distinct new contract_id (got {new_entry.indices.contract_id!r}).",
                        details={
                            "prior_entry_id": prior.entry_id,
                            "entry_id": new_entry.entry_id,
                            "contract_id": new_entry.indices.contract_id,
                        },
                    )
        self._entries.append(new_entry.model_copy(deep=True))
        return status


def evaluate_provenance(
    transport_id: str,
    theta: ThetaInterface | None,
    declared_transport_ids: Iterable[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    *,
    accidental_transport_ids: Iterable[str] = (),
) -> dict[str, Any]:
    """Evaluate Part IV ordered provenance: Sel -> Con -> Ind -> Dec -> Acc -> unsettled."""
    if theta is None:
        return {
            "provenance": "unsettled",
            "directed": False,
            "reason": "ThetaInterface is missing; physical history cannot be recovered.",
        }

    # 1. Selected
    for sel in theta.selection_episodes:
        if sel.transport_id == transport_id:
            if sel.history_represents_t_H_rho:
                continue
            return {
                "provenance": "Selected",
                "directed": sel.retention_depended_on_tracking,
                "feedback_time_indexed": (not sel.feedback_reactive) or (sel.time_index is not None),
                "feedback_reactive": sel.feedback_reactive,
                "time_index": sel.time_index,
                "population_id": sel.population_id,
                "provenance_source": "theta_given",
            }

    # 2. Constructed
    for cw in theta.construction_witnesses:
        if cw.transport_id == transport_id:
            if (
                cw.target_available_to_critic
                and cw.inside_boundary_beta
                and cw.nontrivial_binding_beyond_slot_fill
            ):
                return {
                    "provenance": "Constructed",
                    "directed": True,
                    "witness_id": cw.episode_id,
                    "owner_system_id": cw.owner_system_id,
                    "provenance_source": cw.provenance_source,
                }

    # 3. Induced
    for ind in theta.induction_episodes:
        if ind.transport_id == transport_id:
            kind = "Selected-Induced" if ind.builder_provenance == "selected" else "Constructed-Induced"
            return {
                "provenance": kind,
                "directed": False,
                "builder": ind.builder_id,
                "builder_provenance": ind.builder_provenance,
                "carrier_history_events": list(ind.carrier_history_events),
                "provenance_source": ind.provenance_source,
            }

    # 4. Declared
    if transport_id in set(declared_transport_ids):
        return {
            "provenance": "Declared",
            "directed": False,
            "blocks_g_ek_r": True,
            "provenance_source": "stipulated",
        }

    # 5. Accidental
    if transport_id in set(accidental_transport_ids):
        return {
            "provenance": "Accidental",
            "directed": False,
            "represents": False,
            "provenance_source": "theta_given",
        }

    # 6. Unsettled
    return {
        "provenance": "unsettled",
        "directed": False,
        "reason": (
            f"No provenance episode found in ThetaInterface or declared_transport_ids "
            f"for {transport_id!r} (mode={cfs_semantics_mode})."
        ),
    }


class ObligationOutcomeEntry(StrictModel):
    """Per-obligation before/after outcome record for (P) and conditional (EK)."""

    obligation_id: Annotated[str, Field(min_length=1)]
    before_satisfied: bool
    after_satisfied: bool
    is_epistemic: bool


__all__ = [
    "CausalEdge",
    "ActiveRouteRecord",
    "HistoryRecord",
    "OccurrenceThetaRecord",
    "SelectionThetaRecord",
    "ConstructionWitness",
    "InductionThetaRecord",
    "DeploymentRecord",
    "ThetaInterface",
    "NormativeTuple",
    "NormativeInterface",
    "DeclaredIndices",
    "ScopeLedgerEntry",
    "LedgerTransitionStatus",
    "classify_ledger_transition",
    "ScopeAndNormalLedger",
    "evaluate_provenance",
    "ObligationOutcomeEntry",
]
