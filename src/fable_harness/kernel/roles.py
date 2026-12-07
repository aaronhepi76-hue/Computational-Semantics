"""Z3 projection equivalence, interventional role derivation, and respect classifier."""

from __future__ import annotations

from dataclasses import dataclass
import itertools
from typing import Literal

import z3

from fable_harness.ir.base import SemanticsMode, StrictModel
from fable_harness.ir.errors import CFSIRError
from fable_harness.ir.organization import (
    EditCompDeleteTag,
    EditCompositeTag,
    EditPortSetTag,
    EditRelationReplaceTag,
    EditReportingTag,
)
from fable_harness.ir.question import (
    QId,
    QObs,
    QProd,
    QPurposeAR,
    QRule,
    QueryAST,
    RespectKind,
)
from fable_harness.kernel.algebra_checks import check_boundary_baseline_closure
from fable_harness.kernel.finite_eval import can_use_finite_single_org, finite_proj_set
from fable_harness.kernel.z3_compiler import CompiledOrg, _z3_and, _z3_or


@dataclass(frozen=True)
class _FiniteRoleCaps:
    per_call_timeout_ms: int = 3000
    per_loop_timeout_ms: int = 3000


_FINITE_CAPS_3000 = _FiniteRoleCaps()


def _clear_roles_proj_caches(co: CompiledOrg) -> None:
    for attr in (
        "_roles_proj_vals_cache",
        "_roles_proj_slice_cache",
        "_roles_proj_eq_cache",
    ):
        if hasattr(co, attr):
            delattr(co, attr)


def _invalidate_shared_solver_state(co: CompiledOrg) -> None:
    for attr in ("_shared_qf_solver", "_shared_qf_solver_2"):
        if hasattr(co, attr):
            delattr(co, attr)
    _clear_roles_proj_caches(co)


def _sanitize_shared_solvers(co: CompiledOrg) -> None:
    dirty = False
    for attr in ("_shared_qf_solver", "_shared_qf_solver_2"):
        sol = getattr(co, attr, None)
        if sol is not None:
            try:
                if sol.num_scopes() != 0:
                    dirty = True
                    break
            except Exception:
                dirty = True
                break
    if dirty:
        _invalidate_shared_solver_state(co)


def _safe_pop_shared(co: CompiledOrg, sol: z3.Solver) -> None:
    try:
        sol.pop()
    except BaseException:
        _invalidate_shared_solver_state(co)
        raise


def _has_quantifier(expr: z3.ExprRef) -> bool:
    if z3.is_quantifier(expr):
        return True
    return any(_has_quantifier(ch) for ch in expr.children())


def _is_qe_scalar_var(v: z3.ExprRef) -> bool:
    return (
        z3.is_real(v)
        or z3.is_int(v)
        or z3.is_bool(v)
        or (z3.is_bv(v) and v.size() <= 8)
    )


def _get_non_bv_qf_solver(co: CompiledOrg, timeout_ms: int, slot: int = 0) -> z3.Solver | None:
    """Return reusable Solver on non-BV CompiledOrg to avoid Z3_mk_solver overhead (push/pop)."""
    has_bv = getattr(co, "_roles_has_bv", None)
    if has_bv is None:
        has_bv = any(z3.is_bv(v) for pid in co.port_order for v in co.port_vars[pid])
        setattr(co, "_roles_has_bv", has_bv)
    if has_bv:
        return None
    _sanitize_shared_solvers(co)
    attr = "_shared_qf_solver" if slot == 0 else "_shared_qf_solver_2"
    sol = getattr(co, attr, None)
    if sol is None:
        sol = z3.Solver(ctx=co.ctx)
        setattr(co, attr, sol)
    sol.set("timeout", max(1, int(timeout_ms)))
    return sol


class DerivedRolesResult(StrictModel):
    """Part II derived role predicates (inputs, downstream, outputs, observations)."""

    inputs: list[str]
    downstream: list[tuple[str, str]]
    downstream_clause1_only: list[tuple[str, str]]
    outputs: list[tuple[str, str]]
    observations: list[tuple[str, str]]
    warnings: list[str]
    masking_mode: Literal["interventional", "slice", "none"]


