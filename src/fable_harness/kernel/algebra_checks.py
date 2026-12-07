"""Static, algebraic, Z3 cylinder/reporting checks, and exposure completeness gate."""

from __future__ import annotations

from collections.abc import Sequence
import itertools
import json
import time
from typing import Any

import z3

from fable_harness.ir.base import SemanticsMode
from fable_harness.ir.errors import (
    AssociativityError,
    BoundaryBaselineClosureError,
    CFSIRError,
    EmptyDomainError,
    FragmentViolationError,
    PortSetCylinderError,
    ReportingEditInvarianceError,
)
from fable_harness.ir.mcp_schemas import DefineOrganizationInput, ToolHandleOutput
from fable_harness.ir.organization import (
    AlgebraicReparamDecl,
    EditCompDeleteTag,
    EditCompositeTag,
    EditIdentityTag,
    EditPortSetTag,
    EditReportingTag,
    OrganizationIR,
)
from fable_harness.ir.schema_adapters import compute_ir_handle
from fable_harness.ir.transport import TransportIR
from fable_harness.ir.verdicts import ExposureDefect
from fable_harness.kernel.z3_compiler import CompiledOrg, _z3_and, _z3_or


def _invalidate_shared_solver_state(co: CompiledOrg) -> None:
    for attr in ("_shared_qf_solver", "_shared_qf_solver_2"):
        if hasattr(co, attr):
            delattr(co, attr)


def _safe_pop_shared(co: CompiledOrg, sol: z3.Solver) -> None:
    try:
        sol.pop()
        if sol.num_scopes() != 0:
            _invalidate_shared_solver_state(co)
    except BaseException:
        _invalidate_shared_solver_state(co)
        raise


