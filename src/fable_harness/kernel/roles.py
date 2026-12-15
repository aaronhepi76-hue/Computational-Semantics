"""Z3 projection equivalence, interventional role derivation, and respect classifier."""

from __future__ import annotations

from collections import deque
from collections.abc import Callable
from dataclasses import dataclass
import hashlib
import itertools
import time
from typing import Literal

import z3

from fable_harness.ir.base import SemanticsMode, StrictModel
from fable_harness.ir.errors import CFSIRError, FootprintViolationError
from fable_harness.ir.organization import (
    EditCompDeleteTag,
    EditCompositeTag,
    EditPortSetTag,
    EditRelationReplaceTag,
    EditReportingTag,
    OrganizationIR,
)
from fable_harness.ir.question import (
    QAttribute,
    QConsistent,
    QId,
    QObs,
    QProd,
    QPurposeAR,
    QRule,
    QueryAST,
    RespectKind,
)
from fable_harness.kernel.algebra_checks import (
    check_boundary_baseline_closure,
    validate_static_and_algebra,
)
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


def _has_quantifier(expr: z3.ExprRef, deadline: float | None = None) -> bool:
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _has_quantifier.")
    seen: set[int] = set()
    stack: list[z3.ExprRef] = [expr]
    steps = 0
    while stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _has_quantifier.")
        cur = stack.pop()
        cid = cur.get_id()
        if cid in seen:
            continue
        seen.add(cid)
        if z3.is_quantifier(cur):
            return True
        stack.extend(cur.children())
    return False


def _collect_z3_sym_names(expr: z3.ExprRef, deadline: float | None = None) -> set[str]:
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _collect_z3_sym_names.")
    names: set[str] = set()
    seen: set[int] = set()
    stack: list[z3.ExprRef] = [expr]
    steps = 0
    while stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _collect_z3_sym_names.")
        cur = stack.pop()
        cid = cur.get_id()
        if cid in seen:
            continue
        seen.add(cid)
        if z3.is_quantifier(cur):
            for k in range(cur.num_vars()):
                names.add(cur.var_name(k))
            stack.append(cur.body())
            continue
        if z3.is_app(cur):
            decl = cur.decl()
            if decl.kind() in (z3.Z3_OP_UNINTERPRETED, z3.Z3_OP_DT_CONSTRUCTOR):
                names.add(decl.name())
            stack.extend(cur.children())
    return names


def _alloc_fresh_sym(
    base_name: str,
    sort: z3.SortRef,
    avoid_names: set[str],
) -> z3.ExprRef:
    cand = base_name
    if cand in avoid_names:
        suffix = 1
        while f"{base_name}__{suffix}" in avoid_names:
            suffix += 1
        cand = f"{base_name}__{suffix}"
    avoid_names.add(cand)
    return z3.Const(cand, sort)


def _sanitize_neg_mod_for_qe(
    expr: z3.BoolRef,
    ctx: z3.Context,
    deadline: float | None = None,
) -> z3.BoolRef | None:
    """Normalize negative constant Z3_OP_MOD divisors before Tactic('qe') on raw Z3 inputs."""
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _sanitize_neg_mod_for_qe.")
    seen: set[int] = set()
    stack: list[z3.ExprRef] = [expr]
    has_neg_mod = False
    has_quant = False
    steps = 0
    while stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _sanitize_neg_mod_for_qe.")
        cur = stack.pop()
        cid = cur.get_id()
        if cid in seen:
            continue
        seen.add(cid)
        if z3.is_quantifier(cur):
            has_quant = True
            stack.append(cur.body())
            continue
        if z3.is_app(cur):
            if cur.decl().kind() == z3.Z3_OP_MOD and cur.num_args() == 2:
                rhs = cur.arg(1)
                if z3.is_int_value(rhs):
                    s_rhs = rhs
                else:
                    if deadline is not None and time.perf_counter() >= deadline:
                        raise TimeoutError("Z3 timeout budget exhausted in _sanitize_neg_mod_for_qe.")
                    s_rhs = z3.simplify(rhs)
                if z3.is_int_value(s_rhs) and s_rhs.as_long() < 0:
                    has_neg_mod = True
            stack.extend(cur.children())
    if not has_neg_mod:
        return expr
    if has_quant:
        return None
    memo: dict[int, z3.ExprRef] = {}
    post_stack: list[tuple[z3.ExprRef, bool]] = [(expr, False)]
    while post_stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _sanitize_neg_mod_for_qe.")
        cur, expanded = post_stack.pop()
        cid = cur.get_id()
        if cid in memo:
            continue
        ch = cur.children()
        if not ch:
            memo[cid] = cur
            continue
        if not expanded:
            post_stack.append((cur, True))
            for c in ch:
                if c.get_id() not in memo:
                    post_stack.append((c, False))
            continue
        new_ch = [memo[c.get_id()] for c in ch]
        if z3.is_app(cur) and cur.decl().kind() == z3.Z3_OP_MOD and len(new_ch) == 2:
            if z3.is_int_value(new_ch[1]):
                s_rhs = new_ch[1]
            else:
                if deadline is not None and time.perf_counter() >= deadline:
                    raise TimeoutError("Z3 timeout budget exhausted in _sanitize_neg_mod_for_qe.")
                s_rhs = z3.simplify(new_ch[1])
            if z3.is_int_value(s_rhs) and s_rhs.as_long() < 0:
                memo[cid] = new_ch[0] % z3.IntVal(abs(s_rhs.as_long()), ctx=ctx)
                continue
        if any(not z3.eq(a, b) for a, b in zip(ch, new_ch)):
            memo[cid] = cur.decl()(*new_ch)
        else:
            memo[cid] = cur
    return memo[expr.get_id()]  # type: ignore[return-value]


def _is_qe_scalar_var(v: z3.ExprRef) -> bool:
    return z3.is_real(v) or z3.is_int(v) or z3.is_bool(v)


def _has_real_term_ite(expr: z3.ExprRef, deadline: float | None = None) -> bool:
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _has_real_term_ite.")
    seen: set[int] = set()
    stack: list[z3.ExprRef] = [expr]
    steps = 0
    while stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _has_real_term_ite.")
        cur = stack.pop()
        cid = cur.get_id()
        if cid in seen:
            continue
        seen.add(cid)
        if z3.is_quantifier(cur):
            stack.append(cur.body())
            continue
        if z3.is_app(cur) and cur.decl().kind() == z3.Z3_OP_ITE and z3.is_real(cur):
            return True
        stack.extend(cur.children())
    return False


def _lift_real_term_ites_to_bool(
    expr: z3.BoolRef,
    ctx: z3.Context,
    deadline: float | None = None,
    max_atom_splits: int = 32,
    max_total_splits: int = 256,
) -> z3.BoolRef:
    """Iteratively lift QF Real Z3_OP_ITEs into Bool z3.Ifs outermost-first with zero new vars."""
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _lift_real_term_ites_to_bool.")
    if not _has_real_term_ite(expr, deadline=deadline):
        return expr

    steps = 0

    def _tick() -> None:
        nonlocal steps
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _lift_real_term_ites_to_bool.")

    bool_connectives = {
        z3.Z3_OP_AND,
        z3.Z3_OP_OR,
        z3.Z3_OP_NOT,
        z3.Z3_OP_IMPLIES,
        z3.Z3_OP_XOR,
        z3.Z3_OP_IFF,
        z3.Z3_OP_ITE,
    }
    memo: dict[int, tuple[z3.ExprRef, z3.BoolRef]] = {}
    keep_refs: list[z3.ExprRef] = [expr]
    total_splits = 0

    def _find_outermost_real_ite(atom: z3.BoolRef) -> z3.ExprRef | None:
        seen_q: set[int] = set()
        q: deque[z3.ExprRef] = deque(atom.children())
        while q:
            _tick()
            cur_n = q.popleft()
            nid = cur_n.get_id()
            if nid in seen_q:
                continue
            seen_q.add(nid)
            if z3.is_quantifier(cur_n):
                continue
            if z3.is_app(cur_n) and cur_n.decl().kind() == z3.Z3_OP_ITE and z3.is_real(cur_n):
                return cur_n
            for ch_n in cur_n.children():
                if ch_n.get_id() not in seen_q:
                    q.append(ch_n)
        return None

    def _expand_atom_iter(atom: z3.BoolRef) -> z3.BoolRef:
        nonlocal total_splits
        abox = max_atom_splits
        atom_memo: dict[int, tuple[z3.ExprRef, z3.BoolRef]] = {}
        split_children: dict[int, tuple[z3.BoolRef, z3.BoolRef, z3.BoolRef, z3.BoolRef]] = {}
        a_stack: list[tuple[z3.BoolRef, bool]] = [(atom, False)]
        while a_stack:
            _tick()
            cur_a, expanded_a = a_stack.pop()
            aid = cur_a.get_id()
            if aid in atom_memo:
                continue
            if not expanded_a:
                target = _find_outermost_real_ite(cur_a)
                if target is None:
                    atom_memo[aid] = (cur_a, cur_a)
                    continue
                if abox <= 0 or total_splits >= max_total_splits:
                    return atom
                c_raw: z3.BoolRef = target.arg(0)  # type: ignore[assignment]
                t_br = target.arg(1)
                f_br = target.arg(2)
                atom_t: z3.BoolRef = z3.substitute(cur_a, (target, t_br))  # type: ignore[assignment]
                atom_f: z3.BoolRef = z3.substitute(cur_a, (target, f_br))  # type: ignore[assignment]
                keep_refs.extend((cur_a, c_raw, atom_t, atom_f))
                if atom_t.get_id() == aid or atom_f.get_id() == aid:
                    return atom
                abox -= 1
                total_splits += 1
                c_lifted = _lift_node(c_raw)
                keep_refs.append(c_lifted)
                split_children[aid] = (cur_a, c_lifted, atom_t, atom_f)
                a_stack.append((cur_a, True))
                if atom_t.get_id() not in atom_memo:
                    a_stack.append((atom_t, False))
                if atom_f.get_id() not in atom_memo:
                    a_stack.append((atom_f, False))
            else:
                orig_a, c_lifted, atom_t, atom_f = split_children[aid]
                t_out = atom_memo[atom_t.get_id()][1]
                f_out = atom_memo[atom_f.get_id()][1]
                out_a = z3.If(c_lifted, t_out, f_out)
                keep_refs.append(out_a)
                atom_memo[aid] = (orig_a, out_a)
        return atom_memo[atom.get_id()][1]

    def _lift_node(root_n: z3.BoolRef) -> z3.BoolRef:
        p_stack: list[tuple[z3.BoolRef, bool]] = [(root_n, False)]
        while p_stack:
            _tick()
            cur, expanded = p_stack.pop()
            cid = cur.get_id()
            if cid in memo:
                continue
            if z3.is_quantifier(cur) or not z3.is_bool(cur):
                memo[cid] = (cur, cur)
                continue
            ch = cur.children()
            if not ch:
                memo[cid] = (cur, cur)
                continue
            dk = cur.decl().kind() if z3.is_app(cur) else None
            is_conn = (dk in bool_connectives) or (
                dk in (z3.Z3_OP_EQ, z3.Z3_OP_DISTINCT)
                and len(ch) >= 2
                and all(z3.is_bool(c) for c in ch)
            )
            if is_conn:
                if not expanded:
                    p_stack.append((cur, True))
                    for c in ch:
                        if c.get_id() not in memo:
                            p_stack.append((c, False))  # type: ignore[arg-type]
                    continue
                new_ch = [memo[c.get_id()][1] for c in ch]
                if any(not z3.eq(a, b) for a, b in zip(ch, new_ch)):
                    if dk == z3.Z3_OP_AND:
                        out_c = _z3_and(ctx, new_ch)
                    elif dk == z3.Z3_OP_OR:
                        out_c = _z3_or(ctx, new_ch)
                    else:
                        out_c = cur.decl()(*new_ch)  # type: ignore[assignment]
                else:
                    out_c = cur
                keep_refs.append(out_c)
                memo[cid] = (cur, out_c)
            else:
                if _find_outermost_real_ite(cur) is None:
                    memo[cid] = (cur, cur)
                    continue
                out_a = _expand_atom_iter(cur)
                keep_refs.append(out_a)
                memo[cid] = (cur, out_a)
        return memo[root_n.get_id()][1]

    return _lift_node(expr)


def _collect_z3_zero_arity_consts(
    expr: z3.ExprRef,
    deadline: float | None = None,
) -> dict[int, z3.ExprRef]:
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _collect_z3_zero_arity_consts.")
    consts: dict[int, z3.ExprRef] = {}
    seen: set[int] = set()
    stack: list[z3.ExprRef] = [expr]
    steps = 0
    while stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _collect_z3_zero_arity_consts.")
        cur = stack.pop()
        cid = cur.get_id()
        if cid in seen:
            continue
        seen.add(cid)
        if z3.is_quantifier(cur):
            stack.append(cur.body())
            continue
        if (
            z3.is_app(cur)
            and cur.decl().kind() == z3.Z3_OP_UNINTERPRETED
            and cur.num_args() == 0
        ):
            consts[cid] = cur
        stack.extend(cur.children())
    return consts


def _elim_real_term_ites_qf_fallback(
    r_expr: z3.BoolRef,
    ctx: z3.Context,
    rem_ms_fn: Callable[[], int],
    deadline: float | None = None,
    avoid_names: set[str] | None = None,
) -> tuple[z3.BoolRef, list[z3.ExprRef]]:
    if _has_quantifier(r_expr, deadline=deadline):
        return r_expr, []
    before_consts = _collect_z3_zero_arity_consts(r_expr, deadline=deadline)
    before_decl_ids = {v.decl().get_id() for v in before_consts.values()}
    rem = rem_ms_fn()
    g = z3.Goal(ctx=ctx)
    g.add(r_expr)
    try:
        res = z3.TryFor(z3.Tactic("elim-term-ite", ctx=ctx), rem)(g)
    except z3.Z3Exception:
        rem_ms_fn()
        return r_expr, []
    if len(res) == 0:
        return z3.BoolVal(False, ctx=ctx), []
    subgoals = [
        _z3_and(ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=ctx)
        for sg in res
    ]
    out = _z3_or(ctx, subgoals)
    if _has_quantifier(out, deadline=deadline):
        return r_expr, []
    after_consts = _collect_z3_zero_arity_consts(out, deadline=deadline)
    raw_new_vars = [
        after_consts[cid]
        for cid in sorted(
            after_consts,
            key=lambda c: (after_consts[c].decl().name(), c),
        )
        if cid not in before_consts and after_consts[cid].decl().get_id() not in before_decl_ids
    ]
    if not raw_new_vars:
        return out, []
    local_avoid = (
        (set(avoid_names) if avoid_names is not None else set())
        | _collect_z3_sym_names(r_expr, deadline=deadline)
        | _collect_z3_sym_names(out, deadline=deadline)
    )
    renamed_vars = [
        _alloc_fresh_sym(f"__ite_fb_{idx}", v.sort(), local_avoid)
        for idx, v in enumerate(raw_new_vars)
    ]
    keep_refs: list[z3.ExprRef] = [
        r_expr,
        out,
        *before_consts.values(),
        *after_consts.values(),
        *raw_new_vars,
        *renamed_vars,
    ]
    rem_ms_fn()
    out_renamed: z3.BoolRef = z3.substitute(out, list(zip(raw_new_vars, renamed_vars)))  # type: ignore[assignment]
    keep_refs.append(out_renamed)
    return out_renamed, renamed_vars