def projections_equal(
    co: CompiledOrg,
    ports: list[str],
    phi1: z3.BoolRef,
    phi2: z3.BoolRef,
    extra_slice: z3.BoolRef | None = None,
    max_qf_proj_enum: int = 64,
    timeout_ms: int = 3000,
) -> bool:
    """Exact decision procedure for proj_ports({phi1}) == proj_ports({phi2}).

    Executes bidirectional quantifier-free AllSAT enumeration up to max_qf_proj_enum
    points, then falls back to Z3 Tactic('qe') symmetric difference on continuous/int
    projections (without BitVec) and ForAll + mbqi=True for mixed/BitVec formulas.
    """
    eff_timeout = max(1, int(timeout_ms))
    unique_ports = list(dict.fromkeys(ports))
    for pid in unique_ports:
        if pid not in co.ports:
            raise CFSIRError(f"Unknown port {pid!r} in projections_equal.", port_id=pid)

    p1_std = phi1 if extra_slice is None else z3.And(phi1, extra_slice)
    p2_std = phi2 if extra_slice is None else z3.And(phi2, extra_slice)
    proj_vars = [v for pid in unique_ports for v in co.port_vars[pid]]

    if not proj_vars:
        s1 = z3.Solver(ctx=co.ctx)
        s1.set("timeout", eff_timeout)
        s1.add(p1_std)
        r1 = s1.check()
        if r1 == z3.unknown:
            raise TimeoutError("Z3 timeout/unknown checking empty projection phi1.")
        s2 = z3.Solver(ctx=co.ctx)
        s2.set("timeout", eff_timeout)
        s2.add(p2_std)
        r2 = s2.check()
        if r2 == z3.unknown:
            raise TimeoutError("Z3 timeout/unknown checking empty projection phi2.")
        return (r1 == z3.sat) == (r2 == z3.sat)

    proj_port_set = set(unique_ports)
    all_port_vars = [v for pid in co.port_order for v in co.port_vars[pid]]
    has_enum_or_bv = any(
        z3.is_bv(v) or v.sort().kind() == z3.Z3_DATATYPE_SORT for v in all_port_vars
    )
    other_vars = [
        v for pid in co.port_order if pid not in proj_port_set for v in co.port_vars[pid]
    ]
    enum_other_vars = [
        v for v in other_vars if v.sort().kind() == z3.Z3_DATATYPE_SORT
    ]
    rem_other_vars = [
        v for v in other_vars if v.sort().kind() != z3.Z3_DATATYPE_SORT
    ]
    enum_ctor_lists: list[list[z3.ExprRef]] = []
    enum_combo_ok = True
    enum_combos = 1
    if enum_other_vars:
        ctx_meta = getattr(co.ctx, "_fable_enum_meta", {})
        for ev in enum_other_vars:
            sname = ev.sort().name()
            meta = co._enum_sort_meta.get(sname) or ctx_meta.get(sname)
            if meta is None:
                enum_combo_ok = False
                break
            ctors = list(meta[1].values())
            enum_combos *= len(ctors)
            if enum_combos > 64:
                enum_combo_ok = False
                break
            enum_ctor_lists.append(ctors)
    all_non_proj_qe_ok = (
        enum_combo_ok
        and all(_is_qe_scalar_var(v) for v in rem_other_vars)
    )
    effective_qf_cap = (
        min(max_qf_proj_enum, 2)
        if (max_qf_proj_enum > 0 and all_non_proj_qe_ok and any(z3.is_real(v) for v in proj_vars))
        else max_qf_proj_enum
    )

    exhausted_p1 = False
    if effective_qf_cap > 0:
        s1_shared = _get_non_bv_qf_solver(co, eff_timeout, slot=0)
        s2_shared = _get_non_bv_qf_solver(co, eff_timeout, slot=1)
        use_push_pop = s1_shared is not None and s2_shared is not None
        if use_push_pop:
            assert s1_shared is not None and s2_shared is not None
            s_src, s_dst = s1_shared, s2_shared
        else:
            s_src = z3.Solver(ctx=co.ctx)
            s_src.set("timeout", eff_timeout)
            s_dst = z3.Solver(ctx=co.ctx)
            s_dst.set("timeout", eff_timeout)

        pushed_src = False
        pushed_dst = False
        try:
            if use_push_pop:
                try:
                    s_src.push()
                    pushed_src = True
                    s_dst.push()
                    pushed_dst = True
                except BaseException:
                    _invalidate_shared_solver_state(co)
                    raise

            s_src.add(p1_std)
            s_dst.add(p2_std)

            seen_clauses: list[z3.BoolRef] = []
            while len(seen_clauses) < effective_qf_cap:
                res_src = s_src.check()
                if res_src == z3.unknown:
                    raise TimeoutError("Z3 timeout/unknown during QF AllSAT source check.")
                if res_src != z3.sat:
                    exhausted_p1 = True
                    break
                m = s_src.model()
                vals = [m.eval(v, model_completion=True) for v in proj_vars]
                eq_list = [v == val for v, val in zip(proj_vars, vals)]
                pushed_inner = False
                try:
                    try:
                        s_dst.push()
                        pushed_inner = True
                    except BaseException:
                        if use_push_pop:
                            _invalidate_shared_solver_state(co)
                        raise
                    s_dst.add(*eq_list)
                    res_dst = s_dst.check()
                finally:
                    if pushed_inner:
                        if use_push_pop:
                            try:
                                _safe_pop_shared(co, s_dst)
                            except BaseException:
                                pushed_dst = False
                                raise
                        else:
                            s_dst.pop()
                if res_dst == z3.unknown:
                    if has_enum_or_bv and any(isinstance(val, z3.AlgebraicNumRef) for val in vals):
                        break
                    raise TimeoutError("Z3 timeout/unknown during QF AllSAT target check.")
                if res_dst != z3.sat:
                    return False
                if has_enum_or_bv and any(isinstance(val, z3.AlgebraicNumRef) for val in vals):
                    break
                eq_clause = _z3_and(co.ctx, eq_list)
                seen_clauses.append(eq_clause)
                s_src.add(z3.Not(eq_clause))

            if exhausted_p1:
                if seen_clauses:
                    s_dst.add(*[z3.Not(c) for c in seen_clauses])
                res_bwd = s_dst.check()
                if res_bwd == z3.unknown:
                    raise TimeoutError("Z3 timeout/unknown during QF backward containment check.")
                return res_bwd == z3.unsat
        finally:
            if use_push_pop:
                try:
                    if pushed_dst:
                        _safe_pop_shared(co, s_dst)
                finally:
                    if pushed_src:
                        _safe_pop_shared(co, s_src)

    # Continuous or > max_qf_proj_enum fallback using isolated variables in co.ctx.

    if all_non_proj_qe_ok:
        def _qe_single(phi_in: z3.BoolRef, tag: str) -> z3.BoolRef | None:
            if not rem_other_vars:
                return phi_in
            fresh_other = [
                z3.Const(f"__qe_{tag}_{idx}", v.sort())
                for idx, v in enumerate(rem_other_vars)
            ]
            phi_sub = z3.substitute(phi_in, list(zip(rem_other_vars, fresh_other)))
            g = z3.Goal(ctx=co.ctx)
            g.add(z3.Exists(fresh_other, phi_sub))
            try:
                qe_tactic = z3.TryFor(z3.Tactic("qe", ctx=co.ctx), eff_timeout)
                qe_res = qe_tactic(g)
            except z3.Z3Exception:
                return None
            if len(qe_res) == 0:
                return z3.BoolVal(False, ctx=co.ctx)
            subgoals = [
                _z3_and(co.ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=co.ctx)
                for sg in qe_res
            ]
            out_expr = _z3_or(co.ctx, subgoals)
            if _has_quantifier(out_expr):
                return None
            return out_expr

        def _qe_project(phi: z3.BoolRef, tag: str) -> z3.BoolRef | None:
            if not other_vars:
                return phi
            if not enum_other_vars:
                return _qe_single(phi, tag)
            branch_exprs: list[z3.BoolRef] = []
            for b_idx, combo in enumerate(itertools.product(*enum_ctor_lists)):
                subs = list(zip(enum_other_vars, combo))
                b_phi = z3.simplify(z3.substitute(phi, subs))
                q_b = _qe_single(b_phi, f"{tag}_e{b_idx}")
                if q_b is None:
                    return None
                branch_exprs.append(q_b)
            return _z3_or(co.ctx, branch_exprs)

        q1 = _qe_project(p1_std, "p1")
        q2 = _qe_project(p2_std, "p2")
        if q1 is not None and q2 is not None:
            sol_sym = _get_non_bv_qf_solver(co, eff_timeout, slot=0)
            if sol_sym is not None:
                pushed_sym = False
                try:
                    try:
                        sol_sym.push()
                        pushed_sym = True
                    except BaseException:
                        _invalidate_shared_solver_state(co)
                        raise
                    sol_sym.add(q1 != q2)
                    res_sym = sol_sym.check()
                finally:
                    if pushed_sym:
                        _safe_pop_shared(co, sol_sym)
            else:
                sol_raw = z3.Solver(ctx=co.ctx)
                sol_raw.set("timeout", eff_timeout)
                sol_raw.add(q1 != q2)
                res_sym = sol_raw.check()
            if res_sym == z3.unsat:
                return True
            if res_sym == z3.sat:
                return False

    # ForAll + mbqi=True fallback for mixed/BitVec or inconclusive QE checks.
    env1, vars1, _ = co.make_fresh_port_env("__pe1")
    env2, vars2, _ = co.make_fresh_port_env("__pe2")
    subs1 = [
        (ov, nv)
        for pid in co.port_order
        for ov, nv in zip(co.port_vars[pid], env1[pid])
    ]
    subs2 = [
        (ov, nv)
        for pid in co.port_order
        for ov, nv in zip(co.port_vars[pid], env2[pid])
    ]

    p2_on_y = z3.substitute(p2_std, subs2)
    eq_proj_y = _z3_and(
        co.ctx,
        [vo == vn for pid in unique_ports for vo, vn in zip(co.port_vars[pid], env2[pid])],
    )
    s1 = z3.Solver(ctx=co.ctx)
    s1.set("timeout", eff_timeout)
    s1.set("mbqi", True)
    s1.add(p1_std)
    s1.add(z3.ForAll(vars2, z3.Implies(p2_on_y, z3.Not(eq_proj_y))))
    r1 = s1.check()
    if r1 == z3.unknown:
        raise TimeoutError("Z3 timeout/unknown in projections_equal ForAll forward check.")
    if r1 == z3.sat:
        return False

    p1_on_x = z3.substitute(p1_std, subs1)
    eq_proj_x = _z3_and(
        co.ctx,
        [vo == vn for pid in unique_ports for vo, vn in zip(co.port_vars[pid], env1[pid])],
    )
    s2 = z3.Solver(ctx=co.ctx)
    s2.set("timeout", eff_timeout)
    s2.set("mbqi", True)
    s2.add(p2_std)
    s2.add(z3.ForAll(vars1, z3.Implies(p1_on_x, z3.Not(eq_proj_x))))
    r2 = s2.check()
    if r2 == z3.unknown:
        raise TimeoutError("Z3 timeout/unknown in projections_equal ForAll backward check.")
    if r2 == z3.sat:
        return False

    return True