def validate_static_and_algebra(
    org: OrganizationIR,
    reparameterizations: list[AlgebraicReparamDecl] | None = None,
    baseline_boundary: str | None = None,
    timeout_ms: int = 3000,
) -> CompiledOrg:
    """Compile OrganizationIR and enforce domain, monoid, cylinder, and reporting invariants."""
    eff_timeout_ms = max(1, int(timeout_ms))
    co = CompiledOrg(org, reparameterizations=reparameterizations)

    if baseline_boundary is not None and baseline_boundary not in org.boundaries:
        raise CFSIRError(
            f"baseline_boundary {baseline_boundary!r} not found in organization boundaries {org.boundaries}.",
            boundary_id=baseline_boundary,
        )

    # 1. Eagerly compile all declared relation entries to catch footprint/fragment/sort errors.
    for rel in org.relations:
        co.compile_relation_spec(rel.comp_id, rel.spec)

    id_e = org.identity_edit
    for b in org.boundaries:
        for comp in org.components:
            co.compile_component_rel(comp.comp_id, id_e, b)

    # 2. Verify every declared algebraic reparameterization auxiliary port exists.
    for rep in co.reparameterizations:
        if rep.auxiliary_port_id not in co.ports:
            raise FragmentViolationError(
                f"AlgebraicReparamDecl auxiliary_port_id {rep.auxiliary_port_id!r} "
                "does not exist in organization ports.",
                port_id=rep.auxiliary_port_id,
            )

    has_bv = any(z3.is_bv(v) for pid in co.port_order for v in co.port_vars[pid])
    s_shared: z3.Solver | None = None
    if not has_bv:
        s_shared = z3.Solver(ctx=co.ctx)
        s_shared.set("timeout", eff_timeout_ms)
        setattr(co, "_shared_qf_solver", s_shared)

    def _solve_clauses(clauses: Sequence[z3.BoolRef]) -> z3.CheckSatResult:
        nonlocal s_shared
        if s_shared is not None:
            dirty = False
            try:
                if s_shared.num_scopes() != 0:
                    dirty = True
            except Exception:
                dirty = True
            if dirty:
                _invalidate_shared_solver_state(co)
                s_shared = z3.Solver(ctx=co.ctx)
                s_shared.set("timeout", eff_timeout_ms)
                setattr(co, "_shared_qf_solver", s_shared)
            pushed = False
            try:
                try:
                    s_shared.push()
                    pushed = True
                except BaseException:
                    _invalidate_shared_solver_state(co)
                    s_shared = None
                    raise
                for clause in clauses:
                    s_shared.add(clause)
                return s_shared.check()
            finally:
                if pushed and s_shared is not None:
                    _safe_pop_shared(co, s_shared)
        s = z3.Solver(ctx=co.ctx)
        s.set("timeout", eff_timeout_ms)
        for clause in clauses:
            s.add(clause)
        return s.check()

    # 3. Per-port Z3 domain nonemptiness (X_v != empty).
    for p in org.ports:
        res = _solve_clauses([co.domain_constraint_for_port(p.port_id)])
        if res == z3.unknown:
            raise TimeoutError(
                f"Z3 returned unknown checking domain nonemptiness for port {p.port_id!r}."
            )
        if res != z3.sat:
            raise EmptyDomainError(
                f"Domain for port {p.port_id!r} is empty or unsolvable (Z3 returned {res}).",
                port_id=p.port_id,
            )

    # 4. Identity edit & Kleene partial associativity across A^3.
    if co.edits[id_e].repl or not isinstance(co.edits[id_e].edit_tag, EditIdentityTag):
        raise AssociativityError(
            f"identity_edit {id_e!r} must use EditIdentityTag with repl == [].",
            edit_id=id_e,
        )

    for e in org.edits:
        if (id_e, e.edit_id) in co.compose_map and co.compose_map[(id_e, e.edit_id)] != e.edit_id:
            raise AssociativityError(
                f"Identity composition law violated: ({id_e!r} o {e.edit_id!r}) = "
                f"{co.compose_map[(id_e, e.edit_id)]!r}, expected {e.edit_id!r}.",
                edit_id=e.edit_id,
            )
        if (e.edit_id, id_e) in co.compose_map and co.compose_map[(e.edit_id, id_e)] != e.edit_id:
            raise AssociativityError(
                f"Identity composition law violated: ({e.edit_id!r} o {id_e!r}) = "
                f"{co.compose_map[(e.edit_id, id_e)]!r}, expected {e.edit_id!r}.",
                edit_id=e.edit_id,
            )

    def _comp(a2: str, a1: str) -> str | None:
        if a2 == id_e:
            return a1
        if a1 == id_e:
            return a2
        return co.compose_map.get((a2, a1))

    e_ids = [e.edit_id for e in org.edits]
    for a3, a2, a1 in itertools.product(e_ids, e_ids, e_ids):
        c32 = _comp(a3, a2)
        c21 = _comp(a2, a1)
        if c32 is not None and c21 is not None:
            left = _comp(c32, a1)
            right = _comp(a3, c21)
            if left != right:
                raise AssociativityError(
                    f"Kleene partial associativity failed on ({a3!r}, {a2!r}, {a1!r}): "
                    f"({a3!r} o {a2!r}) o {a1!r} = {left!r} != {a3!r} o ({a2!r} o {a1!r}) = {right!r}.",
                    edit_id=a3,
                    details={
                        "triple": [a3, a2, a1],
                        "left": left,
                        "right": right,
                    },
                )

    # 5. Z3 pure-cylinder verification for EditPortSetTag (and single/multi-port component sub-tags).
    port_set_cylinders: list[tuple[str, str, bool]] = []

    def _verify_component_cylinders(
        edit_id: str,
        comp_id: str,
        tags: Sequence[EditPortSetTag],
        b: str,
    ) -> None:
        if comp_id not in co.comps:
            raise PortSetCylinderError(
                f"PortSet edit {edit_id!r} references unknown component {comp_id!r}.",
                edit_id=edit_id,
                comp_id=comp_id,
                port_id=tags[0].port_id,
                boundary_id=b,
            )
        fp = co.comps[comp_id].footprint
        for tag in tags:
            if tag.port_id not in fp:
                raise PortSetCylinderError(
                    f"PortSet edit {edit_id!r} target port {tag.port_id!r} not in footprint of {comp_id!r} ({fp}).",
                    edit_id=edit_id,
                    comp_id=comp_id,
                    port_id=tag.port_id,
                    boundary_id=b,
                )
        rel_expr = co.compile_component_rel(comp_id, edit_id, b)
        target_conj = _z3_and(
            co.ctx,
            [
                _z3_or(co.ctx, [co.eq_port_val(tag.port_id, tv) for tv in tag.target_values])
                for tag in tags
            ],
        )
        fp_dom = _z3_and(co.ctx, [co.domain_constraint_for_port(pid) for pid in fp])
        res = _solve_clauses([fp_dom, rel_expr != target_conj])
        if res == z3.unknown:
            raise TimeoutError(
                f"Z3 returned unknown verifying PortSet cylinder for edit {edit_id!r} "
                f"on component {comp_id!r} at boundary {b!r}."
            )
        if res != z3.unsat:
            tag_ports = {tag.port_id for tag in tags}
            other_ports = [op for op in fp if op not in tag_ports]
            target_ports_desc = (
                f"{tags[0].port_id!r}" if len(tags) == 1 else repr(sorted(tag_ports))
            )
            raise PortSetCylinderError(
                f"PortSet edit {edit_id!r} on component {comp_id!r} at boundary {b!r} is NOT a pure "
                f"cylinder over {target_ports_desc} (conjoins/restricts {other_ports}; Z3={res}).",
                edit_id=edit_id,
                comp_id=comp_id,
                port_id=tags[0].port_id,
                boundary_id=b,
                details={
                    "target_ports": sorted(tag_ports),
                    "other_ports": other_ports,
                    "z3_result": str(res),
                },
            )

    for e in org.edits:
        if isinstance(e.edit_tag, EditPortSetTag):
            tag = e.edit_tag
            if e.repl != [tag.assigned_comp_id]:
                raise PortSetCylinderError(
                    f"PortSet edit {e.edit_id!r} must have repl == [{tag.assigned_comp_id!r}], got {e.repl}.",
                    edit_id=e.edit_id,
                    comp_id=tag.assigned_comp_id,
                    port_id=tag.port_id,
                )
            for b in org.boundaries:
                _verify_component_cylinders(e.edit_id, tag.assigned_comp_id, [tag], b)
                port_set_cylinders.append((e.edit_id, b, True))
        elif isinstance(e.edit_tag, EditCompositeTag):
            ps_by_comp: dict[str, list[EditPortSetTag]] = {}
            non_ps_comps: set[str] = set()
            for st in e.edit_tag.sub_tags:
                if isinstance(st, EditPortSetTag):
                    ps_by_comp.setdefault(st.assigned_comp_id, []).append(st)
                elif isinstance(st, EditReportingTag):
                    non_ps_comps.add(st.reporting_comp_id)
                elif isinstance(st, EditCompDeleteTag):
                    non_ps_comps.update(st.deleted_comp_ids)
            for cid, ps_tags in ps_by_comp.items():
                if cid not in e.repl:
                    raise PortSetCylinderError(
                        f"Composite edit {e.edit_id!r} port_set sub-tag component {cid!r} "
                        f"missing from repl {e.repl}.",
                        edit_id=e.edit_id,
                        comp_id=cid,
                        port_id=ps_tags[0].port_id,
                    )
            ps_comp_items = [
                (cid, ps_tags)
                for cid, ps_tags in ps_by_comp.items()
                if cid not in non_ps_comps
            ]
            if ps_comp_items:
                for b in org.boundaries:
                    for cid, ps_tags in ps_comp_items:
                        _verify_component_cylinders(e.edit_id, cid, ps_tags, b)
                    port_set_cylinders.append((e.edit_id, b, True))

    # 6. EditReportingTag invariance verification across boundaries.
    reporting_edits: list[tuple[str, EditReportingTag]] = []
    for e in org.edits:
        if isinstance(e.edit_tag, EditReportingTag):
            reporting_edits.append((e.edit_id, e.edit_tag))
        elif isinstance(e.edit_tag, EditCompositeTag):
            set_ports_in_e = {
                st.port_id for st in e.edit_tag.sub_tags if isinstance(st, EditPortSetTag)
            }
            for st in e.edit_tag.sub_tags:
                if isinstance(st, EditReportingTag) and st.source_port_id not in set_ports_in_e:
                    reporting_edits.append((e.edit_id, st))

    if reporting_edits:
        from fable_harness.kernel.roles import projections_equal

        nonempty_baseline: dict[str, bool] = {}
        sol_1b_cache: dict[str, z3.BoolRef] = {}
        for b in org.boundaries:
            sol_1b = co.sol_formula(id_e, b)
            sol_1b_cache[b] = sol_1b
            res_ne = _solve_clauses([sol_1b])
            if res_ne == z3.unknown:
                raise TimeoutError(
                    f"Z3 returned unknown checking baseline Sol_D({id_e!r}, {b!r}) nonemptiness."
                )
            nonempty_baseline[b] = res_ne == z3.sat

        for edit_id, rtag in reporting_edits:
            if rtag.reporting_comp_id not in co.edits[edit_id].repl:
                raise ReportingEditInvarianceError(
                    f"Reporting edit {edit_id!r} missing reporting_comp_id {rtag.reporting_comp_id!r} in repl.",
                    edit_id=edit_id,
                    comp_id=rtag.reporting_comp_id,
                    port_id=rtag.reported_port_id,
                )
            v = rtag.reported_port_id
            u = rtag.source_port_id
            nonempty_seen = 0
            any_v_changed = False
            for b in org.boundaries:
                if not nonempty_baseline[b]:
                    continue
                nonempty_seen += 1
                sol_1b = sol_1b_cache[b]
                sol_eb = co.sol_formula(edit_id, b)
                if not projections_equal(co, [u], sol_eb, sol_1b, timeout_ms=eff_timeout_ms):
                    raise ReportingEditInvarianceError(
                        f"Reporting edit {edit_id!r} alters source port {u!r} at boundary {b!r}.",
                        edit_id=edit_id,
                        comp_id=rtag.reporting_comp_id,
                        port_id=u,
                        boundary_id=b,
                    )
                if not projections_equal(co, [v], sol_eb, sol_1b, timeout_ms=eff_timeout_ms):
                    any_v_changed = True
            if nonempty_seen > 0 and not any_v_changed:
                raise ReportingEditInvarianceError(
                    f"Reporting edit {edit_id!r} fails to alter reported port {v!r} across any "
                    "non-empty baseline boundary.",
                    edit_id=edit_id,
                    comp_id=rtag.reporting_comp_id,
                    port_id=v,
                )

    setattr(co, "port_set_cylinders", port_set_cylinders)
    return co