def _split_mixed_formula(
    phi: z3.BoolRef,
    ctx: z3.Context,
    avoid_names: set[str],
    tag: str,
    deadline: float | None = None,
    shared_ite_cache: dict[int, tuple[z3.ExprRef, z3.ExprRef]] | None = None,
) -> tuple[
    list[z3.BoolRef],
    z3.BoolRef,
    z3.BoolRef,
    list[z3.ExprRef],
    list[z3.ExprRef],
    list[z3.ExprRef],
] | None:
    """Purify Real/cross-sort term-Ifs and polarity-split mixed formulas across Boolean interfaces."""
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
    steps = 0
    # Step 1: Iterative bottom-up pass lifting Real term-Ifs, cross-sort discrete term-Ifs,
    # and constant ToReal(IntNumRef); abort cleanly on quantifiers or non-constant cross-sort casts.
    lift_memo: dict[int, tuple[z3.ExprRef, z3.ExprRef, bool, bool]] = {}
    aux_real_vars: list[z3.ExprRef] = []
    aux_disc_vars: list[z3.ExprRef] = []
    extra_constraints: list[z3.BoolRef] = []
    post_stack: list[tuple[z3.ExprRef, bool]] = [(phi, False)]

    while post_stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
        cur, expanded = post_stack.pop()
        cid = cur.get_id()
        if cid in lift_memo:
            continue
        if z3.is_quantifier(cur):
            return None
        ch = cur.children()
        if not ch:
            ur = z3.is_real(cur)
            ud = (
                z3.is_int(cur)
                or z3.is_bv(cur)
                or cur.sort().kind() == z3.Z3_DATATYPE_SORT
                or (
                    z3.is_app(cur)
                    and cur.decl().kind() == z3.Z3_OP_UNINTERPRETED
                    and not ur
                )
            )
            lift_memo[cid] = (cur, cur, ur, ud)
            continue
        if not expanded:
            post_stack.append((cur, True))
            for c in ch:
                if c.get_id() not in lift_memo:
                    post_stack.append((c, False))
            continue

        new_ch = [lift_memo[c.get_id()][1] for c in ch]
        ch_ur = any(lift_memo[c.get_id()][2] for c in ch)
        ch_ud = any(lift_memo[c.get_id()][3] for c in ch)
        dkind = cur.decl().kind() if z3.is_app(cur) else None

        if dkind in (z3.Z3_OP_TO_INT, z3.Z3_OP_BV2INT, z3.Z3_OP_INT2BV):
            return None

        if dkind == z3.Z3_OP_TO_REAL and len(new_ch) == 1:
            arg0 = new_ch[0]
            if z3.is_int_value(arg0):
                s_arg = arg0
            else:
                if deadline is not None and time.perf_counter() >= deadline:
                    raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
                s_arg = z3.simplify(arg0)
            if not z3.is_int_value(s_arg):
                return None
            rv = z3.RealVal(s_arg.as_long(), ctx=ctx)
            lift_memo[cid] = (cur, rv, True, False)
            continue

        if dkind == z3.Z3_OP_ITE and len(new_ch) == 3:
            c_new, t_new, f_new = new_ch
            if z3.is_bool(cur):
                rebuilt_b = (
                    z3.If(c_new, t_new, f_new)
                    if any(not z3.eq(a, b) for a, b in zip(ch, new_ch))
                    else cur
                )
                lift_memo[cid] = (cur, rebuilt_b, ch_ur, ch_ud)
                continue
            if z3.is_real(cur):
                if ch_ud:
                    t_ud = lift_memo[ch[1].get_id()][3]
                    f_ud = lift_memo[ch[2].get_id()][3]
                    if t_ud or f_ud:
                        return None
                    if shared_ite_cache is not None and cid in shared_ite_cache:
                        r_aux = shared_ite_cache[cid][1]
                    else:
                        r_aux = _alloc_fresh_sym(
                            f"__mix_r_{tag}_{len(aux_real_vars)}",
                            z3.RealSort(ctx=ctx),
                            avoid_names,
                        )
                        if shared_ite_cache is not None:
                            shared_ite_cache[cid] = (cur, r_aux)
                    aux_real_vars.append(r_aux)
                    c_bool: z3.BoolRef = c_new  # type: ignore[assignment]
                    extra_constraints.append(z3.Implies(c_bool, r_aux == t_new))
                    extra_constraints.append(z3.Or(c_bool, r_aux == f_new))
                    lift_memo[cid] = (cur, r_aux, True, False)
                    continue
                rebuilt_r = (
                    z3.If(c_new, t_new, f_new)
                    if any(not z3.eq(a, b) for a, b in zip(ch, new_ch))
                    else cur
                )
                lift_memo[cid] = (cur, rebuilt_r, True, False)
                continue
            if ch_ur:
                t_ur = lift_memo[ch[1].get_id()][2]
                f_ur = lift_memo[ch[2].get_id()][2]
                if t_ur or f_ur:
                    return None
                if shared_ite_cache is not None and cid in shared_ite_cache:
                    d_aux = shared_ite_cache[cid][1]
                else:
                    d_aux = _alloc_fresh_sym(
                        f"__mix_d_{tag}_{len(aux_disc_vars)}",
                        cur.sort(),
                        avoid_names,
                    )
                    if shared_ite_cache is not None:
                        shared_ite_cache[cid] = (cur, d_aux)
                aux_disc_vars.append(d_aux)
                c_bool_d: z3.BoolRef = c_new  # type: ignore[assignment]
                extra_constraints.append(z3.Implies(c_bool_d, d_aux == t_new))
                extra_constraints.append(z3.Or(c_bool_d, d_aux == f_new))
                lift_memo[cid] = (cur, d_aux, False, True)
                continue
            rebuilt_d = (
                z3.If(c_new, t_new, f_new)
                if any(not z3.eq(a, b) for a, b in zip(ch, new_ch))
                else cur
            )
            lift_memo[cid] = (cur, rebuilt_d, False, True)
            continue

        rebuilt = (
            cur.decl()(*new_ch)
            if any(not z3.eq(a, b) for a, b in zip(ch, new_ch))
            else cur
        )
        ur = z3.is_real(cur) or ch_ur
        ud = (
            z3.is_int(cur)
            or z3.is_bv(cur)
            or cur.sort().kind() == z3.Z3_DATATYPE_SORT
            or ch_ud
        )
        if (not z3.is_bool(rebuilt)) and ur and ud:
            return None
        if z3.is_bool(rebuilt) and ur and ud:
            if dkind not in (
                z3.Z3_OP_AND,
                z3.Z3_OP_OR,
                z3.Z3_OP_NOT,
                z3.Z3_OP_IMPLIES,
                z3.Z3_OP_XOR,
                z3.Z3_OP_IFF,
                z3.Z3_OP_EQ,
                z3.Z3_OP_DISTINCT,
            ):
                return None
            if dkind in (z3.Z3_OP_EQ, z3.Z3_OP_DISTINCT) and not all(
                z3.is_bool(x) for x in new_ch
            ):
                return None
        lift_memo[cid] = (cur, rebuilt, ur, ud)

    lifted_root: z3.BoolRef = lift_memo[phi.get_id()][1]  # type: ignore[assignment]

    # Step 2: Flatten top-level And across lifted_root + extra_constraints.
    top_conjuncts: list[z3.BoolRef] = []
    seen_top: set[int] = set()
    flat_stack: list[z3.BoolRef] = [lifted_root, *extra_constraints]
    flat_stack.reverse()
    while flat_stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
        cur_b = flat_stack.pop()
        cid_b = cur_b.get_id()
        if cid_b in seen_top:
            continue
        seen_top.add(cid_b)
        if z3.is_app(cur_b) and cur_b.decl().kind() == z3.Z3_OP_AND:
            for ch_b in reversed(cur_b.children()):
                if ch_b.get_id() not in seen_top:
                    flat_stack.append(ch_b)  # type: ignore[arg-type]
        else:
            top_conjuncts.append(cur_b)

    # Step 3: Compute (uses_real, uses_disc) over top_conjuncts (retaining ExprRefs in memo).
    uses_memo: dict[int, tuple[z3.ExprRef, bool, bool]] = {}
    u_stack: list[tuple[z3.ExprRef, bool]] = [(c, False) for c in top_conjuncts]
    while u_stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
        cur, expanded = u_stack.pop()
        cid = cur.get_id()
        if cid in uses_memo:
            continue
        ch = cur.children()
        if not ch:
            ur = z3.is_real(cur)
            ud = (
                z3.is_int(cur)
                or z3.is_bv(cur)
                or cur.sort().kind() == z3.Z3_DATATYPE_SORT
                or (
                    z3.is_app(cur)
                    and cur.decl().kind() == z3.Z3_OP_UNINTERPRETED
                    and not ur
                )
            )
            uses_memo[cid] = (cur, ur, ud)
            continue
        if not expanded:
            u_stack.append((cur, True))
            for c in ch:
                if c.get_id() not in uses_memo:
                    u_stack.append((c, False))
            continue
        ur = z3.is_real(cur) or any(uses_memo[c.get_id()][1] for c in ch)
        ud = (
            z3.is_int(cur)
            or z3.is_bv(cur)
            or cur.sort().kind() == z3.Z3_DATATYPE_SORT
            or any(uses_memo[c.get_id()][2] for c in ch)
        )
        uses_memo[cid] = (cur, ur, ud)

    d_top: list[z3.BoolRef] = []
    r_top: list[z3.BoolRef] = []
    mixed_raw: list[z3.BoolRef] = []
    for conj in top_conjuncts:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
        _, ur, ud = uses_memo[conj.get_id()]
        if not ur:
            d_top.append(conj)
        elif not ud:
            r_top.append(conj)
        else:
            mixed_raw.append(conj)

    keep_asts: list[z3.ExprRef] = [lifted_root, *top_conjuncts]
    if not mixed_raw:
        return (
            [],
            _z3_and(ctx, d_top),
            _z3_and(ctx, r_top),
            aux_real_vars,
            aux_disc_vars,
            keep_asts,
        )

    # Step 3b: Group >= 2 pure-discrete siblings inside mixed And/Or nodes.
    group_memo: dict[int, tuple[z3.ExprRef, z3.ExprRef]] = {}
    g_stack: list[tuple[z3.ExprRef, bool]] = [(c, False) for c in mixed_raw]
    while g_stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
        cur, expanded = g_stack.pop()
        cid = cur.get_id()
        if cid in group_memo:
            continue
        _, ur, ud = uses_memo[cid]
        if not (ur and ud):
            group_memo[cid] = (cur, cur)
            continue
        ch = cur.children()
        if not ch:
            group_memo[cid] = (cur, cur)
            continue
        if not expanded:
            g_stack.append((cur, True))
            for c in ch:
                if c.get_id() not in group_memo:
                    g_stack.append((c, False))
            continue
        new_ch = [group_memo[c.get_id()][1] for c in ch]
        dkind = cur.decl().kind() if z3.is_app(cur) else None
        if dkind in (z3.Z3_OP_AND, z3.Z3_OP_OR):
            disc_ch = [
                c
                for c in new_ch
                if uses_memo[c.get_id()][2] and not uses_memo[c.get_id()][1]
            ]
            other_ch = [
                c
                for c in new_ch
                if not (uses_memo[c.get_id()][2] and not uses_memo[c.get_id()][1])
            ]
            if len(disc_ch) >= 2 and other_ch:
                if dkind == z3.Z3_OP_AND:
                    d_grp = _z3_and(ctx, disc_ch)  # type: ignore[arg-type]
                    rebuilt_g: z3.ExprRef = _z3_and(ctx, [d_grp, *other_ch])  # type: ignore[arg-type]
                else:
                    d_grp = _z3_or(ctx, disc_ch)  # type: ignore[arg-type]
                    rebuilt_g = _z3_or(ctx, [d_grp, *other_ch])  # type: ignore[arg-type]
                uses_memo[d_grp.get_id()] = (d_grp, False, True)
                uses_memo[rebuilt_g.get_id()] = (rebuilt_g, True, True)
                keep_asts.append(d_grp)
                keep_asts.append(rebuilt_g)
                group_memo[cid] = (cur, rebuilt_g)
                continue
        if any(not z3.eq(a, b) for a, b in zip(ch, new_ch)):
            rebuilt_other = cur.decl()(*new_ch)
            uses_memo[rebuilt_other.get_id()] = (rebuilt_other, ur, ud)
            keep_asts.append(rebuilt_other)
            group_memo[cid] = (cur, rebuilt_other)
        else:
            group_memo[cid] = (cur, cur)

    mixed_raw = [group_memo[c.get_id()][1] for c in mixed_raw]  # type: ignore[misc]

    # Step 4: Polarity propagation (1=pos, 2=neg, 3=both) over mixed_raw.
    pol_mask: dict[int, int] = {}
    seen_pol: set[tuple[int, int]] = set()
    pol_stack: list[tuple[z3.ExprRef, int]] = [(c, 1) for c in mixed_raw]
    while pol_stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
        cur, pm = pol_stack.pop()
        cid = cur.get_id()
        if (cid, pm) in seen_pol:
            continue
        seen_pol.add((cid, pm))
        pol_mask[cid] = pol_mask.get(cid, 0) | pm
        _, ur, ud = uses_memo[cid]
        if not ur:
            if (
                ud
                and z3.is_app(cur)
                and cur.decl().kind() == z3.Z3_OP_NOT
                and cur.num_args() == 1
                and uses_memo[cur.arg(0).get_id()][2]
            ):
                pol_stack.append((cur.arg(0), 3 - pm if pm in (1, 2) else 3))
            continue
        if not ud:
            continue
        ch = cur.children()
        dkind = cur.decl().kind() if z3.is_app(cur) else None
        if dkind in (z3.Z3_OP_AND, z3.Z3_OP_OR):
            for c in ch:
                pol_stack.append((c, pm))
        elif dkind == z3.Z3_OP_NOT and len(ch) == 1:
            pol_stack.append((ch[0], 3 - pm if pm in (1, 2) else 3))
        elif dkind == z3.Z3_OP_IMPLIES and len(ch) == 2:
            pol_stack.append((ch[0], 3 - pm if pm in (1, 2) else 3))
            pol_stack.append((ch[1], pm))
        elif dkind == z3.Z3_OP_ITE and len(ch) == 3:
            pol_stack.append((ch[0], 3))
            pol_stack.append((ch[1], pm))
            pol_stack.append((ch[2], pm))
        else:
            for c in ch:
                pol_stack.append((c, 3))

    # Step 5: Replace maximal pure-discrete Bool subtrees with polarity-aware interface Bools.
    iface_vars: list[z3.BoolRef] = []
    iface_defs: list[z3.BoolRef] = []
    disc_to_iface: dict[int, tuple[z3.ExprRef, z3.BoolRef]] = {}
    rep_memo: dict[int, z3.ExprRef] = {}
    rep_stack: list[tuple[z3.ExprRef, bool]] = [(c, False) for c in mixed_raw]

    while rep_stack:
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _split_mixed_formula.")
        cur, expanded = rep_stack.pop()
        cid = cur.get_id()
        if cid in rep_memo:
            continue
        _, ur, ud = uses_memo[cid]
        if not ur:
            if not ud:
                rep_memo[cid] = cur
            elif (
                z3.is_app(cur)
                and cur.decl().kind() == z3.Z3_OP_NOT
                and cur.num_args() == 1
                and uses_memo[cur.arg(0).get_id()][2]
            ):
                arg0 = cur.arg(0)
                a0id = arg0.get_id()
                if a0id in rep_memo:
                    rep_memo[cid] = z3.Not(rep_memo[a0id])
                elif not expanded:
                    rep_stack.append((cur, True))
                    rep_stack.append((arg0, False))
                else:
                    rep_memo[cid] = z3.Not(rep_memo[a0id])
            else:
                if cid not in disc_to_iface:
                    b_k: z3.BoolRef = _alloc_fresh_sym(
                        f"__mix_b_{tag}_{len(iface_vars)}",
                        z3.BoolSort(ctx=ctx),
                        avoid_names,
                    )  # type: ignore[assignment]
                    iface_vars.append(b_k)
                    disc_to_iface[cid] = (cur, b_k)
                    pm = pol_mask.get(cid, 3)
                    cur_bool: z3.BoolRef = cur  # type: ignore[assignment]
                    if pm == 1:
                        iface_defs.append(z3.Implies(b_k, cur_bool))
                    elif pm == 2:
                        iface_defs.append(z3.Implies(cur_bool, b_k))
                    else:
                        iface_defs.append(b_k == cur_bool)
                rep_memo[cid] = disc_to_iface[cid][1]
            continue
        if not ud:
            rep_memo[cid] = cur
            continue
        ch = cur.children()
        if not ch:
            rep_memo[cid] = cur
            continue
        if not expanded:
            rep_stack.append((cur, True))
            for c in ch:
                if c.get_id() not in rep_memo:
                    rep_stack.append((c, False))
            continue
        new_ch = [rep_memo[c.get_id()] for c in ch]
        rep_memo[cid] = (
            cur.decl()(*new_ch)
            if any(not z3.eq(a, b) for a, b in zip(ch, new_ch))
            else cur
        )

    keep_asts.extend(rep_memo.values())
    disc_phi = _z3_and(ctx, d_top + iface_defs)
    real_phi = _z3_and(ctx, r_top + [rep_memo[c.get_id()] for c in mixed_raw])  # type: ignore[misc]
    return iface_vars, disc_phi, real_phi, aux_real_vars, aux_disc_vars, keep_asts