def _canonical_scalar_key(mv: z3.ExprRef) -> tuple[object, ...] | None:
    if isinstance(mv, z3.AlgebraicNumRef):
        return None
    if isinstance(mv, z3.BoolRef):
        return ("b", bool(z3.is_true(mv)))
    if isinstance(mv, z3.DatatypeRef):
        return ("e", mv.decl().name())
    if isinstance(mv, z3.IntNumRef):
        return ("i", int(mv.as_long()))
    if isinstance(mv, z3.RatNumRef):
        return ("r", int(mv.numerator_as_long()), int(mv.denominator_as_long()))
    if isinstance(mv, z3.BitVecNumRef):
        return ("bv", int(mv.as_long()))
    return None


def derive_roles(
    co: CompiledOrg,
    contract_pairs: list[tuple[str, str]],
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    use_interventional_masking: bool = True,
    masking_mode_override: Literal["interventional", "slice", "none"] | None = None,
    timeout_ms: int = 3000,
) -> DerivedRolesResult:
    """Compute Part II derived roles purely from OrganizationIR and contract C."""
    warnings = check_boundary_baseline_closure(co, contract_pairs, cfs_semantics_mode)
    _sanitize_shared_solvers(co)
    eff_timeout = max(1, int(timeout_ms))

    if masking_mode_override is not None:
        masking_mode: Literal["interventional", "slice", "none"] = masking_mode_override
    elif cfs_semantics_mode == "strengthened_v1":
        masking_mode = "interventional" if use_interventional_masking else "none"
    else:
        masking_mode = "slice" if use_interventional_masking else "none"

    if masking_mode == "slice" and "OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK" not in warnings:
        warnings.append("OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK")

    id_e = co.org.identity_edit
    unique_pairs = list(dict.fromkeys(contract_pairs))
    pair_set = set(unique_pairs)

    existing_sol_cache: dict[tuple[str, str], z3.BoolRef] | None = getattr(
        co, "_roles_sol_cache", None
    )
    sol_cache: dict[tuple[str, str], z3.BoolRef] = (
        dict(existing_sol_cache) if existing_sol_cache is not None else {}
    )
    warm_solvers: dict[tuple[str, str], z3.Solver] = {}
    pair_checked: set[tuple[str, str]] = set()
    existing_proj_vals: dict[
        tuple[str, str, str], tuple[frozenset[tuple[object, ...]] | None, str]
    ] | None = getattr(co, "_roles_proj_vals_cache", None)
    proj_vals_cache: dict[
        tuple[str, str, str], tuple[frozenset[tuple[object, ...]] | None, str]
    ] = dict(existing_proj_vals) if existing_proj_vals is not None else {}
    existing_proj_slice: dict[tuple[str, str, str], list[z3.BoolRef]] | None = getattr(
        co, "_roles_proj_slice_cache", None
    )
    proj_slice_cache: dict[tuple[str, str, str], list[z3.BoolRef]] = (
        dict(existing_proj_slice) if existing_proj_slice is not None else {}
    )
    existing_proj_eq: dict[tuple[str, str, str, str, str], bool] | None = getattr(
        co, "_roles_proj_eq_cache", None
    )
    proj_eq_cache: dict[tuple[str, str, str, str, str], bool] = (
        dict(existing_proj_eq) if existing_proj_eq is not None else {}
    )
    slice_pair_solvers: dict[tuple[str, str], z3.Solver] = {}
    all_vars_flat = [v for pid in co.port_order for v in co.port_vars[pid]]
    has_enum_or_bv = any(
        z3.is_bv(v) or v.sort().kind() == z3.Z3_DATATYPE_SORT for v in all_vars_flat
    )

    def _get_sol(a: str, b: str) -> z3.BoolRef:
        key = (a, b)
        if key not in sol_cache:
            sol_cache[key] = co.sol_formula(a, b)
        return sol_cache[key]

    def _ensure_slice_solver(a: str, b: str) -> z3.Solver:
        ab = (a, b)
        if ab not in slice_pair_solvers:
            sv = z3.Solver(ctx=co.ctx)
            sv.set("timeout", eff_timeout)
            sv.add(_get_sol(a, b))
            slice_pair_solvers[ab] = sv
        return slice_pair_solvers[ab]

    def _ensure_pair_warm(a: str, b: str) -> None:
        ab = (a, b)
        if ab in pair_checked:
            return
        s_shared = _get_non_bv_qf_solver(co, eff_timeout, slot=0)
        if s_shared is not None:
            need_warm = False
            pushed_warm = False
            try:
                try:
                    s_shared.push()
                    pushed_warm = True
                except BaseException:
                    _invalidate_shared_solver_state(co)
                    raise
                s_shared.add(_get_sol(a, b))
                r1 = s_shared.check()
                if r1 == z3.unknown:
                    raise TimeoutError(f"Z3 timeout/unknown solving Sol_D({a!r}, {b!r}).")
                if r1 != z3.sat:
                    empty_fs: frozenset[tuple[object, ...]] = frozenset()
                    for pid in co.port_order:
                        proj_vals_cache[(pid, a, b)] = (empty_fs, "exact")
                        proj_slice_cache[(pid, a, b)] = []
                    pair_checked.add(ab)
                    return
                m1 = s_shared.model()
                vals_by_port = {
                    pid: [m1.eval(v, model_completion=True) for v in co.port_vars[pid]]
                    for pid in co.port_order
                }
                has_alg_num = any(
                    isinstance(mv, z3.AlgebraicNumRef)
                    for mvs in vals_by_port.values()
                    for mv in mvs
                )
                if has_enum_or_bv and has_alg_num:
                    need_warm = True
                else:
                    not_m1 = z3.Not(
                        _z3_and(
                            co.ctx,
                            [
                                v == mv
                                for pid in co.port_order
                                for v, mv in zip(co.port_vars[pid], vals_by_port[pid])
                            ],
                        )
                    )
                    s_shared.add(not_m1)
                    r2 = s_shared.check()
                    if r2 == z3.unknown:
                        raise TimeoutError(f"Z3 timeout/unknown checking uniqueness of Sol_D({a!r}, {b!r}).")
                    if r2 == z3.unsat:
                        for pid in co.port_order:
                            pvs = co.port_vars[pid]
                            mvs = vals_by_port[pid]
                            keys = tuple(_canonical_scalar_key(mv) for mv in mvs)
                            if None not in keys:
                                proj_vals_cache[(pid, a, b)] = (frozenset({keys}), "exact")
                                proj_slice_cache[(pid, a, b)] = [
                                    _z3_and(co.ctx, [v == mv for v, mv in zip(pvs, mvs)])
                                ]
                            else:
                                proj_vals_cache[(pid, a, b)] = (None, "algebraic")
                        pair_checked.add(ab)
                        return
                    need_warm = True
            finally:
                if pushed_warm:
                    _safe_pop_shared(co, s_shared)
            if need_warm:
                s = z3.Solver(ctx=co.ctx)
                s.set("timeout", eff_timeout)
                s.add(_get_sol(a, b))
                warm_solvers[ab] = s
                pair_checked.add(ab)
            return

        s = z3.Solver(ctx=co.ctx)
        s.set("timeout", eff_timeout)
        s.add(_get_sol(a, b))
        r1 = s.check()
        if r1 == z3.unknown:
            raise TimeoutError(f"Z3 timeout/unknown solving Sol_D({a!r}, {b!r}).")
        if r1 != z3.sat:
            empty_fs = frozenset()
            for pid in co.port_order:
                proj_vals_cache[(pid, a, b)] = (empty_fs, "exact")
                proj_slice_cache[(pid, a, b)] = []
            pair_checked.add(ab)
            return
        m1 = s.model()
        vals_by_port = {
            pid: [m1.eval(v, model_completion=True) for v in co.port_vars[pid]]
            for pid in co.port_order
        }
        has_alg_num = any(
            isinstance(mv, z3.AlgebraicNumRef)
            for mvs in vals_by_port.values()
            for mv in mvs
        )
        if has_enum_or_bv and has_alg_num:
            warm_solvers[ab] = s
            pair_checked.add(ab)
            return
        not_m1 = z3.Not(
            _z3_and(
                co.ctx,
                [
                    v == mv
                    for pid in co.port_order
                    for v, mv in zip(co.port_vars[pid], vals_by_port[pid])
                ],
            )
        )
        pushed_bv = False
        try:
            s.push()
            pushed_bv = True
            s.add(not_m1)
            r2 = s.check()
        finally:
            if pushed_bv:
                s.pop()
        if r2 == z3.unknown:
            raise TimeoutError(f"Z3 timeout/unknown checking uniqueness of Sol_D({a!r}, {b!r}).")
        if r2 == z3.unsat:
            for pid in co.port_order:
                pvs = co.port_vars[pid]
                mvs = vals_by_port[pid]
                keys = tuple(_canonical_scalar_key(mv) for mv in mvs)
                if None not in keys:
                    proj_vals_cache[(pid, a, b)] = (frozenset({keys}), "exact")
                    proj_slice_cache[(pid, a, b)] = [
                        _z3_and(co.ctx, [v == mv for v, mv in zip(pvs, mvs)])
                    ]
                else:
                    proj_vals_cache[(pid, a, b)] = (None, "algebraic")
            pair_checked.add(ab)
            return
        warm_solvers[ab] = s
        pair_checked.add(ab)

    def _get_proj_set(
        port_id: str, a: str, b: str
    ) -> tuple[frozenset[tuple[object, ...]] | None, str]:
        cache_key = (port_id, a, b)
        if cache_key in proj_vals_cache:
            return proj_vals_cache[cache_key]
        _ensure_pair_warm(a, b)
        if cache_key in proj_vals_cache:
            return proj_vals_cache[cache_key]
        s = warm_solvers.get((a, b))
        if s is None:
            res_entry: tuple[frozenset[tuple[object, ...]] | None, str] = (None, "unknown")
            proj_vals_cache[cache_key] = res_entry
            return res_entry
        pvs = co.port_vars[port_id]
        enum_cap = 2 if any(z3.is_real(v) for v in pvs) else 64
        found: list[tuple[object, ...]] = []
        found_slices: list[z3.BoolRef] = []
        result: tuple[frozenset[tuple[object, ...]] | None, str] = (None, "capped")
        pushed_proj = False
        try:
            s.push()
            pushed_proj = True
            while len(found) < enum_cap:
                res = s.check()
                if res == z3.unknown:
                    raise TimeoutError(
                        f"Z3 timeout/unknown enumerating projection of {port_id!r} on ({a!r}, {b!r})."
                    )
                if res != z3.sat:
                    result = (frozenset(found), "exact")
                    break
                mod = s.model()
                mvs = [mod.eval(v, model_completion=True) for v in pvs]
                keys = tuple(_canonical_scalar_key(mv) for mv in mvs)
                if None in keys:
                    result = (None, "algebraic")
                    break
                slice_clause = _z3_and(co.ctx, [v == mv for v, mv in zip(pvs, mvs)])
                found.append(keys)
                found_slices.append(slice_clause)
                s.add(z3.Not(slice_clause))
        finally:
            if pushed_proj:
                try:
                    s.pop()
                except BaseException:
                    warm_solvers.pop((a, b), None)
                    raise
        proj_vals_cache[cache_key] = result
        if result[0] is not None:
            proj_slice_cache[cache_key] = found_slices
        return result

    def _proj_eq(port_id: str, a1: str, b1: str, a2: str, b2: str) -> bool:
        key = (port_id, a1, b1, a2, b2)
        if key not in proj_eq_cache:
            ps1, r1_kind = _get_proj_set(port_id, a1, b1)
            ps2, r2_kind = _get_proj_set(port_id, a2, b2)
            if ps1 is not None and ps2 is not None:
                proj_eq_cache[key] = ps1 == ps2
            elif (ps1 is not None and r2_kind == "capped") or (
                ps2 is not None and r1_kind == "capped"
            ):
                proj_eq_cache[key] = False
            else:
                qf_cap = 0 if (r1_kind == "capped" and r2_kind == "capped") else 64
                proj_eq_cache[key] = projections_equal(
                    co,
                    [port_id],
                    _get_sol(a1, b1),
                    _get_sol(a2, b2),
                    max_qf_proj_enum=qf_cap,
                    timeout_ms=eff_timeout,
                )
        return proj_eq_cache[key]

    def _edit_sets_port_alone(edit_id: str, port_id: str) -> bool:
        ed = co.edits[edit_id]
        t = ed.edit_tag
        return (
            isinstance(t, EditPortSetTag)
            and t.port_id == port_id
            and ed.repl == [t.assigned_comp_id]
        )

    def _edit_sets_ports(edit_id: str) -> set[str]:
        t = co.edits[edit_id].edit_tag
        if isinstance(t, EditPortSetTag):
            return {t.port_id}
        if isinstance(t, EditCompositeTag):
            return {st.port_id for st in t.sub_tags if isinstance(st, EditPortSetTag)}
        return set()

    # 1. IsInput(v, A): exists e in A setting v alone (repl == [assigned_comp_id]).
    inputs = sorted(
        p.port_id
        for p in co.org.ports
        if any(_edit_sets_port_alone(e.edit_id, p.port_id) for e in co.org.edits)
    )

    # Pre-index contract pairs setting ports alone or via composite edits.
    pairs_setting_alone: dict[str, list[tuple[str, str]]] = {}
    pairs_setting_port: dict[str, list[tuple[str, str]]] = {}
    single_port_pairs_by_bnd: dict[str, list[tuple[str, str]]] = {}

    for a, b in unique_pairs:
        ps = _edit_sets_ports(a)
        for pid in ps:
            pairs_setting_port.setdefault(pid, []).append((a, b))
        t = co.edits[a].edit_tag
        if isinstance(t, EditPortSetTag) and co.edits[a].repl == [t.assigned_comp_id]:
            pairs_setting_alone.setdefault(t.port_id, []).append((a, b))
            single_port_pairs_by_bnd.setdefault(b, []).append((a, t.port_id))

    # 2. IsDownstream(w, u, C) and downstream_clause1_only tracking.
    downstream: list[tuple[str, str]] = []
    downstream_clause1_only: list[tuple[str, str]] = []
    sorted_u_ports = sorted(pairs_setting_alone.keys())
    sorted_all_ports = sorted(co.port_order)

    for w in sorted_all_ports:
        for u in sorted_u_ports:
            if w == u:
                continue
            aw_pairs = [
                (aw, b)
                for (aw, b) in pairs_setting_port.get(w, [])
                if u not in _edit_sets_ports(aw)
            ]
            if aw_pairs:
                clause2_ok = True
                for aw, b in aw_pairs:
                    if not _proj_eq(u, aw, b, id_e, b):
                        clause2_ok = False
                        break
                if not clause2_ok:
                    continue

            clause1_ok = False
            for au, b in pairs_setting_alone[u]:
                if not _proj_eq(w, au, b, id_e, b):
                    clause1_ok = True
                    break

                if masking_mode == "interventional":
                    for am, m in single_port_pairs_by_bnd.get(b, []):
                        if m == u or m == w:
                            continue
                        comp_candidates: list[str] = []
                        for ce in (
                            co.compose_map.get((au, am)),
                            co.compose_map.get((am, au)),
                        ):
                            if ce is not None and (ce, b) in pair_set and ce not in comp_candidates:
                                comp_candidates.append(ce)
                        if not comp_candidates:
                            continue
                        if not _proj_eq(m, au, b, id_e, b):
                            continue
                        for comp_edit in comp_candidates:
                            if not _proj_eq(w, comp_edit, b, am, b):
                                clause1_ok = True
                                break
                        if clause1_ok:
                            break
                elif masking_mode == "slice":
                    sol_au = _get_sol(au, b)
                    sol_1b = _get_sol(id_e, b)

                    def _slice_proj_eq(slice_eq: z3.BoolRef) -> bool:
                        w_vars = co.port_vars[w]
                        if any(z3.is_real(v) for v in w_vars):
                            return projections_equal(
                                co,
                                [w],
                                sol_au,
                                sol_1b,
                                extra_slice=slice_eq,
                                timeout_ms=eff_timeout,
                            )
                        s_au = _ensure_slice_solver(au, b)
                        s_1b = _ensure_slice_solver(id_e, b)
                        pushed_au = False
                        pushed_1b = False
                        try:
                            s_au.push()
                            pushed_au = True
                            s_1b.push()
                            pushed_1b = True
                            s_au.add(slice_eq)
                            s_1b.add(slice_eq)
                            seen_w: list[z3.BoolRef] = []
                            exhausted = False
                            while len(seen_w) < 64:
                                r_au = s_au.check()
                                if r_au == z3.unknown:
                                    raise TimeoutError(
                                        f"Z3 timeout/unknown checking sliced projection of {w!r}."
                                    )
                                if r_au != z3.sat:
                                    exhausted = True
                                    break
                                mod_w = s_au.model()
                                eq_w = [
                                    v == mod_w.eval(v, model_completion=True) for v in w_vars
                                ]
                                pushed_eq = False
                                try:
                                    s_1b.push()
                                    pushed_eq = True
                                    s_1b.add(*eq_w)
                                    r_1b = s_1b.check()
                                finally:
                                    if pushed_eq:
                                        try:
                                            s_1b.pop()
                                        except BaseException:
                                            slice_pair_solvers.pop((id_e, b), None)
                                            pushed_1b = False
                                            raise
                                if r_1b == z3.unknown:
                                    raise TimeoutError(
                                        f"Z3 timeout/unknown checking sliced target of {w!r}."
                                    )
                                if r_1b != z3.sat:
                                    return False
                                w_clause = _z3_and(co.ctx, eq_w)
                                seen_w.append(w_clause)
                                s_au.add(z3.Not(w_clause))
                            if exhausted:
                                if seen_w:
                                    s_1b.add(*[z3.Not(c) for c in seen_w])
                                r_bwd = s_1b.check()
                                if r_bwd == z3.unknown:
                                    raise TimeoutError(
                                        f"Z3 timeout/unknown checking sliced backward of {w!r}."
                                    )
                                return r_bwd == z3.unsat
                        finally:
                            try:
                                if pushed_1b:
                                    try:
                                        s_1b.pop()
                                    except BaseException:
                                        slice_pair_solvers.pop((id_e, b), None)
                                        raise
                            finally:
                                if pushed_au:
                                    try:
                                        s_au.pop()
                                    except BaseException:
                                        slice_pair_solvers.pop((au, b), None)
                                        raise
                        return projections_equal(
                            co,
                            [w],
                            sol_au,
                            sol_1b,
                            extra_slice=slice_eq,
                            timeout_ms=eff_timeout,
                        )

                    for m in sorted_all_ports:
                        if m == u or m == w:
                            continue
                        if not _proj_eq(m, au, b, id_e, b):
                            continue
                        ps_m, _ = _get_proj_set(m, id_e, b)
                        cached_slices = proj_slice_cache.get((m, id_e, b))
                        if ps_m is not None and cached_slices is not None:
                            for slice_eq in cached_slices:
                                if not _slice_proj_eq(slice_eq):
                                    clause1_ok = True
                                    break
                        else:
                            if not projections_equal(
                                co,
                                [w, m],
                                sol_au,
                                sol_1b,
                                timeout_ms=eff_timeout,
                            ):
                                clause1_ok = True
                        if clause1_ok:
                            break

                if clause1_ok:
                    break

            if clause1_ok:
                if aw_pairs:
                    downstream.append((w, u))
                else:
                    downstream_clause1_only.append((w, u))

    downstream_sorted = sorted(downstream)
    downstream_set = set(downstream_sorted)

    # 3. IsOutput(w, j, C): assigns(j, w), |V_j| >= 2, and forall u in V_j \ {w}, IsDownstream(w, u, C).
    outputs: list[tuple[str, str]] = []
    for c in co.org.components:
        if len(c.footprint) < 2:
            continue
        for w in c.footprint:
            assigns_w = any(
                isinstance(e.edit_tag, EditPortSetTag)
                and e.edit_tag.port_id == w
                and e.edit_tag.assigned_comp_id == c.comp_id
                and e.repl == [c.comp_id]
                for e in co.org.edits
            )
            if assigns_w and all((w, u) in downstream_set for u in c.footprint if u != w):
                outputs.append((w, c.comp_id))

    # 4. IsObservation(v, u, C, A): (v, u) in downstream and exists EditReportingTag on v
    #    preserving proj_u while altering proj_v at some b in B.
    observations: list[tuple[str, str]] = []
    reporting_edits_by_port: dict[str, list[str]] = {}
    for e in co.org.edits:
        if isinstance(e.edit_tag, EditReportingTag):
            reporting_edits_by_port.setdefault(e.edit_tag.reported_port_id, []).append(
                e.edit_id
            )

    for v, u in downstream_sorted:
        found_obs = False
        for rep_edit_id in reporting_edits_by_port.get(v, []):
            for b in co.org.boundaries:
                if _proj_eq(u, rep_edit_id, b, id_e, b) and not _proj_eq(
                    v, rep_edit_id, b, id_e, b
                ):
                    observations.append((v, u))
                    found_obs = True
                    break
            if found_obs:
                break

    setattr(co, "_roles_sol_cache", sol_cache)
    setattr(co, "_roles_proj_vals_cache", proj_vals_cache)
    setattr(co, "_roles_proj_slice_cache", proj_slice_cache)
    setattr(co, "_roles_proj_eq_cache", proj_eq_cache)
    return DerivedRolesResult(
        inputs=inputs,
        downstream=downstream_sorted,
        downstream_clause1_only=sorted(downstream_clause1_only),
        outputs=sorted(outputs),
        observations=sorted(observations),
        warnings=warnings,
        masking_mode=masking_mode,
    )