def check_boundary_baseline_closure(
    co: CompiledOrg,
    contract_pairs: list[tuple[str, str]],
    cfs_semantics_mode: SemanticsMode,
) -> list[str]:
    """Enforce (a, b) in C => (1, b) in C under strengthened_v1, or warn in strict_baseline."""
    id_e = co.org.identity_edit
    pair_set = set(contract_pairs)
    for a, b in contract_pairs:
        if a not in co.edits:
            raise CFSIRError(f"Contract references unknown edit_id {a!r}.", edit_id=a)
        if b not in co.org.boundaries:
            raise CFSIRError(f"Contract references unknown boundary_id {b!r}.", boundary_id=b)

    missing_baselines = sorted(
        {(id_e, b) for (_, b) in contract_pairs if (id_e, b) not in pair_set}
    )
    if not missing_baselines:
        return []

    if cfs_semantics_mode == "strengthened_v1":
        raise BoundaryBaselineClosureError(
            f"Boundary-Baseline Closure violated under strengthened_v1: contract is missing "
            f"baseline pair(s) {missing_baselines}.",
            edit_id=id_e,
            boundary_id=missing_baselines[0][1],
            details={"missing_baseline_pairs": missing_baselines},
        )
    return ["NON_CONTRACT_BASELINE_READ"]