def _elim_real_term_ites_for_nlqsat(
    expr: z3.BoolRef,
    ctx: z3.Context,
    deadline: float | None = None,
    max_atom_exp: int = 16,
) -> z3.BoolRef:
    """Eliminate Real-sorted Z3_OP_ITE without UF Skolems prior to purify-arith + nlqsat."""
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _elim_real_term_ites_for_nlqsat.")
    steps = 0

    def _tick() -> None:
        nonlocal steps
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _elim_real_term_ites_for_nlqsat.")

    has_memo: dict[int, tuple[z3.ExprRef, bool]] = {}

    def _has_real_ite(node: z3.ExprRef) -> bool:
        nid = node.get_id()
        ent = has_memo.get(nid)
        if ent is not None:
            return ent[1]
        st: list[tuple[z3.ExprRef, bool]] = [(node, False)]
        while st:
            _tick()
            cur, exp = st.pop()
            cid = cur.get_id()
            if cid in has_memo:
                continue
            if z3.is_quantifier(cur):
                b = cur.body()
                bid = b.get_id()
                bent = has_memo.get(bid)
                if bent is not None:
                    has_memo[cid] = (cur, bent[1])
                elif not exp:
                    st.append((cur, True))
                    st.append((b, False))
                else:
                    has_memo[cid] = (cur, has_memo[bid][1])
                continue
            if z3.is_app(cur) and cur.decl().kind() == z3.Z3_OP_ITE and z3.is_real(cur):
                has_memo[cid] = (cur, True)
                continue
            ch = cur.children()
            if not ch:
                has_memo[cid] = (cur, False)
                continue
            if not exp:
                st.append((cur, True))
                for c in ch:
                    if c.get_id() not in has_memo:
                        st.append((c, False))
                continue
            has_memo[cid] = (cur, any(has_memo[c.get_id()][1] for c in ch))
        return has_memo[nid][1]

    if not _has_real_ite(expr):
        return expr

    avoid = _collect_z3_sym_names(expr, deadline=deadline)
    memo: dict[tuple[int, bool], tuple[z3.ExprRef, z3.ExprRef]] = {}
    keep_refs: list[z3.ExprRef] = [expr]
    q_idx = [0]
    r_idx = [0]

    def _find_top_real_ite(atom: z3.BoolRef) -> z3.ExprRef | None:
        seen_q: set[int] = set()
        q: deque[z3.ExprRef] = deque(atom.children())
        while q:
            _tick()
            cur = q.popleft()
            cid = cur.get_id()
            if cid in seen_q:
                continue
            seen_q.add(cid)
            if z3.is_quantifier(cur):
                continue
            if z3.is_app(cur) and cur.decl().kind() == z3.Z3_OP_ITE and z3.is_real(cur):
                return cur
            for c in cur.children():
                if c.get_id() not in seen_q:
                    q.append(c)
        return None

    def _lift_atom_ites(atom: z3.BoolRef, prefer_forall: bool) -> z3.BoolRef:
        lifted_vars: list[z3.ExprRef] = []
        constraints: list[z3.BoolRef] = []
        lmemo: dict[int, tuple[z3.ExprRef, z3.ExprRef]] = {}
        w_children: dict[int, tuple[z3.ExprRef, list[z3.ExprRef], z3.BoolRef | None]] = {}
        w_stack: list[tuple[z3.ExprRef, bool]] = [(atom, False)]
        while w_stack:
            _tick()
            cur_w, exp_w = w_stack.pop()
            wid = cur_w.get_id()
            if wid in lmemo:
                continue
            if z3.is_quantifier(cur_w):
                lmemo[wid] = (cur_w, cur_w)
                continue
            ch_w = cur_w.children()
            if not ch_w:
                lmemo[wid] = (cur_w, cur_w)
                continue
            is_r_ite = (
                z3.is_app(cur_w)
                and cur_w.decl().kind() == z3.Z3_OP_ITE
                and z3.is_real(cur_w)
            )
            if not exp_w:
                if is_r_ite:
                    c_w: z3.BoolRef = _tx(cur_w.arg(0), False)  # type: ignore[assignment]
                    keep_refs.append(c_w)
                    t_w = cur_w.arg(1)
                    e_w = cur_w.arg(2)
                    w_children[wid] = (cur_w, [t_w, e_w], c_w)
                    w_stack.append((cur_w, True))
                    if t_w.get_id() not in lmemo:
                        w_stack.append((t_w, False))
                    if e_w.get_id() not in lmemo:
                        w_stack.append((e_w, False))
                else:
                    w_children[wid] = (cur_w, ch_w, None)
                    w_stack.append((cur_w, True))
                    for c in ch_w:
                        if c.get_id() not in lmemo:
                            w_stack.append((c, False))
            else:
                orig_w, deps, c_lifted_w = w_children[wid]
                if c_lifted_w is not None:
                    t_r = lmemo[deps[0].get_id()][1]
                    e_r = lmemo[deps[1].get_id()][1]
                    rv = _alloc_fresh_sym(f"__nlq_ite_{r_idx[0]}", z3.RealSort(ctx=ctx), avoid)
                    r_idx[0] += 1
                    lifted_vars.append(rv)
                    constraints.append(z3.If(c_lifted_w, rv == t_r, rv == e_r))
                    lmemo[wid] = (orig_w, rv)
                else:
                    nch = [lmemo[c.get_id()][1] for c in deps]
                    res_w = (
                        orig_w.decl()(*nch)
                        if any(not z3.eq(a, b) for a, b in zip(deps, nch))
                        else orig_w
                    )
                    lmemo[wid] = (orig_w, res_w)
        new_atom = lmemo[atom.get_id()][1]
        keep_refs.append(new_atom)
        if not lifted_vars:
            return new_atom  # type: ignore[return-value]
        if prefer_forall:
            res_q: z3.BoolRef = z3.ForAll(
                lifted_vars, z3.Implies(_z3_and(ctx, constraints), new_atom)  # type: ignore[arg-type]
            )
        else:
            res_q = z3.Exists(lifted_vars, _z3_and(ctx, [new_atom, *constraints]))  # type: ignore[arg-type]
        keep_refs.append(res_q)
        return res_q

    def _expand_atom(atom: z3.BoolRef, prefer_forall: bool) -> z3.BoolRef:
        expansions = [0]

        def _split(cur_atom: z3.BoolRef) -> z3.BoolRef:
            _tick()
            ite = _find_top_real_ite(cur_atom)
            if ite is None:
                return cur_atom
            expansions[0] += 1
            if expansions[0] > max_atom_exp:
                return _lift_atom_ites(cur_atom, prefer_forall)
            cond_b: z3.BoolRef = _tx(ite.arg(0), False)  # type: ignore[assignment]
            t_b: z3.BoolRef = z3.substitute(cur_atom, (ite, ite.arg(1)))  # type: ignore[assignment]
            e_b: z3.BoolRef = z3.substitute(cur_atom, (ite, ite.arg(2)))  # type: ignore[assignment]
            keep_refs.extend((cur_atom, cond_b, t_b, e_b))
            if z3.eq(t_b, cur_atom) or z3.eq(e_b, cur_atom):
                return _lift_atom_ites(cur_atom, prefer_forall)
            res_if = z3.If(cond_b, _split(t_b), _split(e_b))
            keep_refs.append(res_if)
            return res_if

        return _split(atom)

    def _tx(root_n: z3.ExprRef, root_pref: bool) -> z3.ExprRef:
        root_key = (root_n.get_id(), root_pref)
        ment = memo.get(root_key)
        if ment is not None:
            return ment[1]
        tx_stack: list[tuple[z3.ExprRef, bool, bool]] = [(root_n, root_pref, False)]
        q_open: dict[tuple[int, bool], tuple[z3.ExprRef, list[z3.ExprRef], z3.ExprRef, bool]] = {}
        conn_ch: dict[tuple[int, bool], tuple[z3.ExprRef, list[z3.ExprRef], list[bool]]] = {}
        while tx_stack:
            _tick()
            n, pref, expanded = tx_stack.pop()
            mkey = (n.get_id(), pref)
            if mkey in memo:
                continue
            if not _has_real_ite(n):
                memo[mkey] = (n, n)
                continue
            if z3.is_quantifier(n):
                if not (n.is_forall() or n.is_exists()):
                    memo[mkey] = (n, n)
                    continue
                if not expanded:
                    nv = n.num_vars()
                    vs = []
                    for i in range(nv):
                        vs.append(_alloc_fresh_sym(f"__nlq_qv_{q_idx[0]}", n.var_sort(i), avoid))
                        q_idx[0] += 1
                    opened = z3.substitute_vars(n.body(), *reversed(vs))
                    keep_refs.append(opened)
                    is_fa = n.is_forall()
                    q_open[mkey] = (n, vs, opened, is_fa)
                    tx_stack.append((n, pref, True))
                    if (opened.get_id(), is_fa) not in memo:
                        tx_stack.append((opened, is_fa, False))
                else:
                    _, vs, opened, is_fa = q_open[mkey]
                    new_body = memo[(opened.get_id(), is_fa)][1]
                    res = z3.ForAll(vs, new_body) if is_fa else z3.Exists(vs, new_body)
                    keep_refs.append(res)
                    memo[mkey] = (n, res)
                continue
            if not z3.is_bool(n):
                memo[mkey] = (n, n)
                continue
            dk = n.decl().kind() if z3.is_app(n) else None
            ch = n.children()
            is_conn = False
            child_prefs: list[bool] = []
            if dk in (z3.Z3_OP_AND, z3.Z3_OP_OR) and ch:
                is_conn = True
                child_prefs = [pref] * len(ch)
            elif dk == z3.Z3_OP_NOT and len(ch) == 1:
                is_conn = True
                child_prefs = [not pref]
            elif dk == z3.Z3_OP_IMPLIES and len(ch) == 2:
                is_conn = True
                child_prefs = [not pref, pref]
            elif dk in (z3.Z3_OP_XOR, z3.Z3_OP_IFF) and ch:
                is_conn = True
                child_prefs = [False] * len(ch)
            elif dk == z3.Z3_OP_ITE and len(ch) == 3:
                is_conn = True
                child_prefs = [False, pref, pref]
            elif (
                dk in (z3.Z3_OP_EQ, z3.Z3_OP_DISTINCT)
                and len(ch) >= 2
                and all(z3.is_bool(c) for c in ch)
            ):
                is_conn = True
                child_prefs = [False] * len(ch)
            if is_conn:
                if not expanded:
                    conn_ch[mkey] = (n, ch, child_prefs)
                    tx_stack.append((n, pref, True))
                    for c, cp in zip(ch, child_prefs):
                        if (c.get_id(), cp) not in memo:
                            tx_stack.append((c, cp, False))
                else:
                    _, ch_list, cprefs = conn_ch[mkey]
                    nch = [memo[(c.get_id(), cp)][1] for c, cp in zip(ch_list, cprefs)]
                    if any(not z3.eq(a, b) for a, b in zip(ch_list, nch)):
                        if dk == z3.Z3_OP_AND:
                            res = _z3_and(ctx, nch)  # type: ignore[arg-type]
                        elif dk == z3.Z3_OP_OR:
                            res = _z3_or(ctx, nch)  # type: ignore[arg-type]
                        else:
                            res = n.decl()(*nch)
                    else:
                        res = n
                    keep_refs.append(res)
                    memo[mkey] = (n, res)
            else:
                res = _expand_atom(n, pref)  # type: ignore[arg-type]
                keep_refs.append(res)
                memo[mkey] = (n, res)
        return memo[root_key][1]

    return _tx(expr, False)  # type: ignore[return-value]