def infer_respect(
    query: QueryAST,
    co: CompiledOrg,
    contract_pairs: list[tuple[str, str]],
) -> tuple[RespectKind, str]:
    """Classify the CFS Part III respect of (query, C) without relying on labels."""
    id_e = co.org.identity_edit
    unique_pairs = list(dict.fromkeys(contract_pairs))

    has_rel_replace = False
    has_reporting = False
    has_port_set = False
    set_ports_all: set[str] = set()

    def _inspect_tag(tag: object) -> set[str]:
        nonlocal has_rel_replace, has_reporting, has_port_set
        ps: set[str] = set()
        if isinstance(tag, EditPortSetTag):
            has_port_set = True
            ps.add(tag.port_id)
        elif isinstance(tag, EditReportingTag):
            has_reporting = True
        elif isinstance(tag, (EditRelationReplaceTag, EditCompDeleteTag)):
            has_rel_replace = True
        elif isinstance(tag, EditCompositeTag):
            for st in tag.sub_tags:
                ps.update(_inspect_tag(st))
        return ps

    pair_port_sets: list[tuple[str, str, set[str]]] = []
    for a, b in unique_pairs:
        if a not in co.edits:
            raise CFSIRError(f"Contract references unknown edit_id {a!r}.", edit_id=a)
        if b not in co.org.boundaries:
            raise CFSIRError(f"Contract references unknown boundary_id {b!r}.", boundary_id=b)
        ps = _inspect_tag(co.edits[a].edit_tag)
        set_ports_all.update(ps)
        pair_port_sets.append((a, b, ps))

    if isinstance(query, QProd):
        target_set = set(query.target_ports)
        upstream_interventions = set_ports_all - target_set
        if not upstream_interventions and not has_rel_replace:
            return (
                "misposed",
                "QProd requires mechanism replacements or interventions on ports outside target_ports.",
            )
        if has_rel_replace:
            return (
                "production",
                "QProd coupled with mechanism/relation replacement edits in C.",
            )
        upstream_moved = False
        eq_cache: dict[tuple[str, str, str, str, str], bool] | None = getattr(
            co, "_roles_proj_eq_cache", None
        )
        if eq_cache is None:
            eq_cache = {}
            setattr(co, "_roles_proj_eq_cache", eq_cache)
        vals_cache = getattr(co, "_roles_proj_vals_cache", {})
        single_tport = query.target_ports[0] if len(query.target_ports) == 1 else None
        use_finite = can_use_finite_single_org(co, _FINITE_CAPS_3000)
        d_comps = list(co.comps.keys()) if use_finite else []
        d_ports = list(co.port_order) if use_finite else []
        u_tports = list(dict.fromkeys(query.target_ports))
        for a, b, ps in pair_port_sets:
            if ps - target_set:
                if single_tport is not None:
                    cached_eq = eq_cache.get((single_tport, a, b, id_e, b))
                    if cached_eq is None:
                        p1 = vals_cache.get((single_tport, a, b))
                        p2 = vals_cache.get((single_tport, id_e, b))
                        if p1 is not None and p2 is not None and p1[0] is not None and p2[0] is not None:
                            cached_eq = p1[0] == p2[0]
                    if cached_eq is not None:
                        if not cached_eq:
                            upstream_moved = True
                            break
                        continue
                if use_finite:
                    ps_ab = finite_proj_set(co, d_comps, d_ports, u_tports, a, b)
                    ps_1b = finite_proj_set(co, d_comps, d_ports, u_tports, id_e, b)
                    if ps_ab is not None and ps_1b is not None:
                        eq_fin = ps_ab == ps_1b
                        if single_tport is not None:
                            eq_cache[(single_tport, a, b, id_e, b)] = eq_fin
                        if not eq_fin:
                            upstream_moved = True
                            break
                        continue
                eq_z3 = projections_equal(
                    co,
                    list(query.target_ports),
                    co.sol_formula(a, b),
                    co.sol_formula(id_e, b),
                )
                if single_tport is not None:
                    eq_cache[(single_tport, a, b, id_e, b)] = eq_z3
                if not eq_z3:
                    upstream_moved = True
                    break
        if not upstream_moved:
            return (
                "misposed",
                "QProd interventions outside target_ports do not vary proj_{target_ports} Sol_D relative to (1, b).",
            )
        return (
            "production",
            "QProd coupled with effective upstream interventions varying target_ports.",
        )

    if isinstance(query, QId):
        if has_reporting or has_rel_replace or has_port_set:
            return (
                "identification",
                "QId coupled with observation, calibration, or mechanism contrast edits in C.",
            )
        return (
            "misposed",
            "QId lacks observation, calibration, or mechanism contrast edits in C.",
        )

    if isinstance(query, QObs):
        return ("obstruction", "QObs reachability and step-invariant query.")

    if isinstance(query, QRule):
        return ("rule_status", "QRule constitutive rule-status fibre query.")

    if isinstance(query, QPurposeAR):
        return (
            "purpose_achievement",
            "QPurposeAR effect-subset achievement query (independent of normative relation N).",
        )

    return ("misposed", f"Unsupported query variant {type(query).__name__}.")


__all__ = [
    "DerivedRolesResult",
    "projections_equal",
    "derive_roles",
    "infer_respect",
]