def check_exposure_completeness(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    active_gamma: list[str],
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
) -> ExposureDefect | None:
    """Verify Spec 03 §3.1 exposure completeness and nonempty anchors across active_gamma."""
    del cfs_semantics_mode  # Empty anchors and unexposed port reads violate Part IV in both modes.
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}
    all_d_comps = set(co_d.comps.keys())

    for k in active_gamma:
        if k not in co_e.comps:
            return ExposureDefect(
                kind="exposure_defect",
                model_comp=k,
                target_port="",
                offending_source_ports=[],
                reason=f"Active component {k!r} not found in model organization {co_e.org.org_id!r}.",
            )
        if k not in lam_map or len(lam_map[k]) == 0:
            return ExposureDefect(
                kind="exposure_defect",
                model_comp=k,
                target_port="",
                offending_source_ports=[],
                reason=f"Active component {k!r} has empty or missing anchor lambda({k!r}).",
            )
        anc_comps = lam_map[k]
        unknown_anc = sorted(set(anc_comps) - all_d_comps)
        if unknown_anc:
            return ExposureDefect(
                kind="exposure_defect",
                model_comp=k,
                target_port="",
                offending_source_ports=[],
                reason=f"Anchor lambda({k!r}) references unknown target components {unknown_anc}.",
            )

        anc_set = set(anc_comps)
        anc_ports: set[str] = {
            pid for j in anc_set for pid in co_d.comps[j].footprint
        }
        # AnchorMapEntry in CFS-IR v1.0 exposes the full anchor footprint V_{lambda(k)},
        # which necessarily includes all boundary ports shared with J_D \ lambda(k) (CFS Part IV).
        exposed_universe = anc_ports

        for w in co_e.comps[k].footprint:
            if w not in pi_map:
                return ExposureDefect(
                    kind="exposure_defect",
                    model_comp=k,
                    target_port=w,
                    offending_source_ports=[],
                    reason=f"Target port {w!r} of component {k!r} is missing from transport.pi.",
                )
            pm = pi_map[w]
            src_ports = set(pm.source_ports)
            if pm.expr_map is not None:
                src_ports.update(pm.expr_map.free_vars())
            offending = sorted(src_ports - exposed_universe)
            if offending:
                return ExposureDefect(
                    kind="exposure_defect",
                    model_comp=k,
                    target_port=w,
                    offending_source_ports=offending,
                    reason=(
                        f"Port map pi[{w!r}] for model component {k!r} reads source ports "
                        f"{offending} outside exposed anchor footprint {sorted(exposed_universe)}."
                    ),
                )

    return None