def _nlqsat_sat(
    closed_formula: z3.BoolRef,
    ctx: z3.Context,
    timeout_ms: int,
    deadline: float | None = None,
) -> bool | None:
    t_nlq = time.perf_counter()
    eff_ms = max(1, int(timeout_ms))
    if deadline is not None:
        dl_rem = (deadline - t_nlq) * 1000.0
        if dl_rem <= 0.0:
            raise TimeoutError("Z3 timeout budget exhausted in _nlqsat_sat.")
        eff_ms = min(eff_ms, max(1, int(dl_rem)))
    clean_formula = _elim_real_term_ites_for_nlqsat(closed_formula, ctx, deadline=deadline)
    now_tac = time.perf_counter()
    if deadline is not None and now_tac >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _nlqsat_sat.")
    rem_tac = eff_ms - (now_tac - t_nlq) * 1000.0
    if deadline is not None:
        rem_tac = min(rem_tac, (deadline - now_tac) * 1000.0)
    if rem_tac <= 0.0:
        return None
    tac_ms = max(1, int(rem_tac))
    g = z3.Goal(ctx=ctx)
    g.add(clean_formula)
    tactic = z3.TryFor(
        z3.Then(
            z3.Tactic("purify-arith", ctx=ctx),
            z3.Tactic("nlqsat", ctx=ctx),
        ),
        tac_ms,
    )
    try:
        res = tactic(g)
    except z3.Z3Exception as exc:
        now_exc = time.perf_counter()
        if deadline is not None and now_exc >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _nlqsat_sat.")
        if "canceled" in str(exc).lower():
            return None
        rem_fb = eff_ms - (now_exc - t_nlq) * 1000.0
        if deadline is not None:
            rem_fb = min(rem_fb, (deadline - now_exc) * 1000.0)
        if rem_fb <= 0.0:
            return None
        try:
            res = z3.TryFor(
                z3.Then(
                    z3.Tactic("simplify", ctx=ctx),
                    z3.Tactic("nlqsat", ctx=ctx),
                ),
                max(1, int(rem_fb)),
            )(g)
        except z3.Z3Exception:
            if deadline is not None and time.perf_counter() >= deadline:
                raise TimeoutError("Z3 timeout budget exhausted in _nlqsat_sat.")
            return None
    if len(res) == 0:
        return False
    for sg in res:
        if len(sg) == 0:
            return True
    out = _z3_or(
        ctx,
        [
            _z3_and(ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=ctx)
            for sg in res
        ],
    )
    if z3.is_true(out):
        return True
    if z3.is_false(out):
        return False
    if not _has_quantifier(out, deadline=deadline):
        now = time.perf_counter()
        if deadline is not None and now >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _nlqsat_sat.")
        rem_local = eff_ms - (now - t_nlq) * 1000.0
        if deadline is not None:
            rem_local = min(rem_local, (deadline - now) * 1000.0)
        if rem_local <= 0.0:
            return None
        s = z3.SolverFor("QF_NRA", ctx=ctx)
        s.set("timeout", max(1, int(rem_local)))
        s.add(out)
        r = s.check()
        if r == z3.sat:
            return True
        if r == z3.unsat:
            return False
    return None


