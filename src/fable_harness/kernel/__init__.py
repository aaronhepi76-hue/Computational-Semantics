"""Z3 and Clingo symbolic verification kernel package."""

from __future__ import annotations

from fable_harness.kernel.algebra_checks import (
    check_boundary_baseline_closure,
    check_exposure_completeness,
    diagnose_background_placement,
    extract_minimal_unsat_core,
    resolve_axiom_bridge_comps,
    validate_and_echo_organization,
    validate_static_and_algebra,
)
from fable_harness.kernel.f1_portfolio import (
    DomainKind,
    KernelResourceCaps,
    check_f1_single_subset,
    classify_f1_domain,
    compile_port_map_for_env,
    connected_clusters_gamma,
    ensure_shared_context,
    extract_minimal_failing_subset,
    verify_f1_portfolio,
)
from fable_harness.kernel.f2_a_nc_nv import (
    IdentifiabilityReport,
    QRangeEntry,
    QRangeResult,
    check_account,
    check_dual_metamorphic,
    check_f2_and_tau,
    check_identifiability,
    check_query_fidelity,
    check_semantic_noncircularity,
    compute_effective_component_ports,
    compute_qrange,
    eval_noncircular,
    eval_nonvacuous,
)
from fable_harness.kernel.roles import (
    DerivedRolesResult,
    derive_roles,
    infer_respect,
    projections_equal,
)
from fable_harness.kernel.z3_compiler import CompiledOrg

__all__ = [
    "CompiledOrg",
    "validate_static_and_algebra",
    "check_boundary_baseline_closure",
    "check_exposure_completeness",
    "diagnose_background_placement",
    "extract_minimal_unsat_core",
    "resolve_axiom_bridge_comps",
    "validate_and_echo_organization",
    "DerivedRolesResult",
    "projections_equal",
    "derive_roles",
    "infer_respect",
    "KernelResourceCaps",
    "DomainKind",
    "ensure_shared_context",
    "compile_port_map_for_env",
    "connected_clusters_gamma",
    "classify_f1_domain",
    "check_f1_single_subset",
    "extract_minimal_failing_subset",
    "verify_f1_portfolio",
    "QRangeEntry",
    "QRangeResult",
    "IdentifiabilityReport",
    "check_f2_and_tau",
    "check_query_fidelity",
    "check_semantic_noncircularity",
    "compute_effective_component_ports",
    "compute_qrange",
    "eval_noncircular",
    "eval_nonvacuous",
    "check_account",
    "check_identifiability",
    "check_dual_metamorphic",
]