def validate_and_echo_organization(
    inp: DefineOrganizationInput,
    max_witnesses: int = 5,
    timeout_ms: int = 3000,
) -> ToolHandleOutput:
    """Validate DefineOrganizationInput and echo up to max_witnesses Sol_D(1, b0) valuations."""
    eff_timeout_ms = max(1, int(timeout_ms))
    t0 = time.perf_counter()
    handle = compute_ir_handle("org", inp.organization)
    try:
        co = validate_static_and_algebra(
            inp.organization,
            reparameterizations=inp.reparameterizations,
            timeout_ms=eff_timeout_ms,
        )
    except TimeoutError as exc:
        return ToolHandleOutput(
            handle="",
            is_error=True,
            summary=f"TimeoutError: {exc}",
            echo_json=json.dumps(
                {"error_type": "TimeoutError", "message": str(exc)},
                sort_keys=True,
                allow_nan=False,
            ),
        )
    except CFSIRError as exc:
        err_payload = {
            "error_type": type(exc).__name__,
            "message": str(exc),
            "comp_id": exc.comp_id,
            "port_id": exc.port_id,
            "edit_id": exc.edit_id,
            "boundary_id": exc.boundary_id,
            "details": exc.details,
        }
        return ToolHandleOutput(
            handle="",
            is_error=True,
            summary=f"{type(exc).__name__}: {exc}",
            echo_json=json.dumps(err_payload, sort_keys=True, allow_nan=False),
        )

    b0 = inp.organization.boundaries[0]
    sol_1b0 = co.sol_formula(inp.organization.identity_edit, b0)
    s = z3.Solver(ctx=co.ctx)
    s.add(sol_1b0)

    witnesses: list[list[dict[str, Any]]] = []
    all_vars = [v for pid in co.port_order for v in co.port_vars[pid]]

    while len(witnesses) < max_witnesses:
        rem_ms = eff_timeout_ms - (time.perf_counter() - t0) * 1000.0
        if rem_ms <= 0.0:
            return ToolHandleOutput(
                handle="",
                is_error=True,
                summary=f"Timeout solving baseline Sol_D({inp.organization.identity_edit!r}, {b0!r}).",
                echo_json=json.dumps(
                    {"error_type": "TimeoutError", "boundary_id": b0},
                    sort_keys=True,
                    allow_nan=False,
                ),
            )
        s.set("timeout", max(1, int(rem_ms)))
        res = s.check()
        if res == z3.unknown:
            return ToolHandleOutput(
                handle="",
                is_error=True,
                summary=f"Timeout solving baseline Sol_D({inp.organization.identity_edit!r}, {b0!r}).",
                echo_json=json.dumps(
                    {"error_type": "TimeoutError", "boundary_id": b0},
                    sort_keys=True,
                    allow_nan=False,
                ),
            )
        if res != z3.sat:
            break
        m = s.model()
        bindings = co.decode_model_bindings(m)
        witnesses.append([b.model_dump(mode="json") for b in bindings])
        block_eqs = [v == m.eval(v, model_completion=True) for v in all_vars]
        if not block_eqs:
            break
        s.add(z3.Not(_z3_and(co.ctx, block_eqs)))

    echo_payload = {
        "org_id": inp.organization.org_id,
        "baseline_boundary": b0,
        "sol_d_1_b0_satisfiable": len(witnesses) > 0,
        "sol_d_1_b0_sample_witnesses": witnesses,
        "port_set_cylinders": [
            [eid, bid, ok] for eid, bid, ok in getattr(co, "port_set_cylinders", [])
        ],
        "reparameterizations_declared": [
            r.auxiliary_port_id for r in inp.reparameterizations
        ],
    }
    return ToolHandleOutput(
        handle=handle,
        is_error=False,
        summary=(
            f"Validated organization {inp.organization.org_id!r} "
            f"({len(witnesses)} baseline Sol_D(1, {b0}) witness(es))."
        ),
        echo_json=json.dumps(echo_payload, sort_keys=True, allow_nan=False),
    )


__all__ = [
    "validate_static_and_algebra",
    "check_boundary_baseline_closure",
    "check_exposure_completeness",
    "validate_and_echo_organization",
]