def _real_is_sat(
    r_expr: z3.BoolRef,
    free_vars: list[z3.ExprRef],
    ctx: z3.Context,
    rem_ms_fn: Callable[[], int],
    t0: float,
    eff_timeout: int,
    avoid_names: set[str],
) -> bool:
    deadline = t0 + eff_timeout / 1000.0
    rem = rem_ms_fn()
    has_q = _has_quantifier(r_expr, deadline=deadline)
    s = z3.SolverFor("NRA" if has_q else "QF_NRA", ctx=ctx)
    s_to = min(rem, max(40, min(150, rem // 3))) if (has_q and rem > 100) else rem
    s.set("timeout", s_to)
    s.add(r_expr)
    res = s.check()
    if res == z3.sat:
        return True
    if res == z3.unsat:
        return False
    rem_ms_fn()
    if (time.perf_counter() - t0) * 1000.0 >= 0.85 * eff_timeout:
        raise TimeoutError("Z3 timeout/unknown checking pure Real satisfiability.")
    expr_consts = _collect_z3_zero_arity_consts(r_expr, deadline=deadline)
    fvs = [v for v in free_vars if v.get_id() in expr_consts]
    if fvs:
        expr_syms = _collect_z3_sym_names(r_expr, deadline=deadline)
        local_avoid = set(avoid_names) | expr_syms
        fresh_fvs = [
            _alloc_fresh_sym(f"__nlq_s_{idx}", v.sort(), local_avoid)
            for idx, v in enumerate(fvs)
        ]
        rem_ms_fn()
        closed = z3.Exists(fresh_fvs, z3.substitute(r_expr, list(zip(fvs, fresh_fvs))))
    else:
        closed = r_expr
    sat_opt = _nlqsat_sat(closed, ctx, rem_ms_fn(), deadline=deadline)
    if sat_opt is not None:
        return sat_opt
    raise TimeoutError("Z3 timeout/unknown in nlqsat pure Real satisfiability check.")


def _real_check_equiv(
    q1: z3.BoolRef,
    q2: z3.BoolRef,
    proj_real: list[z3.ExprRef],
    ctx: z3.Context,
    rem_ms_fn: Callable[[], int],
    t0: float,
    eff_timeout: int,
    avoid_names: set[str],
) -> bool:
    if z3.eq(q1, q2):
        return True
    deadline = t0 + eff_timeout / 1000.0
    rem = rem_ms_fn()
    diff = q1 != q2
    has_q = _has_quantifier(diff, deadline=deadline)
    s = z3.SolverFor("NRA" if has_q else "QF_NRA", ctx=ctx)
    s_to = min(rem, max(40, min(150, rem // 3))) if (has_q and rem > 100) else rem
    s.set("timeout", s_to)
    s.add(diff)
    res = s.check()
    if res == z3.unsat:
        return True
    if res == z3.sat:
        return False
    rem_ms_fn()
    if (time.perf_counter() - t0) * 1000.0 >= 0.85 * eff_timeout:
        raise TimeoutError("Z3 timeout/unknown checking pure Real projection equivalence.")
    diff_consts = _collect_z3_zero_arity_consts(diff, deadline=deadline)
    fvs = [v for v in proj_real if v.get_id() in diff_consts]
    if fvs:
        diff_syms = _collect_z3_sym_names(diff, deadline=deadline)
        local_avoid = set(avoid_names) | diff_syms
        fresh_fvs = [
            _alloc_fresh_sym(f"__nlq_eq_{idx}", v.sort(), local_avoid)
            for idx, v in enumerate(fvs)
        ]
        rem_ms_fn()
        closed = z3.Exists(fresh_fvs, z3.substitute(diff, list(zip(fvs, fresh_fvs))))
    else:
        closed = diff
    sat_opt = _nlqsat_sat(closed, ctx, rem_ms_fn(), deadline=deadline)
    if sat_opt is False:
        return True
    if sat_opt is True:
        return False
    raise TimeoutError("Z3 timeout/unknown in nlqsat Real equivalence check.")


def _pure_discrete_proj_eq(
    d1: z3.BoolRef,
    other1_all: list[z3.ExprRef],
    d2: z3.BoolRef,
    other2_all: list[z3.ExprRef],
    ctx: z3.Context,
    rem_ms_fn: Callable[[], int],
    avoid_names: set[str],
    deadline: float | None = None,
) -> bool:
    d1_consts = _collect_z3_zero_arity_consts(d1, deadline=deadline)
    d2_consts = _collect_z3_zero_arity_consts(d2, deadline=deadline)
    o1 = [v for v in other1_all if v.get_id() in d1_consts]
    o2 = [v for v in other2_all if v.get_id() in d2_consts]
    if not o1 and not o2:
        rem = rem_ms_fn()
        s = z3.Solver(ctx=ctx)
        s.set("timeout", rem)
        s.add(d1 != d2)
        r = s.check()
        if r == z3.unknown:
            raise TimeoutError("Z3 timeout/unknown checking pure discrete projection equivalence.")
        return r == z3.unsat

    d1_syms = _collect_z3_sym_names(d1, deadline=deadline)
    d2_syms = _collect_z3_sym_names(d2, deadline=deadline)
    local_avoid = set(avoid_names) | d1_syms | d2_syms
    rem_ms_fn()
    s_fwd = z3.Solver(ctx=ctx)
    if o2:
        s_fwd.set("mbqi", True)
        w2 = [_alloc_fresh_sym(f"__pd_w2_{idx}", v.sort(), local_avoid) for idx, v in enumerate(o2)]
        d2_ren = z3.substitute(d2, list(zip(o2, w2)))
        s_fwd.add(d1, z3.ForAll(w2, z3.Not(d2_ren)))
    else:
        s_fwd.add(d1, z3.Not(d2))
    s_fwd.set("timeout", rem_ms_fn())
    r_fwd = s_fwd.check()
    if r_fwd == z3.unknown:
        raise TimeoutError("Z3 timeout/unknown in pure discrete forward projection check.")
    if r_fwd == z3.sat:
        return False

    rem_ms_fn()
    s_bwd = z3.Solver(ctx=ctx)
    if o1:
        s_bwd.set("mbqi", True)
        w1 = [_alloc_fresh_sym(f"__pd_w1_{idx}", v.sort(), local_avoid) for idx, v in enumerate(o1)]
        d1_ren = z3.substitute(d1, list(zip(o1, w1)))
        s_bwd.add(d2, z3.ForAll(w1, z3.Not(d1_ren)))
    else:
        s_bwd.add(d2, z3.Not(d1))
    s_bwd.set("timeout", rem_ms_fn())
    r_bwd = s_bwd.check()
    if r_bwd == z3.unknown:
        raise TimeoutError("Z3 timeout/unknown in pure discrete backward projection check.")
    return r_bwd == z3.unsat


def _canon_comm_bool(
    expr: z3.BoolRef,
    ctx: z3.Context,
    deadline: float | None = None,
    memo: dict[int, tuple[z3.ExprRef, z3.ExprRef, bytes]] | None = None,
    sig_by_id: dict[int, tuple[z3.ExprRef, bytes]] | None = None,
) -> z3.BoolRef:
    """Iteratively flatten and canonically order associative/commutative And/Or subtrees."""
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutError("Z3 timeout budget exhausted in _canon_comm_bool.")
    if memo is None:
        memo = {}
    if sig_by_id is None:
        sig_by_id = {}
    cid_root = expr.get_id()
    if cid_root in memo:
        return memo[cid_root][1]  # type: ignore[return-value]

    steps = 0

    def _tick() -> None:
        nonlocal steps
        steps += 1
        if deadline is not None and (steps & 255) == 0 and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _canon_comm_bool.")

    # Pre-pass: O(|DAG|) boundary detection so internal same-op chains do not build O(N^2) ASTs.
    # Bitmask: 1 = AND parent, 2 = OR parent, 4 = root or non-(AND/OR) parent.
    seen_state: dict[int, int] = {}
    boundary_nodes: set[int] = set()
    p_stack: list[tuple[z3.ExprRef, int]] = [(expr, 4)]
    while p_stack:
        _tick()
        node, pbit = p_stack.pop()
        nid = node.get_id()
        if nid in memo:
            continue
        prev = seen_state.get(nid, 0)
        if (prev & pbit) == pbit:
            continue
        nxt = prev | pbit
        seen_state[nid] = nxt
        if z3.is_quantifier(node):
            continue
        dkind = node.decl().kind() if z3.is_app(node) else None
        if dkind == z3.Z3_OP_AND:
            if nxt & ~1:
                boundary_nodes.add(nid)
            if prev == 0:
                for ch_n in node.children():
                    _tick()
                    p_stack.append((ch_n, 1))
        elif dkind == z3.Z3_OP_OR:
            if nxt & ~2:
                boundary_nodes.add(nid)
            if prev == 0:
                for ch_n in node.children():
                    _tick()
                    p_stack.append((ch_n, 2))
        else:
            if prev == 0:
                for ch_n in node.children():
                    _tick()
                    p_stack.append((ch_n, 4))

    frontier_cache: dict[int, list[z3.ExprRef]] = {}
    post_stack: list[tuple[z3.ExprRef, bool]] = [(expr, False)]
    while post_stack:
        _tick()
        cur, expanded = post_stack.pop()
        cid = cur.get_id()
        if cid in memo:
            continue
        if z3.is_quantifier(cur):
            h = hashlib.sha256(cur.sexpr().encode()).digest()
            memo[cid] = (cur, cur, h)
            sig_by_id[cid] = (cur, h)
            continue
        ch = cur.children()
        if not ch:
            decl = cur.decl()
            decl_tag = str(decl.get_id()) if decl.kind() == z3.Z3_OP_UNINTERPRETED else ""
            h = hashlib.sha256(
                f"L:{cur.sort().name()}:{decl_tag}:{decl.name()}:{cur.sexpr()}".encode()
            ).digest()
            memo[cid] = (cur, cur, h)
            sig_by_id[cid] = (cur, h)
            continue

        dkind = cur.decl().kind() if z3.is_app(cur) else None
        if dkind in (z3.Z3_OP_AND, z3.Z3_OP_OR):
            frontier = frontier_cache.get(cid)
            if frontier is None:
                frontier = []
                block_seen: set[int] = {cid}
                f_stack: list[z3.ExprRef] = list(reversed(ch))
                while f_stack:
                    _tick()
                    sub = f_stack.pop()
                    sid = sub.get_id()
                    if sid in block_seen:
                        continue
                    block_seen.add(sid)
                    sub_dkind = (
                        sub.decl().kind()
                        if (z3.is_app(sub) and not z3.is_quantifier(sub))
                        else None
                    )
                    if (
                        sub_dkind == dkind
                        and sub.num_args() > 0
                        and sid not in memo
                        and sid not in boundary_nodes
                    ):
                        for gc in reversed(sub.children()):
                            _tick()
                            if gc.get_id() not in block_seen:
                                f_stack.append(gc)
                    else:
                        frontier.append(sub)
                frontier_cache[cid] = frontier

            if not expanded:
                missing = [f for f in frontier if f.get_id() not in memo]
                if missing:
                    post_stack.append((cur, True))
                    for f in missing:
                        _tick()
                        post_stack.append((f, False))
                    continue

            flat: list[tuple[z3.ExprRef, bytes]] = []
            seen_ids: set[int] = set()
            for f in frontier:
                _tick()
                _, nc, nh = memo[f.get_id()]
                if z3.is_app(nc) and nc.decl().kind() == dkind and nc.num_args() > 0:
                    for sub_c in nc.children():
                        _tick()
                        sub_id = sub_c.get_id()
                        if sub_id not in seen_ids:
                            seen_ids.add(sub_id)
                            flat.append(sig_by_id[sub_id])
                else:
                    nc_id = nc.get_id()
                    if nc_id not in seen_ids:
                        seen_ids.add(nc_id)
                        flat.append((nc, nh))
            flat.sort(key=lambda item: item[1])
            if len(flat) == 1:
                out_expr, out_h = flat[0]
            else:
                flat_exprs = [item[0] for item in flat]
                out_expr = (
                    _z3_and(ctx, flat_exprs)  # type: ignore[arg-type]
                    if dkind == z3.Z3_OP_AND
                    else _z3_or(ctx, flat_exprs)  # type: ignore[arg-type]
                )
                hasher = hashlib.sha256(f"OP:{cur.decl().name()}".encode())
                for _, fh in flat:
                    _tick()
                    hasher.update(fh)
                out_h = hasher.digest()
            memo[cid] = (cur, out_expr, out_h)
            sig_by_id[out_expr.get_id()] = (out_expr, out_h)
            continue

        if not expanded:
            post_stack.append((cur, True))
            for c in ch:
                _tick()
                if c.get_id() not in memo:
                    post_stack.append((c, False))
            continue

        new_items = [memo[c.get_id()] for c in ch]
        new_ch = [item[1] for item in new_items]
        out_expr = (
            cur.decl()(*new_ch)
            if any(not z3.eq(a, b) for a, b in zip(ch, new_ch))
            else cur
        )
        decl = cur.decl()
        decl_tag = str(decl.get_id()) if decl.kind() == z3.Z3_OP_UNINTERPRETED else ""
        hasher = hashlib.sha256(f"N:{decl_tag}:{decl.name()}".encode())
        for _, _, ch_h in new_items:
            _tick()
            hasher.update(ch_h)
        out_h = hasher.digest()
        memo[cid] = (cur, out_expr, out_h)
        sig_by_id[out_expr.get_id()] = (out_expr, out_h)
    return memo[expr.get_id()][1]  # type: ignore[return-value]


def _prune_dead_aux_real_expr(
    r_expr: z3.BoolRef,
    aux_real_names: set[str],
    ctx: z3.Context,
    rem_ms_fn: Callable[[], int],
    deadline: float | None = None,
    conj_syms_cache: dict[int, tuple[z3.ExprRef, set[str]]] | None = None,
    comp_guard_cache: dict[tuple[int, int], tuple[z3.ExprRef, z3.ExprRef, bool]] | None = None,
) -> z3.BoolRef:
    """Eliminate dead existentially quantified auxiliary Real definitions cleanly via fixpoint."""
    if not aux_real_names:
        return r_expr
    if conj_syms_cache is None:
        conj_syms_cache = {}
    if comp_guard_cache is None:
        comp_guard_cache = {}

    def _check_budget() -> int:
        if deadline is not None and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _prune_dead_aux_real.")
        return rem_ms_fn()

    _check_budget()

    def _get_conj_syms(node: z3.ExprRef) -> set[str]:
        nid = node.get_id()
        ent = conj_syms_cache.get(nid)
        if ent is None:
            ent = (node, _collect_z3_sym_names(node, deadline=deadline))
            conj_syms_cache[nid] = ent
        return ent[1]

    if z3.is_app(r_expr) and r_expr.decl().kind() == z3.Z3_OP_AND:
        conjs: list[z3.ExprRef] = list(r_expr.children())
    else:
        conjs = [r_expr]

    def _is_aux_eq(node: z3.ExprRef, nm: str) -> bool:
        if z3.is_app(node) and node.decl().kind() == z3.Z3_OP_EQ and node.num_args() == 2:
            a0, a1 = node.arg(0), node.arg(1)
            if (
                z3.is_app(a0)
                and a0.decl().kind() == z3.Z3_OP_UNINTERPRETED
                and a0.decl().name() == nm
                and nm not in _get_conj_syms(a1)
            ):
                return True
            if (
                z3.is_app(a1)
                and a1.decl().kind() == z3.Z3_OP_UNINTERPRETED
                and a1.decl().name() == nm
                and nm not in _get_conj_syms(a0)
            ):
                return True
        return False

    def _extract_aux_clause(node: z3.ExprRef, nm: str) -> z3.BoolRef | None:
        if not z3.is_app(node):
            return None
        dk = node.decl().kind()
        if dk == z3.Z3_OP_IMPLIES and node.num_args() == 2:
            g, rhs = node.arg(0), node.arg(1)
            if nm not in _get_conj_syms(g) and _is_aux_eq(rhs, nm):
                return z3.Not(g)
            return None
        if dk == z3.Z3_OP_OR and node.num_args() >= 2:
            args = node.children()
            eq_idx = -1
            for idx_a, a in enumerate(args):
                if _is_aux_eq(a, nm):
                    if eq_idx != -1:
                        return None
                    eq_idx = idx_a
                elif nm in _get_conj_syms(a):
                    return None
            if eq_idx == -1:
                return None
            rest = [args[idx_a] for idx_a in range(len(args)) if idx_a != eq_idx]
            return _z3_or(ctx, rest)  # type: ignore[arg-type]
        return None

    def _strip_not(g: z3.BoolRef) -> tuple[bool, z3.BoolRef]:
        neg = False
        cur = g
        while z3.is_app(cur) and cur.decl().kind() == z3.Z3_OP_NOT and cur.num_args() == 1:
            neg = not neg
            cur = cur.arg(0)
        return neg, cur

    def _guards_complementary(g0: z3.BoolRef, g1: z3.BoolRef) -> bool:
        n0, core0 = _strip_not(g0)
        n1, core1 = _strip_not(g1)
        if n0 != n1 and z3.eq(core0, core1):
            return True
        id0, id1 = g0.get_id(), g1.get_id()
        ckey = (id0, id1) if id0 <= id1 else (id1, id0)
        cached_cg = comp_guard_cache.get(ckey)
        if cached_cg is not None:
            return cached_cg[2]
        _check_budget()
        or_simp = z3.simplify(z3.Or(g0, g1))
        if z3.is_true(or_simp):
            comp_guard_cache[ckey] = (g0, g1, True)
            return True
        rem_g = _check_budget()
        chk = z3.And(z3.Not(g0), z3.Not(g1))
        has_q_g = _has_quantifier(chk, deadline=deadline)
        s_g = z3.SolverFor("NRA" if has_q_g else "QF_NRA", ctx=ctx)
        s_g.set("timeout", min(rem_g, 50) if rem_g > 50 else rem_g)
        s_g.add(chk)
        rg = s_g.check()
        if rg == z3.unknown:
            _check_budget()
            return False
        ans = rg == z3.unsat
        comp_guard_cache[ckey] = (g0, g1, ans)
        return ans

    changed = True
    steps_p = 0
    while changed and conjs:
        _check_budget()
        changed = False
        sym_to_idxs: dict[str, list[int]] = {}
        for idx, c in enumerate(conjs):
            steps_p += 1
            if (steps_p & 255) == 0:
                _check_budget()
            for nm in _get_conj_syms(c):
                if nm in aux_real_names:
                    sym_to_idxs.setdefault(nm, []).append(idx)
        drop_idxs: set[int] = set()
        for nm in sorted(sym_to_idxs):
            steps_p += 1
            if (steps_p & 255) == 0:
                _check_budget()
            idxs = sym_to_idxs[nm]
            if any(idx in drop_idxs for idx in idxs):
                continue
            if len(idxs) == 1 and _is_aux_eq(conjs[idxs[0]], nm):
                drop_idxs.add(idxs[0])
            elif len(idxs) == 2:
                g0 = _extract_aux_clause(conjs[idxs[0]], nm)
                if g0 is None:
                    continue
                g1 = _extract_aux_clause(conjs[idxs[1]], nm)
                if g1 is None:
                    continue
                if _guards_complementary(g0, g1):
                    drop_idxs.update(idxs)
        if drop_idxs:
            conjs = [c for i, c in enumerate(conjs) if i not in drop_idxs]
            changed = True
    return _z3_and(ctx, conjs)  # type: ignore[arg-type]


def _mixed_real_discrete_projections_equal(
    proj_vars: list[z3.ExprRef],
    other_vars: list[z3.ExprRef],
    p1_std: z3.BoolRef,
    p2_std: z3.BoolRef,
    ctx: z3.Context,
    static_avoid: set[str],
    rem_ms_fn: Callable[[], int],
    t0: float,
    eff_timeout: int,
) -> bool | None:
    """Exact Dual-Solver Boolean-Interface Decomposition for mixed Real+Discrete & Real+Bool formulas."""
    deadline = t0 + eff_timeout / 1000.0
    rem_ms_fn()
    if z3.eq(p1_std, p2_std):
        return True
    avoid_names = (
        set(static_avoid)
        | _collect_z3_sym_names(p1_std, deadline=deadline)
        | _collect_z3_sym_names(p2_std, deadline=deadline)
    )
    shared_ite_cache: dict[int, tuple[z3.ExprRef, z3.ExprRef]] = {}
    sp1 = _split_mixed_formula(
        p1_std,
        ctx,
        avoid_names,
        "m",
        deadline=deadline,
        shared_ite_cache=shared_ite_cache,
    )
    if sp1 is None:
        return None
    sp2 = _split_mixed_formula(
        p2_std,
        ctx,
        avoid_names,
        "m",
        deadline=deadline,
        shared_ite_cache=shared_ite_cache,
    )
    if sp2 is None:
        return None

    iface1, dphi1, rphi1, aux_r1, aux_d1, keep1 = sp1
    iface2, dphi2, rphi2, aux_r2, aux_d2, keep2 = sp2
    _keep_refs: list[z3.ExprRef] = [
        *keep1,
        *keep2,
        *(x for pair in shared_ite_cache.values() for x in pair),
    ]

    proj_real = [v for v in proj_vars if z3.is_real(v)]
    proj_disc = [v for v in proj_vars if not z3.is_real(v)]
    other_real = [v for v in other_vars if z3.is_real(v)]
    other_disc = [v for v in other_vars if not z3.is_real(v)]

    real_cache: dict[int, tuple[z3.ExprRef, bool, z3.BoolRef]] = {}
    canon_memo: dict[int, tuple[z3.ExprRef, z3.ExprRef, bytes]] = {}
    canon_sig_by_id: dict[int, tuple[z3.ExprRef, bytes]] = {}
    conj_syms_cache: dict[int, tuple[z3.ExprRef, set[str]]] = {}
    conj_consts_cache: dict[int, tuple[z3.ExprRef, dict[int, z3.ExprRef]]] = {}
    comp_guard_cache: dict[tuple[int, int], tuple[z3.ExprRef, z3.ExprRef, bool]] = {}
    proj_real_names: set[str] = {v.decl().name() for v in proj_real}
    aux_real_names: set[str] = {v.decl().name() for v in aux_r1 + aux_r2} - proj_real_names
    proj_ids: set[int] = {v.get_id() for v in proj_real}
    aux_id_to_name: dict[int, str] = {
        v.get_id(): v.decl().name() for v in aux_r1 + aux_r2 if v.get_id() not in proj_ids
    }
    aux_real_ids: set[int] = set(aux_id_to_name.keys())

    def _get_conj_syms(node: z3.ExprRef) -> set[str]:
        nid = node.get_id()
        ent = conj_syms_cache.get(nid)
        if ent is None:
            ent = (node, _collect_z3_sym_names(node, deadline=deadline))
            conj_syms_cache[nid] = ent
        return ent[1]

    def _get_conj_consts(node: z3.ExprRef) -> dict[int, z3.ExprRef]:
        nid = node.get_id()
        ent = conj_consts_cache.get(nid)
        if ent is None:
            ent = (node, _collect_z3_zero_arity_consts(node, deadline=deadline))
            conj_consts_cache[nid] = ent
        return ent[1]

    def _prune_dead_aux_real(r_expr: z3.BoolRef) -> z3.BoolRef:
        return _prune_dead_aux_real_expr(
            r_expr,
            aux_real_names,
            ctx,
            rem_ms_fn,
            deadline=deadline,
            conj_syms_cache=conj_syms_cache,
            comp_guard_cache=comp_guard_cache,
        )

    exact_neg_cache: dict[tuple[int, int], tuple[z3.ExprRef, z3.ExprRef, bool]] = {}

    def _inline_aux_real_eqs(r_expr: z3.BoolRef) -> z3.BoolRef:
        if not aux_real_ids:
            return r_expr
        if deadline is not None and time.perf_counter() >= deadline:
            raise TimeoutError("Z3 timeout budget exhausted in _inline_aux_real_eqs.")
        rem_ms_fn()

        if z3.is_app(r_expr) and r_expr.decl().kind() == z3.Z3_OP_AND:
            conjs: list[z3.BoolRef] = list(r_expr.children())  # type: ignore[arg-type]
        else:
            conjs = [r_expr]

        def _extract_aux_eq(node: z3.ExprRef, aid: int) -> tuple[z3.ExprRef, z3.ExprRef] | None:
            if z3.is_app(node) and node.decl().kind() == z3.Z3_OP_EQ and node.num_args() == 2:
                a0, a1 = node.arg(0), node.arg(1)
                if (
                    z3.is_app(a0)
                    and a0.decl().kind() == z3.Z3_OP_UNINTERPRETED
                    and a0.num_args() == 0
                    and a0.get_id() == aid
                    and aid not in _get_conj_consts(a1)
                ):
                    return a0, a1
                if (
                    z3.is_app(a1)
                    and a1.decl().kind() == z3.Z3_OP_UNINTERPRETED
                    and a1.num_args() == 0
                    and a1.get_id() == aid
                    and aid not in _get_conj_consts(a0)
                ):
                    return a1, a0
            return None

        def _match_guarded_aux(
            node: z3.ExprRef, aid: int
        ) -> tuple[z3.BoolRef, z3.ExprRef, z3.ExprRef] | None:
            if not z3.is_app(node):
                return None
            dk = node.decl().kind()
            if dk == z3.Z3_OP_IMPLIES and node.num_args() == 2:
                g, eq_part = node.arg(0), node.arg(1)
                if aid not in _get_conj_consts(g):
                    pair = _extract_aux_eq(eq_part, aid)
                    if pair is not None:
                        return z3.Not(g), pair[0], pair[1]
                return None
            if dk == z3.Z3_OP_OR and node.num_args() >= 2:
                args = node.children()
                eq_idx = -1
                eq_pair: tuple[z3.ExprRef, z3.ExprRef] | None = None
                for idx_a, a in enumerate(args):
                    pair = _extract_aux_eq(a, aid)
                    if pair is not None:
                        if eq_idx != -1:
                            return None
                        eq_idx = idx_a
                        eq_pair = pair
                    elif aid in _get_conj_consts(a):
                        return None
                if eq_idx == -1 or eq_pair is None:
                    return None
                rest = [args[idx_a] for idx_a in range(len(args)) if idx_a != eq_idx]
                return _z3_or(ctx, rest), eq_pair[0], eq_pair[1]  # type: ignore[arg-type]
            return None

        def _strip_not(g: z3.BoolRef) -> tuple[bool, z3.BoolRef]:
            neg = False
            cur = g
            while z3.is_app(cur) and cur.decl().kind() == z3.Z3_OP_NOT and cur.num_args() == 1:
                neg = not neg
                cur = cur.arg(0)
            return neg, cur

        def _guards_exact_neg(g0: z3.BoolRef, g1: z3.BoolRef) -> bool:
            n0, core0 = _strip_not(g0)
            n1, core1 = _strip_not(g1)
            if n0 != n1 and z3.eq(core0, core1):
                return True
            id0, id1 = g0.get_id(), g1.get_id()
            ckey = (id0, id1) if id0 <= id1 else (id1, id0)
            cached_en = exact_neg_cache.get(ckey)
            if cached_en is not None:
                return cached_en[2]
            rem_ms_fn()
            if z3.is_true(z3.simplify(g0 == z3.Not(g1))):
                exact_neg_cache[ckey] = (g0, g1, True)
                return True
            rem_g = rem_ms_fn()
            chk = g0 != z3.Not(g1)
            has_q_g = _has_quantifier(chk, deadline=deadline)
            s_g = z3.SolverFor("NRA" if has_q_g else "QF_NRA", ctx=ctx)
            s_g.set("timeout", min(rem_g, 30) if rem_g > 30 else rem_g)
            s_g.add(chk)
            rg = s_g.check()
            if rg == z3.unknown:
                rem_ms_fn()
                return False
            ans = rg == z3.unsat
            exact_neg_cache[ckey] = (g0, g1, ans)
            return ans

        changed = True
        steps_in = 0
        while changed and conjs:
            rem_ms_fn()
            changed = False
            _keep_refs.extend(conjs)
            sym_to_idxs: dict[int, list[int]] = {}
            for idx, c in enumerate(conjs):
                steps_in += 1
                if (steps_in & 255) == 0:
                    rem_ms_fn()
                for aid in _get_conj_consts(c):
                    if aid in aux_real_ids:
                        sym_to_idxs.setdefault(aid, []).append(idx)

            recombined = False
            for aid in sorted(sym_to_idxs, key=lambda c_id: (aux_id_to_name.get(c_id, ""), c_id)):
                idxs = sym_to_idxs[aid]
                if len(idxs) < 2:
                    continue
                guarded: list[tuple[int, z3.BoolRef, z3.ExprRef, z3.ExprRef]] = []
                for idx in idxs:
                    m = _match_guarded_aux(conjs[idx], aid)
                    if m is not None:
                        guarded.append((idx, m[0], m[1], m[2]))
                if len(guarded) == 2:
                    idx0, g0, v0, rhs0 = guarded[0]
                    idx1, g1, _v1, rhs1 = guarded[1]
                    if _guards_exact_neg(g0, g1):
                        ite_eq: z3.BoolRef = v0 == z3.If(g1, rhs0, rhs1)
                        _keep_refs.append(ite_eq)
                        new_conjs = [
                            c for i, c in enumerate(conjs) if i not in (idx0, idx1)
                        ]
                        new_conjs.append(ite_eq)
                        conjs = new_conjs
                        recombined = True
                        changed = True
                        break
            if recombined:
                continue

            for idx, c in enumerate(conjs):
                steps_in += 1
                if (steps_in & 255) == 0:
                    rem_ms_fn()
                if z3.is_app(c) and c.decl().kind() == z3.Z3_OP_EQ and c.num_args() == 2:
                    c_consts = _get_conj_consts(c)
                    cand_aids = sorted(
                        (aid for aid in c_consts if aid in aux_real_ids),
                        key=lambda c_id: (aux_id_to_name.get(c_id, ""), c_id),
                    )
                    sub_pair: tuple[z3.ExprRef, z3.ExprRef] | None = None
                    for aid in cand_aids:
                        pair = _extract_aux_eq(c, aid)
                        if pair is not None:
                            sub_pair = pair
                            break
                    if sub_pair is not None:
                        var_ref, rhs = sub_pair
                        var_id = var_ref.get_id()
                        new_conjs = []
                        for j, cj in enumerate(conjs):
                            if j == idx:
                                continue
                            if var_id in _get_conj_consts(cj):
                                cj_sub: z3.BoolRef = z3.substitute(cj, (var_ref, rhs))  # type: ignore[assignment]
                                _keep_refs.append(cj_sub)
                                new_conjs.append(cj_sub)
                            else:
                                new_conjs.append(cj)
                        conjs = new_conjs
                        changed = True
                        break

        return _z3_and(ctx, conjs)  # type: ignore[arg-type]

    def _pure_real_project(
        r_sub: z3.BoolRef,
        side_real_elim: list[z3.ExprRef],
    ) -> tuple[bool, z3.BoolRef]:
        raw_rid = r_sub.get_id()
        cached_raw = real_cache.get(raw_rid)
        if cached_raw is not None:
            return cached_raw[1], cached_raw[2]
        r_canon = _canon_comm_bool(
            r_sub,
            ctx,
            deadline=deadline,
            memo=canon_memo,
            sig_by_id=canon_sig_by_id,
        )
        r_canon = _prune_dead_aux_real(r_canon)
        r_canon = _inline_aux_real_eqs(r_canon)
        r_lifted = _lift_real_term_ites_to_bool(r_canon, ctx, deadline=deadline)
        if not z3.eq(r_lifted, r_canon):
            r_canon = _canon_comm_bool(
                r_lifted,
                ctx,
                deadline=deadline,
                memo=canon_memo,
                sig_by_id=canon_sig_by_id,
            )
        extra_elim_vars: list[z3.ExprRef] = []
        if _has_real_term_ite(r_canon, deadline=deadline):
            r_fb, extra_elim_vars = _elim_real_term_ites_qf_fallback(
                r_canon,
                ctx,
                rem_ms_fn,
                deadline=deadline,
                avoid_names=avoid_names,
            )
            if extra_elim_vars or not z3.eq(r_fb, r_canon):
                r_canon = _canon_comm_bool(
                    r_fb,
                    ctx,
                    deadline=deadline,
                    memo=canon_memo,
                    sig_by_id=canon_sig_by_id,
                )
        _keep_refs.append(r_canon)
        _keep_refs.extend(extra_elim_vars)
        rid = r_canon.get_id()
        cached = real_cache.get(rid)
        if cached is not None:
            real_cache[raw_rid] = (r_sub, cached[1], cached[2])
            return cached[1], cached[2]

        def _store_cache(ok_val: bool, proj_val: z3.BoolRef) -> tuple[bool, z3.BoolRef]:
            real_cache[rid] = (r_canon, ok_val, proj_val)
            real_cache[raw_rid] = (r_sub, ok_val, proj_val)
            return ok_val, proj_val

        r_consts = _get_conj_consts(r_canon)
        active_wr_map: dict[int, z3.ExprRef] = {}
        for v in side_real_elim:
            vid = v.get_id()
            if vid in r_consts and vid not in proj_ids and vid not in active_wr_map:
                active_wr_map[vid] = v
        for ev in extra_elim_vars:
            eid = ev.get_id()
            if eid in r_consts and eid not in proj_ids and eid not in active_wr_map:
                active_wr_map[eid] = ev
        active_wr = [
            active_wr_map[vid]
            for vid in sorted(
                active_wr_map,
                key=lambda c_id: (active_wr_map[c_id].decl().name(), c_id),
            )
        ]

        if not proj_real:
            ok = _real_is_sat(
                r_canon,
                active_wr,
                ctx,
                rem_ms_fn,
                t0,
                eff_timeout,
                avoid_names,
            )
            return _store_cache(ok, z3.BoolVal(ok, ctx=ctx))

        if not active_wr:
            ok = _real_is_sat(
                r_canon,
                proj_real,
                ctx,
                rem_ms_fn,
                t0,
                eff_timeout,
                avoid_names,
            )
            return _store_cache(ok, r_canon if ok else z3.BoolVal(False, ctx=ctx))

        r_syms = _get_conj_syms(r_canon)
        local_avoid = set(avoid_names) | r_syms
        fresh_wr = [
            _alloc_fresh_sym(f"__mix_wr_{idx}", v.sort(), local_avoid)
            for idx, v in enumerate(active_wr)
        ]
        rem_ms_fn()
        r_renamed = z3.substitute(r_canon, list(zip(active_wr, fresh_wr)))
        ex_formula = z3.Exists(fresh_wr, r_renamed)

        rem = rem_ms_fn()
        qe_to = min(rem, max(1, min(80, rem // 5)))
        g = z3.Goal(ctx=ctx)
        g.add(ex_formula)
        qe_out: z3.BoolRef | None = None
        try:
            qe_res = z3.TryFor(z3.Tactic("qe", ctx=ctx), qe_to)(g)
            if len(qe_res) == 0:
                return _store_cache(False, z3.BoolVal(False, ctx=ctx))
            subgoals = [
                _z3_and(ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=ctx)
                for sg in qe_res
            ]
            cand_out = _z3_or(ctx, subgoals)
            if z3.is_false(cand_out):
                return _store_cache(False, z3.BoolVal(False, ctx=ctx))
            if not _has_quantifier(cand_out, deadline=deadline):
                if _has_real_term_ite(cand_out, deadline=deadline):
                    cand_out = _lift_real_term_ites_to_bool(
                        cand_out, ctx, deadline=deadline
                    )
                if not _has_real_term_ite(cand_out, deadline=deadline):
                    cand_consts = _collect_z3_zero_arity_consts(cand_out, deadline=deadline)
                    if not any(
                        cid not in r_consts or cid in active_wr_map
                        for cid in cand_consts
                    ):
                        qe_out = cand_out
        except z3.Z3Exception:
            rem_ms_fn()

        if qe_out is not None:
            ok = _real_is_sat(
                qe_out,
                proj_real,
                ctx,
                rem_ms_fn,
                t0,
                eff_timeout,
                avoid_names,
            )
            return _store_cache(ok, qe_out if ok else z3.BoolVal(False, ctx=ctx))

        # Quantifiers remained or QE errored before deadline: check SAT of QF r_canon directly,
        # and retain exact Exists(fresh_wr, r_renamed).
        ok = _real_is_sat(
            r_canon,
            proj_real + active_wr,
            ctx,
            rem_ms_fn,
            t0,
            eff_timeout,
            avoid_names,
        )
        return _store_cache(ok, ex_formula if ok else z3.BoolVal(False, ctx=ctx))

    def _collect_states(
        iface_vars: list[z3.BoolRef],
        disc_phi: z3.BoolRef,
        real_phi: z3.BoolRef,
        side_real_elim: list[z3.ExprRef],
    ) -> list[tuple[z3.BoolRef, z3.BoolRef]] | None:
        s_enum = z3.Solver(ctx=ctx)
        s_enum.add(disc_phi)
        feasible_betas: list[tuple[bool, ...]] = []
        max_states = 128
        while True:
            rem = rem_ms_fn()
            s_enum.set("timeout", rem)
            r_enum = s_enum.check()
            if r_enum == z3.unknown:
                raise TimeoutError("Z3 timeout/unknown enumerating discrete-real interface states.")
            if r_enum != z3.sat:
                break
            if not iface_vars:
                feasible_betas.append(())
                break
            m_enum = s_enum.model()
            beta = tuple(
                bool(z3.is_true(m_enum.eval(bv, model_completion=True)))
                for bv in iface_vars
            )
            feasible_betas.append(beta)
            if len(feasible_betas) > max_states:
                return None
            block = _z3_and(
                ctx,
                [bv if val else z3.Not(bv) for bv, val in zip(iface_vars, beta)],
            )
            s_enum.add(z3.Not(block))

        states: list[tuple[z3.BoolRef, z3.BoolRef]] = []
        for beta in feasible_betas:
            rem_ms_fn()
            if not iface_vars:
                d_sub = disc_phi
                r_sub = z3.simplify(real_phi)
            else:
                subs = [
                    (bv, z3.BoolVal(val, ctx=ctx))
                    for bv, val in zip(iface_vars, beta)
                ]
                d_sub = z3.simplify(z3.substitute(disc_phi, subs))
                rem_ms_fn()
                r_sub = z3.simplify(z3.substitute(real_phi, subs))
            _keep_refs.append(d_sub)
            _keep_refs.append(r_sub)
            ok_r, r_proj = _pure_real_project(r_sub, side_real_elim)
            if ok_r:
                states.append((d_sub, r_proj))
        return states

    states_1 = _collect_states(iface1, dphi1, rphi1, other_real + aux_r1)
    if states_1 is None:
        return None
    states_2 = _collect_states(iface2, dphi2, rphi2, other_real + aux_r2)
    if states_2 is None:
        return None

    if not states_1 and not states_2:
        return True
    if not states_1 or not states_2:
        return False

    all_disc_1 = other_disc + aux_d1
    all_disc_2 = other_disc + aux_d2

    # Subcase 1: No projected Real variables.
    if not proj_real:
        d1_all = _z3_or(ctx, [d for d, _ in states_1])
        d2_all = _z3_or(ctx, [d for d, _ in states_2])
        return _pure_discrete_proj_eq(
            d1_all,
            all_disc_1,
            d2_all,
            all_disc_2,
            ctx,
            rem_ms_fn,
            avoid_names,
            deadline=deadline,
        )

    # Subcase 2: No projected discrete variables.
    if not proj_disc:
        q1_seen: set[int] = set()
        q1_list: list[z3.BoolRef] = []
        for _, rp in states_1:
            rid = rp.get_id()
            if rid not in q1_seen:
                q1_seen.add(rid)
                q1_list.append(rp)
        q2_seen: set[int] = set()
        q2_list: list[z3.BoolRef] = []
        for _, rp in states_2:
            rid = rp.get_id()
            if rid not in q2_seen:
                q2_seen.add(rid)
                q2_list.append(rp)
        q1 = _z3_or(ctx, q1_list)
        q2 = _z3_or(ctx, q2_list)
        return _real_check_equiv(
            q1,
            q2,
            proj_real,
            ctx,
            rem_ms_fn,
            t0,
            eff_timeout,
            avoid_names,
        )

    # Subcase 3: Both proj_disc and proj_real non-empty -> NRA + nlqsat / discrete CEGAR.
    real_idx_map: dict[int, tuple[z3.BoolRef, int]] = {}
    unique_reals: list[z3.BoolRef] = []
    for _, rp in states_1 + states_2:
        if z3.is_true(rp):
            continue
        rid = rp.get_id()
        if rid not in real_idx_map:
            real_idx_map[rid] = (rp, len(unique_reals))
            unique_reals.append(rp)

    if not unique_reals:
        d1_all = _z3_or(ctx, [d for d, _ in states_1])
        d2_all = _z3_or(ctx, [d for d, _ in states_2])
        return _pure_discrete_proj_eq(
            d1_all,
            all_disc_1,
            d2_all,
            all_disc_2,
            ctx,
            rem_ms_fn,
            avoid_names,
            deadline=deadline,
        )

    m = len(unique_reals)
    cegar_avoid = set(avoid_names)
    rb: list[z3.BoolRef] = [
        _alloc_fresh_sym(f"__mix_rb_{j}", z3.BoolSort(ctx=ctx), cegar_avoid)  # type: ignore[misc]
        for j in range(m)
    ]
    tracks: list[z3.BoolRef] = [
        _alloc_fresh_sym(f"__mix_trk_{j}", z3.BoolSort(ctx=ctx), cegar_avoid)  # type: ignore[misc]
        for j in range(m)
    ]

    def _build_psi(
        states: list[tuple[z3.BoolRef, z3.BoolRef]]
    ) -> tuple[z3.BoolRef, dict[int, z3.BoolRef]]:
        by_idx: dict[int, list[z3.BoolRef]] = {}
        for d_sub, rp in states:
            key = -1 if z3.is_true(rp) else real_idx_map[rp.get_id()][1]
            by_idx.setdefault(key, []).append(d_sub)
        grp_map: dict[int, z3.BoolRef] = {}
        disj: list[z3.BoolRef] = []
        for key in sorted(by_idx):
            d_grp = _z3_or(ctx, by_idx[key])
            grp_map[key] = d_grp
            if key == -1:
                disj.append(d_grp)
            else:
                disj.append(z3.And(rb[key], d_grp))
        return _z3_or(ctx, disj), grp_map

    psi1, grp_map_1 = _build_psi(states_1)
    psi2, grp_map_2 = _build_psi(states_2)
    psi1_consts = _collect_z3_zero_arity_consts(psi1, deadline=deadline)
    psi2_consts = _collect_z3_zero_arity_consts(psi2, deadline=deadline)
    o1 = [v for v in all_disc_1 if v.get_id() in psi1_consts]
    o2 = [v for v in all_disc_2 if v.get_id() in psi2_consts]
    w1 = [_alloc_fresh_sym(f"__ceg_w1_{idx}", v.sort(), cegar_avoid) for idx, v in enumerate(o1)]
    w2 = [_alloc_fresh_sym(f"__ceg_w2_{idx}", v.sort(), cegar_avoid) for idx, v in enumerate(o2)]
    if o1 or o2:
        rem_ms_fn()
    psi1_ren = z3.substitute(psi1, list(zip(o1, w1))) if o1 else psi1
    if o1 and o2:
        rem_ms_fn()
    psi2_ren = z3.substitute(psi2, list(zip(o2, w2))) if o2 else psi2
    any_real_q = any(_has_quantifier(rp, deadline=deadline) for rp in unique_reals)

    def _nlqsat_check_vec(mask_indices: list[int], vec_r: list[bool], timeout_ms: int) -> bool | None:
        rem_ms_fn()
        lits = [unique_reals[j] if vec_r[j] else z3.Not(unique_reals[j]) for j in mask_indices]
        conj = _z3_and(ctx, lits)
        cconsts = _collect_z3_zero_arity_consts(conj, deadline=deadline)
        fvs = [v for v in proj_real if v.get_id() in cconsts]
        if fvs:
            csyms = _collect_z3_sym_names(conj, deadline=deadline)
            nlq_avoid = set(cegar_avoid) | csyms
            f_pr = [_alloc_fresh_sym(f"__nlq_c_{idx}", v.sort(), nlq_avoid) for idx, v in enumerate(fvs)]
            rem_ms_fn()
            closed = z3.Exists(f_pr, z3.substitute(conj, list(zip(fvs, f_pr))))
        else:
            closed = conj
        return _nlqsat_sat(closed, ctx, min(timeout_ms, rem_ms_fn()), deadline=deadline)

    def _relevant_cegar_indices(
        cand_model: z3.ModelRef,
        vec_r: list[bool],
        pos_grp: dict[int, z3.BoolRef],
        neg_grp: dict[int, z3.BoolRef],
    ) -> list[int]:
        pos_indices: list[int] | None = None
        if -1 in pos_grp and z3.is_true(cand_model.eval(pos_grp[-1], model_completion=True)):
            pos_indices = []
        else:
            for key, d_grp in pos_grp.items():
                if key == -1 or not vec_r[key]:
                    continue
                if z3.is_true(cand_model.eval(d_grp, model_completion=True)):
                    pos_indices = [key]
                    break
        if pos_indices is None:
            return list(range(m))

        neg_indices: list[int] = []
        neg_candidates = [
            (key, d_grp)
            for key, d_grp in neg_grp.items()
            if key != -1 and not vec_r[key]
        ]
        if neg_candidates:
            s_rel = z3.Solver(ctx=ctx)
            for pv in proj_disc:
                s_rel.add(pv == cand_model.eval(pv, model_completion=True))
            for key, d_grp in neg_candidates:
                s_rel.push()
                try:
                    s_rel.add(d_grp)
                    s_rel.set("timeout", rem_ms_fn())
                    rr = s_rel.check()
                finally:
                    s_rel.pop()
                if rr == z3.unknown and time.perf_counter() >= deadline:
                    rem_ms_fn()
                if rr != z3.unsat:
                    neg_indices.append(key)
        return pos_indices + neg_indices

    learned_blocks: list[z3.BoolRef] = []
    nra_stalled = False
    while True:
        rem = rem_ms_fn()
        s_fwd = z3.Solver(ctx=ctx)
        s_fwd.set("timeout", rem)
        if o2:
            s_fwd.set("mbqi", True)
            s_fwd.add(psi1, *learned_blocks, z3.ForAll(w2, z3.Not(psi2_ren)))
        else:
            s_fwd.add(psi1, *learned_blocks, z3.Not(psi2))
        r_fwd = s_fwd.check()
        if r_fwd == z3.unknown:
            raise TimeoutError("Z3 timeout/unknown in mixed CEGAR forward check.")
        if r_fwd == z3.sat:
            cand_model = s_fwd.model()
            pos_grp_cur, neg_grp_cur = grp_map_1, grp_map_2
        else:
            rem = rem_ms_fn()
            s_bwd = z3.Solver(ctx=ctx)
            s_bwd.set("timeout", rem)
            if o1:
                s_bwd.set("mbqi", True)
                s_bwd.add(psi2, *learned_blocks, z3.ForAll(w1, z3.Not(psi1_ren)))
            else:
                s_bwd.add(psi2, *learned_blocks, z3.Not(psi1))
            r_bwd = s_bwd.check()
            if r_bwd == z3.unknown:
                raise TimeoutError("Z3 timeout/unknown in mixed CEGAR backward check.")
            if r_bwd != z3.sat:
                return True
            cand_model = s_bwd.model()
            pos_grp_cur, neg_grp_cur = grp_map_2, grp_map_1

        vec_r = [bool(z3.is_true(cand_model.eval(rb[j], model_completion=True))) for j in range(m)]
        rel_indices = _relevant_cegar_indices(cand_model, vec_r, pos_grp_cur, neg_grp_cur)
        if not rel_indices:
            return False

        rem = rem_ms_fn()
        if not nra_stalled:
            s_nra = z3.SolverFor("NRA" if any_real_q else "QF_NRA", ctx=ctx)
            nra_to = min(rem, max(40, min(150, rem // 3))) if (any_real_q and rem > 100) else rem
            s_nra.set("timeout", nra_to)
            for j in rel_indices:
                lit = unique_reals[j] if vec_r[j] else z3.Not(unique_reals[j])
                s_nra.assert_and_track(lit, tracks[j])
            r_real = s_nra.check()
            if r_real == z3.sat:
                return False
            if r_real == z3.unsat:
                core_ids = {t.get_id() for t in s_nra.unsat_core()}
                core_rb = [
                    (rb[j] if vec_r[j] else z3.Not(rb[j]))
                    for j in rel_indices
                    if tracks[j].get_id() in core_ids
                ]
                if not core_rb:
                    core_rb = [(rb[j] if vec_r[j] else z3.Not(rb[j])) for j in rel_indices]
                learned_blocks.append(z3.Not(_z3_and(ctx, core_rb)))
                continue
            nra_stalled = True

        rem2 = rem_ms_fn()
        if (time.perf_counter() - t0) * 1000.0 >= 0.85 * eff_timeout:
            raise TimeoutError("Z3 timeout/unknown in mixed CEGAR Real realizability check.")
        sat_opt = _nlqsat_check_vec(rel_indices, vec_r, rem2)
        if sat_opt is True:
            return False
        if sat_opt is False:
            kept = list(rel_indices)
            if len(kept) > 4:
                for drop_j in rel_indices:
                    rem_shr = 0.85 * eff_timeout - (time.perf_counter() - t0) * 1000.0
                    if rem_shr <= 0.0:
                        break
                    cand_kept = [idx for idx in kept if idx != drop_j]
                    if (
                        cand_kept
                        and _nlqsat_check_vec(
                            cand_kept, vec_r, min(rem_ms_fn(), max(1, int(rem_shr)))
                        )
                        is False
                    ):
                        kept = cand_kept
            core_rb = [(rb[j] if vec_r[j] else z3.Not(rb[j])) for j in kept]
            learned_blocks.append(z3.Not(_z3_and(ctx, core_rb)))
            continue
        raise TimeoutError("Z3 timeout/unknown in nlqsat mixed CEGAR Real check.")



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
    t0 = time.perf_counter()
    eff_timeout = max(1, int(timeout_ms))
    deadline = t0 + eff_timeout / 1000.0

    def _rem_ms() -> int:
        rem_f = eff_timeout - (time.perf_counter() - t0) * 1000.0
        if rem_f <= 0.0:
            raise TimeoutError("Z3 timeout budget exhausted in projections_equal.")
        return max(1, int(rem_f))

    unique_ports = list(dict.fromkeys(ports))
    for pid in unique_ports:
        if pid not in co.ports:
            raise CFSIRError(f"Unknown port {pid!r} in projections_equal.", port_id=pid)

    p1_std = phi1 if extra_slice is None else z3.And(phi1, extra_slice)
    p2_std = phi2 if extra_slice is None else z3.And(phi2, extra_slice)
    proj_vars = [v for pid in unique_ports for v in co.port_vars[pid]]

    if not proj_vars:
        s1 = z3.Solver(ctx=co.ctx)
        s1.set("timeout", _rem_ms())
        s1.add(p1_std)
        r1 = s1.check()
        if r1 == z3.unknown:
            raise TimeoutError("Z3 timeout/unknown checking empty projection phi1.")
        s2 = z3.Solver(ctx=co.ctx)
        s2.set("timeout", _rem_ms())
        s2.add(p2_std)
        r2 = s2.check()
        if r2 == z3.unknown:
            raise TimeoutError("Z3 timeout/unknown checking empty projection phi2.")
        return (r1 == z3.sat) == (r2 == z3.sat)

    proj_port_set = set(unique_ports)
    all_port_vars = [v for pid in co.port_order for v in co.port_vars[pid]]
    has_real = any(z3.is_real(v) for v in all_port_vars)
    has_discrete_non_real = any(
        z3.is_bv(v) or z3.is_int(v) or v.sort().kind() == z3.Z3_DATATYPE_SORT
        for v in all_port_vars
    )
    is_mixed_real_discrete = has_real and has_discrete_non_real
    static_avoid = (
        set(co.ports.keys())
        | {v.decl().name() for v in all_port_vars}
        | co._get_ctx_used_var_names()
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

    rem_bv_width = sum(v.size() for v in rem_other_vars if z3.is_bv(v))
    all_non_proj_qe_ok = (
        (not is_mixed_real_discrete)
        and (not (has_real and any(z3.is_bool(v) for v in proj_vars)))
        and enum_combo_ok
        and rem_bv_width <= 8
        and (rem_bv_width == 0 or has_real)
        and all(_is_qe_scalar_var(v) for v in rem_other_vars)
    )
    has_real_in_proj = any(z3.is_real(v) for v in proj_vars)
    has_bv_gt_6_in_proj = any(z3.is_bv(v) and v.size() > 6 for v in proj_vars)
    if max_qf_proj_enum <= 0:
        effective_qf_cap = 0
    elif has_real_in_proj:
        effective_qf_cap = min(max_qf_proj_enum, 2)
    elif is_mixed_real_discrete and has_bv_gt_6_in_proj:
        effective_qf_cap = min(max_qf_proj_enum, 2)
    elif is_mixed_real_discrete:
        effective_qf_cap = min(max_qf_proj_enum, 16)
    else:
        effective_qf_cap = max_qf_proj_enum

    exhausted_p1 = False
    if effective_qf_cap > 0:
        s1_shared = _get_non_bv_qf_solver(co, _rem_ms(), slot=0)
        s2_shared = _get_non_bv_qf_solver(co, _rem_ms(), slot=1)
        use_push_pop = s1_shared is not None and s2_shared is not None
        if use_push_pop:
            assert s1_shared is not None and s2_shared is not None
            s_src, s_dst = s1_shared, s2_shared
        else:
            s_src = z3.Solver(ctx=co.ctx)
            s_src.set("timeout", _rem_ms())
            s_dst = z3.Solver(ctx=co.ctx)
            s_dst.set("timeout", _rem_ms())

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
                s_src.set("timeout", _rem_ms())
                res_src = s_src.check()
                if res_src == z3.unknown:
                    if has_real and ((time.perf_counter() - t0) * 1000.0 < 0.8 * eff_timeout):
                        break
                    raise TimeoutError("Z3 timeout/unknown during QF AllSAT source check.")
                if res_src != z3.sat:
                    exhausted_p1 = True
                    break
                m = s_src.model()
                vals = [m.eval(v, model_completion=True) for v in proj_vars]
                if any(isinstance(val, z3.AlgebraicNumRef) for val in vals):
                    break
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
                    s_dst.set("timeout", _rem_ms())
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
                    if any(isinstance(val, z3.AlgebraicNumRef) for val in vals):
                        break
                    if has_real and ((time.perf_counter() - t0) * 1000.0 < 0.8 * eff_timeout):
                        break
                    raise TimeoutError("Z3 timeout/unknown during QF AllSAT target check.")
                if res_dst != z3.sat:
                    return False
                if any(isinstance(val, z3.AlgebraicNumRef) for val in vals):
                    break
                eq_clause = _z3_and(co.ctx, eq_list)
                seen_clauses.append(eq_clause)
                s_src.add(z3.Not(eq_clause))

            if exhausted_p1:
                if seen_clauses:
                    s_dst.add(*[z3.Not(c) for c in seen_clauses])
                s_dst.set("timeout", _rem_ms())
                res_bwd = s_dst.check()
                if res_bwd == z3.unknown:
                    if has_real and ((time.perf_counter() - t0) * 1000.0 < 0.8 * eff_timeout):
                        pass
                    else:
                        raise TimeoutError("Z3 timeout/unknown during QF backward containment check.")
                else:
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
            _rem_ms()
            if not rem_other_vars:
                return phi_in
            phi_norm = _sanitize_neg_mod_for_qe(phi_in, co.ctx, deadline=deadline)
            if phi_norm is None:
                return None
            if has_real and not _has_quantifier(phi_norm, deadline=deadline):
                phi_norm = _lift_real_term_ites_to_bool(phi_norm, co.ctx, deadline=deadline)
            phi_consts = _collect_z3_zero_arity_consts(phi_norm, deadline=deadline)
            active_other = [v for v in rem_other_vars if v.get_id() in phi_consts]
            if not active_other:
                if _has_quantifier(phi_norm, deadline=deadline):
                    return None
                return phi_norm
            phi_syms = _collect_z3_sym_names(phi_norm, deadline=deadline)
            avoid_names = set(static_avoid) | phi_syms
            fresh_other = [
                _alloc_fresh_sym(f"__qe_{tag}_{idx}", v.sort(), avoid_names)
                for idx, v in enumerate(active_other)
            ]
            _rem_ms()
            phi_sub = z3.substitute(phi_norm, list(zip(active_other, fresh_other)))
            g = z3.Goal(ctx=co.ctx)
            g.add(z3.Exists(fresh_other, phi_sub))
            rem_qe = _rem_ms()
            qe_to = min(rem_qe, max(1, min(80, rem_qe // 5))) if has_real else rem_qe
            try:
                qe_tactic = z3.TryFor(z3.Tactic("qe", ctx=co.ctx), qe_to)
                qe_res = qe_tactic(g)
            except z3.Z3Exception:
                _rem_ms()
                return None
            if len(qe_res) == 0:
                return z3.BoolVal(False, ctx=co.ctx)
            subgoals = [
                _z3_and(co.ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=co.ctx)
                for sg in qe_res
            ]
            out_expr = _z3_or(co.ctx, subgoals)
            if _has_quantifier(out_expr, deadline=deadline):
                return None
            active_ids = {v.get_id() for v in active_other}
            out_consts = _collect_z3_zero_arity_consts(out_expr, deadline=deadline)
            if any(cid not in phi_consts or cid in active_ids for cid in out_consts):
                return None
            return out_expr

        def _qe_project(phi: z3.BoolRef, tag: str) -> z3.BoolRef | None:
            _rem_ms()
            if not other_vars:
                return phi
            if not enum_other_vars:
                return _qe_single(phi, tag)
            phi_consts = _collect_z3_zero_arity_consts(phi, deadline=deadline)
            active_enum = [
                (ev, ctors)
                for ev, ctors in zip(enum_other_vars, enum_ctor_lists)
                if ev.get_id() in phi_consts
            ]
            if not active_enum:
                return _qe_single(phi, tag)
            active_enum_vars = [ev for ev, _ in active_enum]
            active_enum_ctors = [ctors for _, ctors in active_enum]
            branch_exprs: list[z3.BoolRef] = []
            for b_idx, combo in enumerate(itertools.product(*active_enum_ctors)):
                _rem_ms()
                subs = list(zip(active_enum_vars, combo))
                b_sub = z3.substitute(phi, subs)
                _rem_ms()
                b_phi = z3.simplify(b_sub)
                q_b = _qe_single(b_phi, f"{tag}_e{b_idx}")
                if q_b is None:
                    return None
                branch_exprs.append(q_b)
            return _z3_or(co.ctx, branch_exprs)

        q1 = _qe_project(p1_std, "p1")
        q2 = _qe_project(p2_std, "p2") if q1 is not None else None
        if q1 is not None and q2 is not None:
            rem_sym = _rem_ms()
            sol_sym = _get_non_bv_qf_solver(co, rem_sym, slot=0)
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
                sol_raw.set("timeout", rem_sym)
                sol_raw.add(q1 != q2)
                res_sym = sol_raw.check()
            if res_sym == z3.unsat:
                return True
            if res_sym == z3.sat:
                return False
            if (not has_real) or ((time.perf_counter() - t0) * 1000.0 >= 0.8 * eff_timeout):
                raise TimeoutError("Z3 timeout/unknown checking QE projection equivalence.")

    # Dual-Solver Boolean-Interface Decomposition for mixed Real+Discrete and uneliminated Real+Bool.
    if has_real:
        mixed_res = _mixed_real_discrete_projections_equal(
            proj_vars=proj_vars,
            other_vars=other_vars,
            p1_std=p1_std,
            p2_std=p2_std,
            ctx=co.ctx,
            static_avoid=static_avoid,
            rem_ms_fn=_rem_ms,
            t0=t0,
            eff_timeout=eff_timeout,
        )
        if mixed_res is not None:
            return mixed_res

    # ForAll + mbqi=True fallback for pure discrete/BitVec or unsplit formulas.
    _rem_ms()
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

    _rem_ms()
    p2_on_y = z3.substitute(p2_std, subs2)
    eq_proj_y = _z3_and(
        co.ctx,
        [vo == vn for pid in unique_ports for vo, vn in zip(co.port_vars[pid], env2[pid])],
    )
    s1 = z3.Solver(ctx=co.ctx)
    s1.set("timeout", _rem_ms())
    s1.set("mbqi", True)
    s1.add(p1_std)
    s1.add(z3.ForAll(vars2, z3.Implies(p2_on_y, z3.Not(eq_proj_y))))
    r1 = s1.check()
    if r1 == z3.unknown:
        raise TimeoutError("Z3 timeout/unknown in projections_equal ForAll forward check.")
    if r1 == z3.sat:
        return False

    _rem_ms()
    p1_on_x = z3.substitute(p1_std, subs1)
    eq_proj_x = _z3_and(
        co.ctx,
        [vo == vn for pid in unique_ports for vo, vn in zip(co.port_vars[pid], env1[pid])],
    )
    s2 = z3.Solver(ctx=co.ctx)
    s2.set("timeout", _rem_ms())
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
    co: CompiledOrg | OrganizationIR,
    contract_pairs: list[tuple[str, str]],
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    use_interventional_masking: bool = True,
    masking_mode_override: Literal["interventional", "slice", "none"] | None = None,
    timeout_ms: int = 3000,
) -> DerivedRolesResult:
    """Compute Part II derived roles purely from OrganizationIR and contract C."""
    if isinstance(co, OrganizationIR):
        co = validate_static_and_algebra(co, timeout_ms=timeout_ms)
    warnings = check_boundary_baseline_closure(co, contract_pairs, cfs_semantics_mode)
    _sanitize_shared_solvers(co)
    eff_timeout = max(1, int(timeout_ms))

    if masking_mode_override is not None:
        masking_mode: Literal["interventional", "slice", "none"] = masking_mode_override
    elif cfs_semantics_mode in ("strengthened_v1", "strengthened_v2"):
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
    has_real_all = any(z3.is_real(v) for v in all_vars_flat)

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
        t0_w = time.perf_counter()

        def _rem_w() -> int:
            rem_f = eff_timeout - (time.perf_counter() - t0_w) * 1000.0
            if rem_f <= 0.0:
                raise TimeoutError(f"Z3 timeout budget exhausted warming Sol_D({a!r}, {b!r}).")
            return max(1, int(rem_f))

        s_shared = _get_non_bv_qf_solver(co, _rem_w(), slot=0)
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
                s_shared.set("timeout", _rem_w())
                r1 = s_shared.check()
                if r1 == z3.unknown:
                    if has_real_all and ((time.perf_counter() - t0_w) * 1000.0 < 0.8 * eff_timeout):
                        pair_checked.add(ab)
                        return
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
                if has_alg_num:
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
                    s_shared.set("timeout", _rem_w())
                    r2 = s_shared.check()
                    if r2 == z3.unknown:
                        if has_real_all and ((time.perf_counter() - t0_w) * 1000.0 < 0.8 * eff_timeout):
                            need_warm = True
                        else:
                            raise TimeoutError(
                                f"Z3 timeout/unknown checking uniqueness of Sol_D({a!r}, {b!r})."
                            )
                    elif r2 == z3.unsat:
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
                    else:
                        need_warm = True
            finally:
                if pushed_warm:
                    _safe_pop_shared(co, s_shared)
            if need_warm:
                s = z3.Solver(ctx=co.ctx)
                s.set("timeout", _rem_w())
                s.add(_get_sol(a, b))
                warm_solvers[ab] = s
                pair_checked.add(ab)
            return

        s = z3.Solver(ctx=co.ctx)
        s.set("timeout", _rem_w())
        s.add(_get_sol(a, b))
        r1 = s.check()
        if r1 == z3.unknown:
            if has_real_all and ((time.perf_counter() - t0_w) * 1000.0 < 0.8 * eff_timeout):
                pair_checked.add(ab)
                return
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
        if has_alg_num:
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
            s.set("timeout", _rem_w())
            r2 = s.check()
        finally:
            if pushed_bv:
                s.pop()
        if r2 == z3.unknown:
            if has_real_all and ((time.perf_counter() - t0_w) * 1000.0 < 0.8 * eff_timeout):
                warm_solvers[ab] = s
                pair_checked.add(ab)
                return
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
        t0_ps = time.perf_counter()
        pushed_proj = False
        try:
            s.push()
            pushed_proj = True
            while len(found) < enum_cap:
                rem_ps = eff_timeout - (time.perf_counter() - t0_ps) * 1000.0
                if rem_ps <= 0.0:
                    raise TimeoutError(
                        f"Z3 timeout budget exhausted enumerating projection of {port_id!r} on ({a!r}, {b!r})."
                    )
                s.set("timeout", max(1, int(rem_ps)))
                res = s.check()
                if res == z3.unknown:
                    if has_real_all and ((time.perf_counter() - t0_ps) * 1000.0 < 0.8 * eff_timeout):
                        result = (None, "unknown")
                        break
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
                qf_cap = (
                    0
                    if (
                        (r1_kind == "capped" and r2_kind == "capped")
                        or "algebraic" in (r1_kind, r2_kind)
                        or (has_real_all and "unknown" in (r1_kind, r2_kind))
                    )
                    else 64
                )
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
                        t0_sl = time.perf_counter()

                        def _rem_sl() -> int:
                            rem_f = eff_timeout - (time.perf_counter() - t0_sl) * 1000.0
                            if rem_f <= 0.0:
                                raise TimeoutError(
                                    f"Z3 timeout budget exhausted checking sliced projection of {w!r}."
                                )
                            return max(1, int(rem_f))

                        s_au = _ensure_slice_solver(au, b)
                        s_1b = _ensure_slice_solver(id_e, b)
                        pushed_au = False
                        pushed_1b = False
                        try:
                            _rem_sl()
                            s_au.push()
                            pushed_au = True
                            s_1b.push()
                            pushed_1b = True
                            s_au.add(slice_eq)
                            s_1b.add(slice_eq)
                            seen_w: list[z3.BoolRef] = []
                            exhausted = False
                            while len(seen_w) < 64:
                                s_au.set("timeout", _rem_sl())
                                r_au = s_au.check()
                                if r_au == z3.unknown:
                                    if has_real_all and ((time.perf_counter() - t0_sl) * 1000.0 < 0.8 * eff_timeout):
                                        break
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
                                    s_1b.set("timeout", _rem_sl())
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
                                    if has_real_all and ((time.perf_counter() - t0_sl) * 1000.0 < 0.8 * eff_timeout):
                                        break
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
                                s_1b.set("timeout", _rem_sl())
                                r_bwd = s_1b.check()
                                if r_bwd == z3.unknown:
                                    if has_real_all and ((time.perf_counter() - t0_sl) * 1000.0 < 0.8 * eff_timeout):
                                        pass
                                    else:
                                        raise TimeoutError(
                                            f"Z3 timeout/unknown checking sliced backward of {w!r}."
                                        )
                                else:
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
                            max_qf_proj_enum=0,
                            timeout_ms=_rem_sl(),
                        )

                    for m in sorted_all_ports:
                        if m == u or m == w:
                            continue
                        if not _proj_eq(m, au, b, id_e, b):
                            continue
                        ps_m, r_kind_m = _get_proj_set(m, id_e, b)
                        cached_slices = proj_slice_cache.get((m, id_e, b))
                        if ps_m is not None and cached_slices is not None:
                            for slice_eq in cached_slices:
                                if not _slice_proj_eq(slice_eq):
                                    clause1_ok = True
                                    break
                        else:
                            _, r_kind_w = _get_proj_set(w, id_e, b)
                            qf_cap_wm = (
                                0
                                if (
                                    r_kind_m in ("capped", "algebraic")
                                    or r_kind_w in ("capped", "algebraic")
                                    or (has_real_all and "unknown" in (r_kind_m, r_kind_w))
                                )
                                else 64
                            )
                            if not projections_equal(
                                co,
                                [w, m],
                                sol_au,
                                sol_1b,
                                max_qf_proj_enum=qf_cap_wm,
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
        saw_unstated_upstream = False
        for a, b, ps in pair_port_sets:
            if ps - target_set:
                if co.unstated_triples_for(list(co.comps.keys()), [(a, b), (id_e, b)]):
                    saw_unstated_upstream = True
                    continue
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
            if saw_unstated_upstream:
                return (
                    "production",
                    "QProd coupled with upstream interventions on partially unstated organization.",
                )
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

    if isinstance(query, QConsistent):
        for cid in query.axiom_comps:
            if cid not in co.comps:
                raise CFSIRError(
                    f"QConsistent references unknown component {cid!r}.",
                    comp_id=cid,
                )
        ax_set = set(query.axiom_comps)
        ax_ports = {p for cid in ax_set for p in co.comps[cid].footprint}

        def _ed_touches_axiom(edit_id: str, ps: set[str]) -> bool:
            repl_set = set(co.edits[edit_id].repl)
            return (
                bool(repl_set & ax_set)
                or bool(ps & ax_ports)
                or any(bool(set(co.comps[cid].footprint) & ax_ports) for cid in repl_set)
            )

        touches_ax = any(
            a != id_e and _ed_touches_axiom(a, ps)
            for a, _b, ps in pair_port_sets
        )
        multi_boundary = len({b for _a, b in unique_pairs}) > 1
        if touches_ax or multi_boundary:
            return (
                "consistency",
                "QConsistent joint-satisfiability query coupled with axiom/boundary contrasts in C.",
            )
        return (
            "misposed",
            "QConsistent contrasts in C do not vary axiom_comps or boundaries.",
        )

    if isinstance(query, QAttribute):
        for cid in query.candidate_comps:
            if cid not in co.comps:
                raise CFSIRError(
                    f"QAttribute references unknown candidate component {cid!r}.",
                    comp_id=cid,
                )
        for pid in query.outcome_ports:
            if pid not in co.ports:
                raise FootprintViolationError(
                    f"QAttribute references unknown outcome port {pid!r}.",
                    port_id=pid,
                )
        cand_set = set(query.candidate_comps)
        out_set = set(query.outcome_ports)
        cand_ports = {p for cid in cand_set for p in co.comps[cid].footprint}
        upstream_cand_ports = cand_ports - out_set

        def _ps_out_comps(tag: object) -> set[str]:
            if isinstance(tag, EditPortSetTag):
                return {tag.assigned_comp_id} if tag.port_id in out_set else set()
            if isinstance(tag, EditCompositeTag):
                out: set[str] = set()
                for st in tag.sub_tags:
                    out.update(_ps_out_comps(st))
                return out
            return set()

        touches_attr = False
        for a, _b, ps in pair_port_sets:
            if a == id_e:
                continue
            mech_repl = set(co.edits[a].repl) - _ps_out_comps(co.edits[a].edit_tag)
            if (mech_repl & cand_set) or (ps & upstream_cand_ports):
                touches_attr = True
                break
        if touches_attr:
            return (
                "attribution",
                "QAttribute query coupled with candidate component or upstream input contrasts in C.",
            )
        return (
            "misposed",
            "QAttribute contrasts in C neither replace candidate_comps nor vary candidate ports outside outcome_ports.",
        )

    return ("misposed", f"Unsupported query variant {type(query).__name__}.")


__all__ = [
    "DerivedRolesResult",
    "projections_equal",
    "derive_roles",
    "infer_respect",
]
