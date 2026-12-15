"""Deterministic multi-sorted Z3 compilation for CFS-IR v1.0 organizations."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator, Sequence
import contextlib
import contextvars
import functools
import json
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import re
from typing import Any, Literal

import z3

from fable_harness.ir.errors import (
    StaleCompiledOrgError,
    CFSIRError,
    FootprintViolationError,
    FragmentViolationError,
    TopologicalCycleError,
)
from fable_harness.ir.expr_dag import (
    BodyExprNode,
    ExprBinOp,
    ExprConst,
    ExprDAG,
    ExprFiniteForAll,
    ExprIte,
    ExprTupleProj,
    ExprUnOp,
    ExprVar,
    FlatExprNode,
)
from fable_harness.ir.organization import (
    AlgebraicReparamDecl,
    CompDecl,
    EditCompDeleteTag,
    EditCompositeTag,
    EditDecl,
    EditNoOpTag,
    ExtRel,
    FullRel,
    OrganizationIR,
    RelationSpec,
    SMTFragment,
    SMTRel,
    SymFiniteRel,
    UnstatedRel,
)
from fable_harness.ir.sorts import (
    BoolSort,
    EnumSort,
    FiniteSetSort,
    GroundBitSet,
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundReal,
    GroundTuple,
    GroundVal,
    IntRangeSort,
    IntSort,
    PortDecl,
    PortSort,
    RealSort,
    ScalarSortUnion,
    SymbolicParamSort,
    TupleSort,
    validate_ground_val_against_sort,
)
from fable_harness.ir.verdicts import PortValueBinding

_TRANSCENDENTAL_OP_HINT = (
    " Hint: CFS-IR ExprDAG is restricted to decidable arithmetic, boolean, and bitset "
    "operators; transcendental functions (sin, cos, exp, log, pow) must be represented via "
    "polynomial or piecewise laws together with an AlgebraicReparamDecl (algebraic_reparam(...))."
)


def _safe_z3_slug(text: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9_]", "_", text)
    return slug[:48] if slug else "sym"


def _is_clean_ascii_symbol(text: str) -> bool:
    return bool(text) and all(32 <= ord(ch) < 127 for ch in text)


INTERNAL_SYMBOL_PREFIX = "__"  # solver names beginning with this are reserved for the kernel's own use


def canonical_ground_val_key(gv: GroundVal) -> tuple[Any, ...]:
    """Return a hashable, unambiguous canonical comparison key for any GroundVal."""
    if isinstance(gv, GroundBool):
        return ("bool", bool(gv.value))
    if isinstance(gv, GroundEnum):
        return ("enum", str(gv.value))
    if isinstance(gv, GroundInt):
        return ("int", int(gv.value))
    if isinstance(gv, GroundReal):
        if gv.den == 0:
            raise FragmentViolationError(
                f"GroundReal denominator cannot be zero ({gv.num}/{gv.den}).",
                details={"num": gv.num, "den": gv.den},
            )
        return ("real", Fraction(int(gv.num), int(gv.den)))
    if isinstance(gv, GroundBitSet):
        return ("finite_set", tuple(sorted({int(el) for el in gv.elements})))
    if isinstance(gv, GroundTuple):
        return ("tuple", tuple(canonical_ground_val_key(item) for item in gv.items))
    raise FragmentViolationError(f"Unsupported GroundVal {gv!r}.")


def _z3_and(ctx: z3.Context, clauses: Iterable[z3.BoolRef]) -> z3.BoolRef:
    items = list(clauses)
    if not items:
        return z3.BoolVal(True, ctx=ctx)
    if len(items) == 1:
        return items[0]
    return z3.And(*items)


def _z3_or(ctx: z3.Context, clauses: Iterable[z3.BoolRef]) -> z3.BoolRef:
    items = list(clauses)
    if not items:
        return z3.BoolVal(False, ctx=ctx)
    if len(items) == 1:
        return items[0]
    return z3.Or(*items)


@dataclass(frozen=True)
class _CompiledVal:
    expr: Any
    sort_tag: tuple[Any, ...]
    deg: int
    const_int: int | None


_APPROX_VALUES: contextvars.ContextVar[dict[str, dict[str, str]] | None] = contextvars.ContextVar(
    "_APPROX_VALUES", default=None
)


@contextlib.contextmanager
def recording_approximate_values() -> Iterator[dict[str, dict[str, str]]]:
    """Record port values decoded as approximations; a nested call shares the outer record."""
    outer = _APPROX_VALUES.get()
    if outer is not None:
        yield outer
        return
    rec: dict[str, dict[str, str]] = {}
    token = _APPROX_VALUES.set(rec)
    try:
        yield rec
    finally:
        _APPROX_VALUES.reset(token)


def reports_approximate_values(fn: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(fn)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        with recording_approximate_values() as rec:
            out = fn(*args, **kwargs)
            if rec and hasattr(out, "details_json") and hasattr(out, "model_copy"):
                d = json.loads(out.details_json)
                d["approximate_values"] = {o: dict(sorted(m.items())) for o, m in sorted(rec.items())}
                out = out.model_copy(update={"details_json": json.dumps(d, sort_keys=True, allow_nan=False)})
            return out
    return wrapper


class CompiledOrg:
    """Isolated multi-sorted Z3 compiler and evaluator for an OrganizationIR."""

    def __init__(
        self,
        org: OrganizationIR,
        ctx: z3.Context | None = None,
        reparameterizations: list[AlgebraicReparamDecl] | None = None,
        var_prefix: str = "",
    ) -> None:
        self.org = org.model_copy(deep=True)
        org = self.org
        self.source_fingerprint: str = self._fingerprint()
        self.ctx: z3.Context = ctx if ctx is not None else z3.Context()
        self.reparameterizations: list[AlgebraicReparamDecl] = (
            list(reparameterizations) if reparameterizations is not None else []
        )
        self._var_prefix: str = var_prefix

        self.port_order: list[str] = [p.port_id for p in org.ports]
        self.ports: dict[str, PortDecl] = {p.port_id: p for p in org.ports}
        self.comps: dict[str, CompDecl] = {c.comp_id: c for c in org.components}
        self.edits: dict[str, EditDecl] = {e.edit_id: e for e in org.edits}
        self.compose_map: dict[tuple[str, str], str] = {
            (ce.second_edit, ce.first_edit): ce.result_edit for ce in org.compose_table
        }
        self.rel_map: dict[tuple[str, str, str], RelationSpec] = {
            (r.comp_id, r.edit_id, r.boundary_id): r.spec for r in org.relations
        }

        # Cache Z3 EnumSort by tuple(sort.symbols) so identical symbol lists share one sort.
        self._enum_cache: dict[
            tuple[str, ...], tuple[z3.SortRef, dict[str, z3.ExprRef]]
        ] = {}
        self._enum_sort_meta: dict[
            str, tuple[tuple[str, ...], dict[str, z3.ExprRef]]
        ] = {}

        self.z3_sorts: dict[str, tuple[str, ScalarSortUnion, z3.SortRef | None]] = {}
        self.enum_constructors: dict[str, dict[str, z3.ExprRef]] = {}
        self.port_vars: dict[str, list[z3.ExprRef]] = {}
        self.port_z3_names: dict[str, list[str]] = {}
        self._port_field_sorts: dict[str, list[ScalarSortUnion]] = {}
        self._rel_cache: dict[tuple[str, str, str], z3.BoolRef] = {}
        self._env_rel_cache: dict[
            tuple[int, str, str, str], tuple[dict[str, list[z3.ExprRef]], z3.BoolRef]
        ] = {}

        reserved_ids: set[str] = {p.port_id for p in org.ports}
        local_used: set[str] = set(reserved_ids)
        ctx_used = self._get_ctx_used_var_names()
        for p in org.ports:
            self._init_port(p, local_used=local_used, ctx_used=ctx_used)

    def _fingerprint(self) -> str:
        return hashlib.sha256(self.org.model_dump_json(warnings=False).encode("utf-8")).hexdigest()

    def assert_fresh(self) -> None:
        """Raise StaleCompiledOrgError when self.org no longer matches the compiled snapshot."""
        if self._fingerprint() != self.source_fingerprint:
            raise StaleCompiledOrgError(
                f"CompiledOrg for {self.org.org_id!r} was changed after compilation; recompile it.",
            )

    def _get_ctx_used_var_names(self) -> set[str]:
        used: set[str] | None = getattr(self.ctx, "_fable_used_var_names", None)
        if used is None:
            used = set()
            setattr(self.ctx, "_fable_used_var_names", used)
        return used

    def _get_or_create_enum_sort(
        self, sort: EnumSort
    ) -> tuple[z3.SortRef, dict[str, z3.ExprRef]]:
        key = tuple(sort.symbols)
        cached = self._enum_cache.get(key)
        if cached is not None:
            return cached

        ctx_cache: dict[tuple[str, ...], tuple[z3.SortRef, dict[str, z3.ExprRef]]] | None = (
            getattr(self.ctx, "_fable_enum_cache", None)
        )
        if ctx_cache is None:
            ctx_cache = {}
            setattr(self.ctx, "_fable_enum_cache", ctx_cache)
        ctx_meta: dict[str, tuple[tuple[str, ...], dict[str, z3.ExprRef]]] | None = getattr(
            self.ctx, "_fable_enum_meta", None
        )
        if ctx_meta is None:
            ctx_meta = {}
            setattr(self.ctx, "_fable_enum_meta", ctx_meta)

        cached_ctx = ctx_cache.get(key)
        if cached_ctx is not None:
            z3_es, ctor_map = cached_ctx
            self._enum_cache[key] = (z3_es, ctor_map)
            self._enum_sort_meta[z3_es.name()] = (key, ctor_map)
            return z3_es, ctor_map

        sort_name = f"Enum_{len(ctx_cache)}"
        z3_es, consts = z3.EnumSort(sort_name, list(key), ctx=self.ctx)
        ctor_map = dict(zip(key, consts))
        ctx_cache[key] = (z3_es, ctor_map)
        ctx_meta[z3_es.name()] = (key, ctor_map)
        self._enum_cache[key] = (z3_es, ctor_map)
        self._enum_sort_meta[z3_es.name()] = (key, ctor_map)
        return z3_es, ctor_map

    def _init_port(
        self,
        p: PortDecl,
        local_used: set[str] | None = None,
        ctx_used: set[str] | None = None,
    ) -> None:
        if local_used is None:
            local_used = set(self.ports.keys())
        if ctx_used is None:
            ctx_used = self._get_ctx_used_var_names()
        p_idx = len(self.port_vars)
        slug = _safe_z3_slug(p.port_id)
        s = p.sort
        if isinstance(s, TupleSort):
            vars_list: list[z3.ExprRef] = []
            z3_names_list: list[str] = []
            field_sorts: list[ScalarSortUnion] = []
            for idx, fs in enumerate(s.field_sorts):
                cand_name = f"{p.port_id}__f{idx}"
                cand_sym = f"{self._var_prefix}{cand_name}"
                if (
                    cand_name in local_used
                    or cand_sym in ctx_used
                    or not _is_clean_ascii_symbol(cand_sym)
                    or p.port_id.startswith(INTERNAL_SYMBOL_PREFIX)
                ):
                    if cand_name in local_used:
                        suffix = 1
                        while f"__tup_{p.port_id}__f{idx}_{suffix}" in local_used:
                            suffix += 1
                        cand_name = f"__tup_{p.port_id}__f{idx}_{suffix}"
                    base_sym = f"{self._var_prefix}p{p_idx}__{slug}__f{idx}"
                    cand_sym = base_sym
                    if cand_sym in ctx_used:
                        suffix = 1
                        while f"{base_sym}__c{suffix}" in ctx_used:
                            suffix += 1
                        cand_sym = f"{base_sym}__c{suffix}"
                local_used.add(cand_name)
                ctx_used.add(cand_sym)
                vars_list.append(self._make_scalar_var(cand_name, fs.sort, sym_name_override=cand_sym))
                z3_names_list.append(cand_sym)
                field_sorts.append(fs.sort)
            self.port_vars[p.port_id] = vars_list
            self.port_z3_names[p.port_id] = z3_names_list
            self._port_field_sorts[p.port_id] = field_sorts
        else:
            z3_name = p.port_id
            raw_sym = f"{self._var_prefix}{z3_name}"
            if (
                _is_clean_ascii_symbol(raw_sym)
                and raw_sym not in ctx_used
                and not p.port_id.startswith(INTERNAL_SYMBOL_PREFIX)
            ):
                sym_name = raw_sym
            else:
                base_sym = f"{self._var_prefix}p{p_idx}__{slug}"
                sym_name = base_sym
                if sym_name in ctx_used:
                    suffix = 1
                    while f"{base_sym}__c{suffix}" in ctx_used:
                        suffix += 1
                    sym_name = f"{base_sym}__c{suffix}"
            ctx_used.add(sym_name)
            self.port_vars[p.port_id] = [self._make_scalar_var(z3_name, s, sym_name_override=sym_name)]
            self.port_z3_names[p.port_id] = [sym_name]
            self._port_field_sorts[p.port_id] = [s]

    def _make_scalar_var(
        self,
        z3_name: str,
        s: ScalarSortUnion,
        sym_name_override: str | None = None,
    ) -> z3.ExprRef:
        sym_name = sym_name_override if sym_name_override is not None else f"{self._var_prefix}{z3_name}"
        if isinstance(s, BoolSort):
            self.z3_sorts[z3_name] = ("bool", s, None)
            return z3.Bool(sym_name, ctx=self.ctx)
        if isinstance(s, EnumSort):
            z3_es, ctor_map = self._get_or_create_enum_sort(s)
            self.z3_sorts[z3_name] = ("enum", s, z3_es)
            self.enum_constructors[z3_name] = ctor_map
            return z3.Const(sym_name, z3_es)
        if isinstance(s, IntRangeSort):
            self.z3_sorts[z3_name] = ("int_range", s, None)
            return z3.Int(sym_name, ctx=self.ctx)
        if isinstance(s, SymbolicParamSort):
            self.z3_sorts[z3_name] = ("symbolic_param", s, None)
            return z3.Int(sym_name, ctx=self.ctx)
        if isinstance(s, FiniteSetSort):
            self.z3_sorts[z3_name] = ("finite_set", s, None)
            return z3.BitVec(sym_name, s.universe_size, ctx=self.ctx)
        if isinstance(s, IntSort):
            self.z3_sorts[z3_name] = ("int", s, None)
            return z3.Int(sym_name, ctx=self.ctx)
        if isinstance(s, RealSort):
            self.z3_sorts[z3_name] = ("real", s, None)
            return z3.Real(sym_name, ctx=self.ctx)
        raise FragmentViolationError(f"Unsupported scalar port sort {s!r}.")

    def _fresh_scalar_var(self, z3_name: str, s: ScalarSortUnion) -> z3.ExprRef:
        if isinstance(s, BoolSort):
            return z3.Bool(z3_name, ctx=self.ctx)
        if isinstance(s, EnumSort):
            z3_es, _ = self._get_or_create_enum_sort(s)
            return z3.Const(z3_name, z3_es)
        if isinstance(s, (IntRangeSort, IntSort, SymbolicParamSort)):
            return z3.Int(z3_name, ctx=self.ctx)
        if isinstance(s, FiniteSetSort):
            return z3.BitVec(z3_name, s.universe_size, ctx=self.ctx)
        if isinstance(s, RealSort):
            return z3.Real(z3_name, ctx=self.ctx)
        raise FragmentViolationError(f"Unsupported scalar port sort {s!r}.")

    def _scalar_domain_constraint(
        self, var: z3.ExprRef, s: ScalarSortUnion
    ) -> z3.BoolRef:
        if isinstance(s, IntRangeSort):
            return _z3_and(
                self.ctx,
                [
                    var >= z3.IntVal(s.lo, ctx=self.ctx),
                    var <= z3.IntVal(s.hi, ctx=self.ctx),
                ],
            )
        if isinstance(s, SymbolicParamSort):
            return _z3_and(
                self.ctx,
                [
                    var >= z3.IntVal(0, ctx=self.ctx),
                    var <= z3.IntVal(s.domain_card_bound - 1, ctx=self.ctx),
                ],
            )
        if isinstance(s, IntSort):
            clauses: list[z3.BoolRef] = []
            if s.lower_bound is not None:
                clauses.append(var >= z3.IntVal(s.lower_bound, ctx=self.ctx))
            if s.upper_bound is not None:
                clauses.append(var <= z3.IntVal(s.upper_bound, ctx=self.ctx))
            return _z3_and(self.ctx, clauses)
        if isinstance(s, RealSort):
            if s.strictly_positive:
                return var > z3.RealVal(0, ctx=self.ctx)
            if s.nonnegative:
                return var >= z3.RealVal(0, ctx=self.ctx)
            return z3.BoolVal(True, ctx=self.ctx)
        return z3.BoolVal(True, ctx=self.ctx)

    def domain_constraint_for_port(
        self,
        port_id: str,
        var_override: list[z3.ExprRef] | None = None,
    ) -> z3.BoolRef:
        """Return the domain guard conjunction for port_id."""
        if port_id not in self.ports:
            raise FootprintViolationError(
                f"Unknown port {port_id!r}.",
                port_id=port_id,
            )
        vs = var_override if var_override is not None else self.port_vars[port_id]
        field_sorts = self._port_field_sorts[port_id]
        if len(vs) != len(field_sorts):
            raise FragmentViolationError(
                f"Variable override arity mismatch for port {port_id!r}: "
                f"expected {len(field_sorts)}, got {len(vs)}.",
                port_id=port_id,
            )
        clauses = [
            self._scalar_domain_constraint(v, fs)
            for v, fs in zip(vs, field_sorts)
        ]
        return _z3_and(self.ctx, clauses)

    def all_domain_constraints(
        self,
        env_override: dict[str, list[z3.ExprRef]] | None = None,
        port_subset: Iterable[str] | None = None,
    ) -> z3.BoolRef:
        """Return domain guard conjunction across all ports (or port_subset)."""
        pids = self.port_order if port_subset is None else list(port_subset)
        clauses: list[z3.BoolRef] = []
        for pid in pids:
            vo = env_override[pid] if env_override is not None else None
            clauses.append(self.domain_constraint_for_port(pid, var_override=vo))
        return _z3_and(self.ctx, clauses)

    def make_fresh_port_env(
        self,
        prefix: str,
        port_ids: Iterable[str] | None = None,
    ) -> tuple[dict[str, list[z3.ExprRef]], list[z3.ExprRef], z3.BoolRef]:
        """Allocate fresh isolated Z3 variables in self.ctx and return (env, vars_list, dom)."""
        target_pids = self.port_order if port_ids is None else list(dict.fromkeys(port_ids))
        ctx_used = self._get_ctx_used_var_names()
        seq = getattr(self.ctx, "_fable_env_seq", 0) + 1
        setattr(self.ctx, "_fable_env_seq", seq)
        eff_prefix = f"{prefix}_{seq}"
        env: dict[str, list[z3.ExprRef]] = {}
        vars_list: list[z3.ExprRef] = []
        dom_clauses: list[z3.BoolRef] = []

        def _alloc_fresh_name(base_sym: str) -> str:
            sym = base_sym
            if sym in ctx_used:
                suffix = 1
                while f"{base_sym}_{suffix}" in ctx_used:
                    suffix += 1
                sym = f"{base_sym}_{suffix}"
            ctx_used.add(sym)
            return sym

        for p_idx, pid in enumerate(target_pids):
            if pid not in self.ports:
                raise FootprintViolationError(f"Unknown port {pid!r}.", port_id=pid)
            p = self.ports[pid]
            slug = _safe_z3_slug(pid)
            if isinstance(p.sort, TupleSort):
                vs: list[z3.ExprRef] = []
                for idx, fs in enumerate(p.sort.field_sorts):
                    sym = _alloc_fresh_name(f"{eff_prefix}__t{p_idx}__{slug}__f{idx}")
                    v = self._fresh_scalar_var(sym, fs.sort)
                    vs.append(v)
                    vars_list.append(v)
                env[pid] = vs
            else:
                sym = _alloc_fresh_name(f"{eff_prefix}__s{p_idx}__{slug}")
                v = self._fresh_scalar_var(sym, p.sort)
                env[pid] = [v]
                vars_list.append(v)
            dom_clauses.append(self.domain_constraint_for_port(pid, var_override=env[pid]))

        return env, vars_list, _z3_and(self.ctx, dom_clauses)

    def _scalar_val_to_z3(
        self,
        val: GroundVal,
        scalar_sort: ScalarSortUnion,
        port_id: str,
    ) -> z3.ExprRef:
        validate_ground_val_against_sort(val, scalar_sort, port_id=port_id)
        if isinstance(scalar_sort, BoolSort):
            assert isinstance(val, GroundBool)
            return z3.BoolVal(val.value, ctx=self.ctx)
        if isinstance(scalar_sort, EnumSort):
            assert isinstance(val, GroundEnum)
            _, ctor_map = self._get_or_create_enum_sort(scalar_sort)
            return ctor_map[val.value]
        if isinstance(scalar_sort, (IntRangeSort, IntSort, SymbolicParamSort)):
            assert isinstance(val, GroundInt)
            return z3.IntVal(val.value, ctx=self.ctx)
        if isinstance(scalar_sort, RealSort):
            assert isinstance(val, GroundReal)
            return z3.RatVal(val.num, val.den, ctx=self.ctx)
        if isinstance(scalar_sort, FiniteSetSort):
            assert isinstance(val, GroundBitSet)
            mask = 0
            for el in val.elements:
                mask |= 1 << el
            return z3.BitVecVal(mask, scalar_sort.universe_size, ctx=self.ctx)
        raise FragmentViolationError(
            f"Cannot convert {val!r} against scalar sort {scalar_sort!r}.",
            port_id=port_id,
        )

    def val_to_z3(
        self,
        val: GroundVal,
        port_id: str,
        field_idx: int | None = None,
    ) -> z3.ExprRef:
        """Convert a scalar GroundVal into an exact Z3 constant in self.ctx."""
        if port_id not in self.ports:
            raise FootprintViolationError(f"Unknown port {port_id!r}.", port_id=port_id)
        if isinstance(val, GroundTuple):
            raise FragmentViolationError(
                f"val_to_z3 expects a scalar GroundVal for port {port_id!r}; "
                "use eq_port_val for GroundTuple.",
                port_id=port_id,
            )
        field_sorts = self._port_field_sorts[port_id]
        if field_idx is None:
            if isinstance(self.ports[port_id].sort, TupleSort):
                raise FragmentViolationError(
                    f"field_idx is required when converting scalar value for TupleSort port {port_id!r}.",
                    port_id=port_id,
                )
            scalar_sort = field_sorts[0]
            sub_pid = port_id
        else:
            if field_idx < 0 or field_idx >= len(field_sorts):
                raise FragmentViolationError(
                    f"field_idx={field_idx} out of range for TupleSort port {port_id!r}.",
                    port_id=port_id,
                )
            scalar_sort = field_sorts[field_idx]
            sub_pid = f"{port_id}__f{field_idx}"
        return self._scalar_val_to_z3(val, scalar_sort, sub_pid)

    def eq_port_val(
        self,
        port_vars_or_id: list[z3.ExprRef] | str,
        val: GroundVal,
        port_id: str | None = None,
        *,
        env: dict[str, list[z3.ExprRef]] | None = None,
    ) -> z3.BoolRef:
        """Build an equality constraint matching a port (scalar or tuple) to val."""
        if isinstance(port_vars_or_id, str):
            pid = port_vars_or_id
            active_env = env if env is not None else self.port_vars
            if pid not in active_env:
                raise FootprintViolationError(f"Unknown port {pid!r}.", port_id=pid)
            pvs = active_env[pid]
        else:
            if port_id is None:
                raise CFSIRError("port_id must be provided when passing explicit Z3 variables to eq_port_val.")
            pid = port_id
            pvs = list(port_vars_or_id)

        if pid not in self.ports:
            raise FootprintViolationError(f"Unknown port {pid!r}.", port_id=pid)

        port_sort = self.ports[pid].sort
        validate_ground_val_against_sort(val, port_sort, port_id=pid)

        if isinstance(port_sort, TupleSort):
            assert isinstance(val, GroundTuple)
            eqs = [
                pv == self._scalar_val_to_z3(item, fs.sort, f"{pid}__f{idx}")
                for idx, (pv, item, fs) in enumerate(zip(pvs, val.items, port_sort.field_sorts))
            ]
            return _z3_and(self.ctx, eqs)

        if len(pvs) != 1:
            raise FragmentViolationError(
                f"Expected 1 scalar Z3 variable for port {pid!r}, got {len(pvs)}.",
                port_id=pid,
            )
        return pvs[0] == self._scalar_val_to_z3(val, port_sort, pid)

    def _scalar_sort_to_tag(self, s: ScalarSortUnion) -> tuple[Any, ...]:
        if isinstance(s, BoolSort):
            return ("bool",)
        if isinstance(s, EnumSort):
            z3_es, _ = self._get_or_create_enum_sort(s)
            return ("enum", z3_es.name(), tuple(s.symbols))
        if isinstance(s, (IntRangeSort, IntSort, SymbolicParamSort)):
            return ("int",)
        if isinstance(s, FiniteSetSort):
            return ("finite_set", s.universe_size)
        if isinstance(s, RealSort):
            return ("real",)
        raise FragmentViolationError(f"Unsupported scalar sort {s!r}.")

    def _port_sort_to_tag(self, s: PortSort) -> tuple[Any, ...]:
        if isinstance(s, TupleSort):
            return ("tuple", tuple(self._scalar_sort_to_tag(fs.sort) for fs in s.field_sorts))
        return self._scalar_sort_to_tag(s)

    def _check_scalar_port_sort_allowed(
        self,
        s: ScalarSortUnion,
        port_id: str,
        *,
        finite_only: bool,
        fragment: SMTFragment | None,
    ) -> None:
        if finite_only and isinstance(s, (IntSort, RealSort)):
            raise FragmentViolationError(
                f"SymFiniteRel (finite_only=True) rejects non-finite sort {type(s).__name__} on port {port_id!r}.",
                port_id=port_id,
            )
        if fragment == "QF_LIA" and isinstance(s, (RealSort, FiniteSetSort)):
            raise FragmentViolationError(
                f"QF_LIA rejects {type(s).__name__} on port {port_id!r}.",
                port_id=port_id,
            )
        if fragment in ("QF_LRA", "QF_NRA") and isinstance(
            s, (IntSort, IntRangeSort, FiniteSetSort, SymbolicParamSort)
        ):
            hint = (
                " Hint: use SymFiniteRel or SMTRel(fragment='QF_LIA') for discrete/integer/"
                "symbolic-parameter ports, or split real-valued laws into a separate component."
                if isinstance(s, (IntSort, IntRangeSort, SymbolicParamSort))
                else " Hint: use SymFiniteRel or SMTRel(fragment='QF_BV') for FiniteSetSort ports."
            )
            raise FragmentViolationError(
                f"{fragment} rejects {type(s).__name__} on port {port_id!r}.{hint}",
                port_id=port_id,
            )
        if fragment == "QF_BV" and isinstance(
            s, (RealSort, IntSort, IntRangeSort, SymbolicParamSort)
        ):
            raise FragmentViolationError(
                f"QF_BV rejects {type(s).__name__} on port {port_id!r}.",
                port_id=port_id,
            )

    def _check_port_sort_allowed(
        self,
        s: PortSort,
        port_id: str,
        *,
        finite_only: bool,
        fragment: SMTFragment | None,
    ) -> None:
        if isinstance(s, TupleSort):
            for idx, fs in enumerate(s.field_sorts):
                self._check_scalar_port_sort_allowed(
                    fs.sort,
                    f"{port_id}__f{idx}",
                    finite_only=finite_only,
                    fragment=fragment,
                )
        else:
            self._check_scalar_port_sort_allowed(
                s,
                port_id,
                finite_only=finite_only,
                fragment=fragment,
            )

    def _check_const_allowed(
        self,
        val: GroundVal,
        *,
        finite_only: bool,
        fragment: SMTFragment | None,
    ) -> None:
        if isinstance(val, GroundTuple):
            for item in val.items:
                self._check_const_allowed(item, finite_only=finite_only, fragment=fragment)
            return
        if isinstance(val, GroundReal):
            if finite_only:
                raise FragmentViolationError("SymFiniteRel (finite_only=True) rejects GroundReal constants.")
            if fragment in ("QF_LIA", "QF_BV"):
                raise FragmentViolationError(f"{fragment} rejects GroundReal constants.")
        elif isinstance(val, GroundInt):
            if fragment == "QF_LRA":
                raise FragmentViolationError("QF_LRA rejects GroundInt constants.")
        elif isinstance(val, GroundBitSet):
            if fragment in ("QF_LIA", "QF_LRA", "QF_NRA"):
                raise FragmentViolationError(f"{fragment} rejects GroundBitSet constants.")

    @staticmethod
    def _untyped_lit_family(v: _CompiledVal) -> str | None:
        if v.sort_tag[0] in ("enum_lit", "bitset_lit", "tuple_lit"):
            return str(v.sort_tag[0])
        if v.sort_tag[0] == "ite_lit":
            return str(v.sort_tag[1])
        return None

    def _resolve_literal_against_tag(
        self,
        lit: _CompiledVal,
        target_tag: tuple[Any, ...],
    ) -> _CompiledVal:
        lit_kind = lit.sort_tag[0]
        if lit_kind == "enum_lit":
            sym = lit.sort_tag[1]
            if target_tag[0] != "enum":
                raise FragmentViolationError(
                    f"Cannot compare/pair enum literal {sym!r} with sort {target_tag[0]!r}."
                )
            sort_name, syms = target_tag[1], target_tag[2]
            if sym not in syms:
                raise FragmentViolationError(
                    f"Enum literal {sym!r} is not in declared enum symbols {list(syms)}."
                )
            ctx_meta = getattr(self.ctx, "_fable_enum_meta", {})
            meta_entry = self._enum_sort_meta.get(sort_name) or ctx_meta.get(sort_name)
            if meta_entry is None:
                raise FragmentViolationError(
                    f"Unknown enum sort metadata for {sort_name!r}.",
                )
            _, ctor_map = meta_entry
            return _CompiledVal(expr=ctor_map[sym], sort_tag=target_tag, deg=0, const_int=None)

        if lit_kind == "bitset_lit":
            elements = lit.sort_tag[1]
            if target_tag[0] != "finite_set":
                raise FragmentViolationError(
                    f"Cannot compare/pair bitset literal with sort {target_tag[0]!r}."
                )
            universe_size = target_tag[1]
            mask = 0
            for el in elements:
                if el < 0 or el >= universe_size:
                    raise FragmentViolationError(
                        f"Bitset literal element {el} out of range [0, {universe_size - 1}]."
                    )
                mask |= 1 << el
            return _CompiledVal(
                expr=z3.BitVecVal(mask, universe_size, ctx=self.ctx),
                sort_tag=target_tag,
                deg=0,
                const_int=None,
            )

        if lit_kind == "tuple_lit":
            items = lit.sort_tag[1]
            if target_tag[0] != "tuple":
                raise FragmentViolationError(
                    f"Cannot compare/pair tuple literal with sort {target_tag[0]!r}."
                )
            field_tags = target_tag[1]
            if len(items) != len(field_tags):
                raise FragmentViolationError(
                    f"Tuple literal arity {len(items)} does not match tuple sort arity {len(field_tags)}."
                )
            compiled_items: list[z3.ExprRef] = []
            for item, ftag in zip(items, field_tags):
                c_item = self._compile_scalar_const_with_tag(item, ftag)
                compiled_items.append(c_item.expr)
            return _CompiledVal(
                expr=compiled_items,
                sort_tag=target_tag,
                deg=0,
                const_int=None,
            )

        if lit_kind == "ite_lit":
            _, _fam, cond_expr, t_sub, e_sub = lit.sort_tag
            t_res = self._resolve_literal_against_tag(t_sub, target_tag)
            e_res = self._resolve_literal_against_tag(e_sub, target_tag)
            if t_res.sort_tag[0] == "tuple":
                expr: Any = [
                    z3.If(cond_expr, ti, ei) for ti, ei in zip(t_res.expr, e_res.expr)
                ]
            else:
                expr = z3.If(cond_expr, t_res.expr, e_res.expr)
            return _CompiledVal(
                expr=expr,
                sort_tag=target_tag,
                deg=max(t_res.deg, e_res.deg),
                const_int=None,
            )

        return lit

    def _compile_scalar_const_with_tag(
        self,
        val: GroundVal,
        target_tag: tuple[Any, ...],
    ) -> _CompiledVal:
        raw = self._compile_const_raw(val)
        resolved = self._resolve_literal_against_tag(raw, target_tag)
        if resolved.sort_tag != target_tag:
            raise FragmentViolationError(
                f"Ground value {val!r} does not match expected field sort {target_tag}."
            )
        return resolved

    def _compile_const_raw(self, val: GroundVal) -> _CompiledVal:
        if isinstance(val, GroundBool):
            return _CompiledVal(
                expr=z3.BoolVal(val.value, ctx=self.ctx),
                sort_tag=("bool",),
                deg=0,
                const_int=None,
            )
        if isinstance(val, GroundInt):
            return _CompiledVal(
                expr=z3.IntVal(val.value, ctx=self.ctx),
                sort_tag=("int",),
                deg=0,
                const_int=val.value,
            )
        if isinstance(val, GroundReal):
            return _CompiledVal(
                expr=z3.RatVal(val.num, val.den, ctx=self.ctx),
                sort_tag=("real",),
                deg=0,
                const_int=None,
            )
        if isinstance(val, GroundBitSet):
            return _CompiledVal(
                expr=None,
                sort_tag=("bitset_lit", tuple(val.elements)),
                deg=0,
                const_int=None,
            )
        if isinstance(val, GroundEnum):
            return _CompiledVal(
                expr=None,
                sort_tag=("enum_lit", val.value),
                deg=0,
                const_int=None,
            )
        if isinstance(val, GroundTuple):
            return _CompiledVal(
                expr=None,
                sort_tag=("tuple_lit", tuple(val.items)),
                deg=0,
                const_int=None,
            )
        raise FragmentViolationError(f"Unsupported constant value {val!r}.")

    def _resolve_pair(self, l: _CompiledVal, r: _CompiledVal) -> tuple[_CompiledVal, _CompiledVal]:
        lit_tags = ("enum_lit", "bitset_lit", "tuple_lit", "ite_lit")
        l_is_lit = l.sort_tag[0] in lit_tags
        r_is_lit = r.sort_tag[0] in lit_tags
        if l_is_lit and r_is_lit:
            raise FragmentViolationError(
                "Cannot combine two untyped literal constants without a typed port or expression."
            )
        if l_is_lit:
            l = self._resolve_literal_against_tag(l, r.sort_tag)
        elif r_is_lit:
            r = self._resolve_literal_against_tag(r, l.sort_tag)
        return l, r

    def compile_expr(
        self,
        dag: ExprDAG,
        allowed_ports: set[str] | frozenset[str] | None,
        env: dict[str, list[z3.ExprRef]] | None = None,
        bound_ints: dict[str, tuple[z3.ExprRef, int]] | dict[str, z3.ExprRef] | None = None,
        fragment: SMTFragment | None = None,
        finite_only: bool = False,
        require_bool: bool = False,
        expected_sort_tag: tuple[Any, ...] | None = None,
    ) -> Any:
        """Compile a flat SSA ExprDAG into a Z3 AST via closed structural dispatch (zero eval)."""
        active_env = env if env is not None else self.port_vars
        init_bints: dict[str, tuple[z3.ExprRef, int | None]] = {}
        if bound_ints is not None:
            for k, v in bound_ints.items():
                if isinstance(v, tuple):
                    init_bints[k] = (v[0], int(v[1]))
                else:
                    c_val = v.as_long() if z3.is_int_value(v) else None
                    init_bints[k] = (v, c_val)

        def eval_node(
            node: FlatExprNode | BodyExprNode,
            node_idx: int,
            local_vals: list[_CompiledVal],
            cur_bints: dict[str, tuple[z3.ExprRef, int | None]],
        ) -> _CompiledVal:
            if isinstance(node, ExprVar):
                if node.port_id in cur_bints:
                    b_expr, b_val = cur_bints[node.port_id]
                    if fragment == "QF_LRA":
                        raise FragmentViolationError(
                            "QF_LRA rejects integer index variables.",
                            node_idx=node_idx,
                            port_id=node.port_id,
                        )
                    return _CompiledVal(
                        expr=b_expr,
                        sort_tag=("int",),
                        deg=0,
                        const_int=b_val,
                    )
                if node.port_id not in self.ports:
                    raise FootprintViolationError(
                        f"Unknown port {node.port_id!r} referenced in ExprVar.",
                        node_idx=node_idx,
                        port_id=node.port_id,
                    )
                if allowed_ports is not None and node.port_id not in allowed_ports:
                    raise FootprintViolationError(
                        f"Port {node.port_id!r} violates allowed footprint {sorted(allowed_ports)}.",
                        node_idx=node_idx,
                        port_id=node.port_id,
                    )
                psort = self.ports[node.port_id].sort
                self._check_port_sort_allowed(
                    psort,
                    node.port_id,
                    finite_only=finite_only,
                    fragment=fragment,
                )
                if node.port_id not in active_env:
                    raise FootprintViolationError(
                        f"Port {node.port_id!r} missing from compilation environment.",
                        node_idx=node_idx,
                        port_id=node.port_id,
                    )
                pv = active_env[node.port_id]
                val_expr = pv if isinstance(psort, TupleSort) else pv[0]
                return _CompiledVal(
                    expr=val_expr,
                    sort_tag=self._port_sort_to_tag(psort),
                    deg=1,
                    const_int=None,
                )

            if isinstance(node, ExprConst):
                self._check_const_allowed(
                    node.val,
                    finite_only=finite_only,
                    fragment=fragment,
                )
                return self._compile_const_raw(node.val)

            if isinstance(node, ExprUnOp):
                if node.arg >= len(local_vals):
                    raise TopologicalCycleError(
                        f"Out-of-order arg index {node.arg} at node {node_idx}.",
                        node_idx=node_idx,
                    )
                a = local_vals[node.arg]
                if node.op == "not":
                    if a.sort_tag != ("bool",):
                        raise FragmentViolationError(
                            f"Unary 'not' requires Bool operand, got {a.sort_tag[0]!r}.",
                            node_idx=node_idx,
                        )
                    return _CompiledVal(
                        expr=z3.Not(a.expr),
                        sort_tag=("bool",),
                        deg=0,
                        const_int=None,
                    )
                if node.op == "neg":
                    if a.sort_tag not in (("int",), ("real",)):
                        raise FragmentViolationError(
                            f"Unary 'neg' requires Int or Real operand, got {a.sort_tag[0]!r}.",
                            node_idx=node_idx,
                        )
                    c_int = -a.const_int if a.const_int is not None else None
                    return _CompiledVal(
                        expr=-a.expr,
                        sort_tag=a.sort_tag,
                        deg=a.deg,
                        const_int=c_int,
                    )
                if node.op == "bv_not":
                    if fragment in ("QF_LIA", "QF_LRA", "QF_NRA"):
                        raise FragmentViolationError(
                            f"{fragment} forbids bitvector operator 'bv_not'.",
                            node_idx=node_idx,
                        )
                    if a.sort_tag[0] != "finite_set":
                        raise FragmentViolationError(
                            f"Unary 'bv_not' requires FiniteSet operand, got {a.sort_tag[0]!r}.",
                            node_idx=node_idx,
                        )
                    return _CompiledVal(
                        expr=~a.expr,
                        sort_tag=a.sort_tag,
                        deg=0,
                        const_int=None,
                    )
                raise FragmentViolationError(
                    f"Unsupported unary op {node.op!r}.{_TRANSCENDENTAL_OP_HINT}",
                    node_idx=node_idx,
                )

            if isinstance(node, ExprBinOp):
                if node.left >= len(local_vals) or node.right >= len(local_vals):
                    raise TopologicalCycleError(
                        f"Out-of-order child index at node {node_idx}.",
                        node_idx=node_idx,
                    )
                l = local_vals[node.left]
                r = local_vals[node.right]
                op = node.op

                if op in ("and", "or", "implies", "xor", "iff"):
                    if l.sort_tag != ("bool",) or r.sort_tag != ("bool",):
                        raise FragmentViolationError(
                            f"Boolean op {op!r} requires Bool x Bool, got {l.sort_tag[0]!r} x {r.sort_tag[0]!r}.",
                            node_idx=node_idx,
                        )
                    if op == "and":
                        expr = z3.And(l.expr, r.expr)
                    elif op == "or":
                        expr = z3.Or(l.expr, r.expr)
                    elif op == "implies":
                        expr = z3.Implies(l.expr, r.expr)
                    elif op == "xor":
                        expr = z3.Xor(l.expr, r.expr)
                    else:
                        expr = l.expr == r.expr
                    return _CompiledVal(expr=expr, sort_tag=("bool",), deg=0, const_int=None)

                if op in ("eq", "neq"):
                    l, r = self._resolve_pair(l, r)
                    if l.sort_tag != r.sort_tag:
                        raise FragmentViolationError(
                            f"Sort mismatch in {op!r}: {l.sort_tag} vs {r.sort_tag}.",
                            node_idx=node_idx,
                        )
                    if l.sort_tag[0] == "tuple":
                        if op == "eq":
                            expr = _z3_and(self.ctx, [li == ri for li, ri in zip(l.expr, r.expr)])
                        else:
                            expr = _z3_or(self.ctx, [li != ri for li, ri in zip(l.expr, r.expr)])
                    else:
                        expr = (l.expr == r.expr) if op == "eq" else (l.expr != r.expr)
                    return _CompiledVal(expr=expr, sort_tag=("bool",), deg=0, const_int=None)

                if op in ("lt", "le", "gt", "ge"):
                    if l.sort_tag not in (("int",), ("real",)) or l.sort_tag != r.sort_tag:
                        raise FragmentViolationError(
                            f"Comparison {op!r} requires matching Int or Real sorts, got {l.sort_tag} vs {r.sort_tag}.",
                            node_idx=node_idx,
                        )
                    if op == "lt":
                        expr = l.expr < r.expr
                    elif op == "le":
                        expr = l.expr <= r.expr
                    elif op == "gt":
                        expr = l.expr > r.expr
                    else:
                        expr = l.expr >= r.expr
                    return _CompiledVal(expr=expr, sort_tag=("bool",), deg=0, const_int=None)

                if op in ("add", "sub", "mul"):
                    if l.sort_tag not in (("int",), ("real",)) or l.sort_tag != r.sort_tag:
                        raise FragmentViolationError(
                            f"Arithmetic {op!r} requires matching Int or Real sorts, got {l.sort_tag} vs {r.sort_tag}.",
                            node_idx=node_idx,
                        )
                    if op == "add":
                        c_int = (
                            l.const_int + r.const_int
                            if l.const_int is not None and r.const_int is not None
                            else None
                        )
                        return _CompiledVal(
                            expr=l.expr + r.expr,
                            sort_tag=l.sort_tag,
                            deg=max(l.deg, r.deg),
                            const_int=c_int,
                        )
                    if op == "sub":
                        c_int = (
                            l.const_int - r.const_int
                            if l.const_int is not None and r.const_int is not None
                            else None
                        )
                        return _CompiledVal(
                            expr=l.expr - r.expr,
                            sort_tag=l.sort_tag,
                            deg=max(l.deg, r.deg),
                            const_int=c_int,
                        )
                    # op == "mul"
                    deg = l.deg + r.deg
                    if deg >= 2 and fragment in ("QF_LIA", "QF_LRA", "QF_BV"):
                        hint = (
                            " Hint: switch SMTRel fragment to 'QF_NRA' (or use smt_rel(expr)) for "
                            "polynomial variable * variable multiplication."
                            if fragment in ("QF_LIA", "QF_LRA")
                            else ""
                        )
                        raise FragmentViolationError(
                            f"Non-linear variable * variable multiplication is rejected in fragment {fragment}.{hint}",
                            node_idx=node_idx,
                        )
                    c_int = (
                        l.const_int * r.const_int
                        if l.const_int is not None and r.const_int is not None
                        else None
                    )
                    return _CompiledVal(
                        expr=l.expr * r.expr,
                        sort_tag=l.sort_tag,
                        deg=deg,
                        const_int=c_int,
                    )

                if op == "mod":
                    if fragment in ("QF_LRA", "QF_NRA", "QF_BV"):
                        raise FragmentViolationError(
                            f"{fragment} forbids 'mod' operator.",
                            node_idx=node_idx,
                        )
                    if l.sort_tag != ("int",) or r.sort_tag != ("int",):
                        raise FragmentViolationError(
                            f"Operator 'mod' requires Int x Int, got {l.sort_tag} x {r.sort_tag}.",
                            node_idx=node_idx,
                        )
                    if r.const_int == 0:
                        raise FragmentViolationError(
                            "Modulo divisor in 'mod' cannot be zero.",
                            node_idx=node_idx,
                        )
                    if r.const_int is None:
                        raise FragmentViolationError(
                            "Modulo divisor in 'mod' must be a non-zero constant integer.",
                            node_idx=node_idx,
                        )
                    c_int = (
                        l.const_int % abs(r.const_int)
                        if l.const_int is not None
                        else None
                    )
                    r_mod = (
                        z3.IntVal(abs(r.const_int), ctx=self.ctx)
                        if r.const_int < 0
                        else r.expr
                    )
                    return _CompiledVal(
                        expr=l.expr % r_mod,
                        sort_tag=("int",),
                        deg=l.deg,
                        const_int=c_int,
                    )

                if op in ("bv_and", "bv_or", "bv_diff"):
                    if fragment in ("QF_LIA", "QF_LRA", "QF_NRA"):
                        raise FragmentViolationError(
                            f"{fragment} forbids bitset operator {op!r}.",
                            node_idx=node_idx,
                        )
                    l, r = self._resolve_pair(l, r)
                    if l.sort_tag[0] != "finite_set" or l.sort_tag != r.sort_tag:
                        raise FragmentViolationError(
                            f"Bitset op {op!r} requires matching FiniteSet(N) operands, got {l.sort_tag} x {r.sort_tag}.",
                            node_idx=node_idx,
                        )
                    if op == "bv_and":
                        expr = l.expr & r.expr
                    elif op == "bv_or":
                        expr = l.expr | r.expr
                    else:
                        expr = l.expr & (~r.expr)
                    return _CompiledVal(expr=expr, sort_tag=l.sort_tag, deg=0, const_int=None)

                if op == "in_set":
                    if fragment in ("QF_LIA", "QF_LRA", "QF_NRA"):
                        raise FragmentViolationError(
                            f"{fragment} forbids bitset membership operator 'in_set'.",
                            node_idx=node_idx,
                        )
                    if l.sort_tag != ("int",):
                        raise FragmentViolationError(
                            f"Operator 'in_set' requires Int element on left, got {l.sort_tag}.",
                            node_idx=node_idx,
                        )
                    if r.sort_tag[0] == "finite_set":
                        width = r.sort_tag[1]
                        one_bv = z3.BitVecVal(1, 1, ctx=self.ctx)
                        if l.const_int is not None:
                            idx = l.const_int
                            if idx < 0 or idx >= width:
                                raise FragmentViolationError(
                                    f"Constant element {idx} in 'in_set' out of range [0, {width - 1}].",
                                    node_idx=node_idx,
                                )
                            expr = z3.Extract(idx, idx, r.expr) == one_bv
                        else:
                            expr = _z3_or(
                                self.ctx,
                                [
                                    z3.And(
                                        l.expr == z3.IntVal(c, ctx=self.ctx),
                                        z3.Extract(c, c, r.expr) == one_bv,
                                    )
                                    for c in range(width)
                                ],
                            )
                        return _CompiledVal(expr=expr, sort_tag=("bool",), deg=0, const_int=None)
                    if r.sort_tag[0] == "bitset_lit":
                        els = r.sort_tag[1]
                        if l.const_int is not None:
                            expr = z3.BoolVal(l.const_int in els, ctx=self.ctx)
                        else:
                            expr = _z3_or(
                                self.ctx,
                                [l.expr == z3.IntVal(el, ctx=self.ctx) for el in els],
                            )
                        return _CompiledVal(expr=expr, sort_tag=("bool",), deg=0, const_int=None)
                    raise FragmentViolationError(
                        f"Operator 'in_set' requires FiniteSet right operand, got {r.sort_tag}.",
                        node_idx=node_idx,
                    )

                raise FragmentViolationError(
                    f"Unsupported binary op {op!r}.{_TRANSCENDENTAL_OP_HINT}",
                    node_idx=node_idx,
                )

            if isinstance(node, ExprIte):
                if (
                    node.cond >= len(local_vals)
                    or node.then_idx >= len(local_vals)
                    or node.else_idx >= len(local_vals)
                ):
                    raise TopologicalCycleError(
                        f"Out-of-order index in ExprIte at node {node_idx}.",
                        node_idx=node_idx,
                    )
                c = local_vals[node.cond]
                if c.sort_tag != ("bool",):
                    raise FragmentViolationError(
                        f"ExprIte condition must be Bool, got {c.sort_tag[0]!r}.",
                        node_idx=node_idx,
                    )
                t_raw = local_vals[node.then_idx]
                e_raw = local_vals[node.else_idx]
                t_fam = self._untyped_lit_family(t_raw)
                e_fam = self._untyped_lit_family(e_raw)
                if t_fam is not None and e_fam is not None:
                    if t_fam != e_fam:
                        raise FragmentViolationError(
                            f"ExprIte untyped literal branch mismatch: {t_fam!r} vs {e_fam!r}.",
                            node_idx=node_idx,
                        )
                    return _CompiledVal(
                        expr=None,
                        sort_tag=("ite_lit", t_fam, c.expr, t_raw, e_raw),
                        deg=0,
                        const_int=None,
                    )
                t_val, e_val = self._resolve_pair(t_raw, e_raw)
                if t_val.sort_tag != e_val.sort_tag:
                    raise FragmentViolationError(
                        f"ExprIte branch sort mismatch: {t_val.sort_tag} vs {e_val.sort_tag}.",
                        node_idx=node_idx,
                    )
                if t_val.sort_tag[0] == "tuple":
                    expr = [
                        z3.If(c.expr, ti, ei)
                        for ti, ei in zip(t_val.expr, e_val.expr)
                    ]
                else:
                    expr = z3.If(c.expr, t_val.expr, e_val.expr)
                return _CompiledVal(
                    expr=expr,
                    sort_tag=t_val.sort_tag,
                    deg=max(t_val.deg, e_val.deg),
                    const_int=None,
                )

            if isinstance(node, ExprTupleProj):
                if node.tuple_idx >= len(local_vals):
                    raise TopologicalCycleError(
                        f"Out-of-order tuple_idx={node.tuple_idx} at node {node_idx}.",
                        node_idx=node_idx,
                    )
                tup = local_vals[node.tuple_idx]
                if tup.sort_tag[0] != "tuple":
                    raise FragmentViolationError(
                        f"ExprTupleProj requires TupleSort expression, got {tup.sort_tag[0]!r}.",
                        node_idx=node_idx,
                    )
                field_tags = tup.sort_tag[1]
                if node.field_index < 0 or node.field_index >= len(field_tags):
                    raise FragmentViolationError(
                        f"ExprTupleProj field_index={node.field_index} out of bounds "
                        f"[0, {len(field_tags) - 1}].",
                        node_idx=node_idx,
                    )
                return _CompiledVal(
                    expr=tup.expr[node.field_index],
                    sort_tag=field_tags[node.field_index],
                    deg=tup.deg,
                    const_int=None,
                )

            if isinstance(node, ExprFiniteForAll):
                if node.bound_var in self.ports:
                    raise FootprintViolationError(
                        f"ExprFiniteForAll bound_var {node.bound_var!r} collides with declared port_id.",
                        node_idx=node_idx,
                        port_id=node.bound_var,
                    )
                if node.bound_var in cur_bints:
                    raise FragmentViolationError(
                        f"Nested/shadowed bound_var {node.bound_var!r} in ExprFiniteForAll.",
                        node_idx=node_idx,
                    )
                span = node.hi - node.lo + 1
                if node.hi < node.lo or span > 64:
                    raise TopologicalCycleError(
                        f"ExprFiniteForAll range [{node.lo}, {node.hi}] must have size in [1, 64].",
                        node_idx=node_idx,
                    )
                conj: list[z3.BoolRef] = []
                for c_num in range(node.lo, node.hi + 1):
                    inner_bints = dict(cur_bints)
                    inner_bints[node.bound_var] = (z3.IntVal(c_num, ctx=self.ctx), c_num)
                    bvals: list[_CompiledVal] = []
                    for bi, bn in enumerate(node.body_nodes):
                        bvals.append(eval_node(bn, bi, bvals, inner_bints))
                    body_root_val = bvals[node.body_root]
                    if body_root_val.sort_tag != ("bool",):
                        raise FragmentViolationError(
                            f"ExprFiniteForAll body_root must have Bool sort, got {body_root_val.sort_tag[0]!r}.",
                            node_idx=node_idx,
                        )
                    conj.append(body_root_val.expr)
                return _CompiledVal(
                    expr=_z3_and(self.ctx, conj),
                    sort_tag=("bool",),
                    deg=0,
                    const_int=None,
                )

            raise FragmentViolationError(
                f"Unsupported ExprDAG node type {type(node).__name__}.",
                node_idx=node_idx,
            )

        vals: list[_CompiledVal] = []
        for idx, node in enumerate(dag.nodes):
            vals.append(eval_node(node, idx, vals, init_bints))

        root = vals[dag.root_idx]
        if root.sort_tag[0] in ("enum_lit", "bitset_lit", "tuple_lit", "ite_lit"):
            if expected_sort_tag is not None:
                root = self._resolve_literal_against_tag(root, expected_sort_tag)
            else:
                raise FragmentViolationError(
                    f"ExprDAG root cannot be an untyped literal ({root.sort_tag[0]}).",
                    node_idx=dag.root_idx,
                )
        if (
            expected_sort_tag is not None
            and root.sort_tag != expected_sort_tag
            and (root.sort_tag, expected_sort_tag) != (("int",), ("real",))
        ):
            raise FragmentViolationError(
                f"ExprDAG root sort {root.sort_tag} does not match expected sort {expected_sort_tag}.",
                node_idx=dag.root_idx,
            )
        if require_bool and root.sort_tag != ("bool",):
            raise FragmentViolationError(
                f"Relation ExprDAG root must have Bool sort, got {root.sort_tag[0]!r}.",
                node_idx=dag.root_idx,
            )
        return root.expr

    def get_effective_rel_spec(
        self,
        comp_id: str,
        edit_id: str,
        boundary_id: str,
    ) -> RelationSpec:
        """Resolve effective RelationSpec for (comp_id, edit_id, boundary_id)."""
        if comp_id not in self.comps:
            raise CFSIRError(f"Unknown comp_id {comp_id!r}.", comp_id=comp_id)
        if edit_id not in self.edits:
            raise CFSIRError(f"Unknown edit_id {edit_id!r}.", edit_id=edit_id)
        if boundary_id not in self.org.boundaries:
            raise CFSIRError(f"Unknown boundary_id {boundary_id!r}.", boundary_id=boundary_id)

        ed = self.edits[edit_id]
        if isinstance(ed.edit_tag, EditNoOpTag) or comp_id not in ed.repl:
            return self.rel_map[(comp_id, self.org.identity_edit, boundary_id)]
        if (comp_id, edit_id, boundary_id) in self.rel_map:
            return self.rel_map[(comp_id, edit_id, boundary_id)]
        if (
            isinstance(ed.edit_tag, EditCompositeTag)
            and any(isinstance(st, EditNoOpTag) for st in ed.edit_tag.sub_tags)
            and not any(
                isinstance(st, EditCompDeleteTag) and comp_id in st.deleted_comp_ids
                for st in ed.edit_tag.sub_tags
            )
        ):
            return self.rel_map[(comp_id, self.org.identity_edit, boundary_id)]
        return FullRel(kind="full_rel")

    def is_unstated_rel(
        self,
        comp_id: str,
        edit_id: str,
        boundary_id: str,
    ) -> bool:
        """Return True iff the effective RelationSpec at (comp_id, edit_id, boundary_id) is UnstatedRel."""
        return isinstance(self.get_effective_rel_spec(comp_id, edit_id, boundary_id), UnstatedRel)

    def unstated_triples_for(
        self,
        comps: Sequence[str],
        pairs: Sequence[tuple[str, str]],
    ) -> list[str]:
        """Return canonical sorted unique UnstatedRel reason tags for (comps x pairs)."""
        reasons: set[str] = set()
        for cid in comps:
            for edit_id, boundary_id in pairs:
                spec = self.get_effective_rel_spec(cid, edit_id, boundary_id)
                if isinstance(spec, UnstatedRel):
                    reasons.add(
                        f"unstated_rel:{self.org.org_id}:{cid}@{edit_id},{boundary_id}:{spec.reason}"
                    )
        return sorted(reasons)

    def compile_relation_spec(
        self,
        comp_id: str,
        spec: RelationSpec,
        env: dict[str, list[z3.ExprRef]] | None = None,
    ) -> z3.BoolRef:
        """Compile an explicit RelationSpec against comp_id's footprint."""
        if comp_id not in self.comps:
            raise CFSIRError(f"Unknown comp_id {comp_id!r}.", comp_id=comp_id)
        fp = self.comps[comp_id].footprint
        fp_set = set(fp)
        active_env = env if env is not None else self.port_vars

        if isinstance(spec, FullRel):
            return z3.BoolVal(True, ctx=self.ctx)
        if isinstance(spec, UnstatedRel):
            raise CFSIRError(
                f"Cannot compile UnstatedRel for component {comp_id!r} ({spec.reason!r}) into a Z3 "
                "formula; check unstated_triples_for() first.",
                comp_id=comp_id,
                details={"reason": spec.reason},
            )
        if isinstance(spec, ExtRel):
            if not spec.rows:
                return z3.BoolVal(False, ctx=self.ctx)
            row_clauses: list[z3.BoolRef] = []
            for row in spec.rows:
                if len(row) != len(fp):
                    raise FragmentViolationError(
                        f"ExtRel row arity mismatch for {comp_id!r}: expected {len(fp)}, got {len(row)}.",
                        comp_id=comp_id,
                    )
                eqs = [self.eq_port_val(active_env[pid], gv, pid) for pid, gv in zip(fp, row)]
                row_clauses.append(_z3_and(self.ctx, eqs))
            return _z3_or(self.ctx, row_clauses)
        if isinstance(spec, SymFiniteRel):
            return self.compile_expr(
                spec.expr,
                fp_set,
                env=active_env,
                finite_only=True,
                require_bool=True,
            )
        if isinstance(spec, SMTRel):
            return self.compile_expr(
                spec.expr,
                fp_set,
                env=active_env,
                fragment=spec.fragment,
                finite_only=False,
                require_bool=True,
            )
        raise FragmentViolationError(f"Unsupported RelationSpec {spec!r}.", comp_id=comp_id)

    def compile_component_rel(
        self,
        comp_id: str,
        edit_id: str,
        boundary_id: str,
        env: dict[str, list[z3.ExprRef]] | None = None,
    ) -> z3.BoolRef:
        """Compile the effective relation L_j(a, b) into a Z3 BoolRef."""
        if comp_id not in self.comps:
            raise CFSIRError(f"Unknown comp_id {comp_id!r}.", comp_id=comp_id)
        if edit_id not in self.edits:
            raise CFSIRError(f"Unknown edit_id {edit_id!r}.", edit_id=edit_id)
        if boundary_id not in self.org.boundaries:
            raise CFSIRError(f"Unknown boundary_id {boundary_id!r}.", boundary_id=boundary_id)
        ed = self.edits[edit_id]
        eff_edit = (
            edit_id
            if (comp_id in ed.repl and not isinstance(ed.edit_tag, EditNoOpTag))
            else self.org.identity_edit
        )
        if env is None:
            cache_key = (comp_id, eff_edit, boundary_id)
            cached = self._rel_cache.get(cache_key)
            if cached is not None:
                return cached
            spec = self.get_effective_rel_spec(comp_id, edit_id, boundary_id)
            compiled = self.compile_relation_spec(comp_id, spec, env=None)
            self._rel_cache[cache_key] = compiled
            return compiled
        ekey = (id(env), comp_id, eff_edit, boundary_id)
        ecached = self._env_rel_cache.get(ekey)
        if ecached is not None and ecached[0] is env:
            return ecached[1]
        spec = self.get_effective_rel_spec(comp_id, edit_id, boundary_id)
        compiled = self.compile_relation_spec(comp_id, spec, env=env)
        if len(self._env_rel_cache) >= 4096:
            self._env_rel_cache.clear()
        self._env_rel_cache[ekey] = (env, compiled)
        return compiled

    def sol_formula(
        self,
        edit_id: str,
        boundary_id: str,
        comp_subset: Iterable[str] | None = None,
        env: dict[str, list[z3.ExprRef]] | None = None,
    ) -> z3.BoolRef:
        """Compile Sol_D(edit_id, boundary_id) or Sol_{comp_subset}(edit_id, boundary_id)."""
        if comp_subset is None:
            comp_ids = [c.comp_id for c in self.org.components]
            port_subset: list[str] | None = None
        else:
            comp_ids = list(comp_subset)
            seen_ports: set[str] = set()
            ordered_ports: list[str] = []
            for cid in comp_ids:
                if cid not in self.comps:
                    raise CFSIRError(f"Unknown comp_id {cid!r}.", comp_id=cid)
                for pid in self.comps[cid].footprint:
                    if pid not in seen_ports:
                        seen_ports.add(pid)
                        ordered_ports.append(pid)
            port_subset = ordered_ports

        unstated = self.unstated_triples_for(comp_ids, [(edit_id, boundary_id)])
        if unstated:
            raise CFSIRError(
                f"Raw sol_formula({edit_id!r}, {boundary_id!r}) called on subnetwork containing "
                f"UnstatedRel: {unstated}; check unstated_triples_for() first.",
                edit_id=edit_id,
                boundary_id=boundary_id,
                details={"unstated_triples": unstated},
            )

        clauses: list[z3.BoolRef] = [
            self.all_domain_constraints(env_override=env, port_subset=port_subset)
        ]
        for cid in comp_ids:
            clauses.append(self.compile_component_rel(cid, edit_id, boundary_id, env=env))
        return _z3_and(self.ctx, clauses)

    def sol_constraints(
        self,
        comp_ids: list[str],
        edit_id: str,
        boundary_id: str,
        env: dict[str, list[z3.ExprRef]] | None = None,
    ) -> z3.BoolRef:
        """Alias for sol_formula accepting an explicit component list."""
        if len(comp_ids) == len(self.comps) and set(comp_ids) == set(self.comps):
            return self.sol_formula(edit_id, boundary_id, comp_subset=None, env=env)
        return self.sol_formula(edit_id, boundary_id, comp_subset=comp_ids, env=env)

    def _decode_scalar_val(
        self,
        mv: z3.ExprRef,
        scalar_sort: ScalarSortUnion,
        port_id: str,
    ) -> Any:
        if isinstance(scalar_sort, BoolSort):
            if z3.is_true(mv):
                return GroundBool(kind="bool", value=True)
            if z3.is_false(mv):
                return GroundBool(kind="bool", value=False)
            raise CFSIRError(f"Cannot decode Bool model value {mv!r} for port {port_id!r}.")
        if isinstance(scalar_sort, EnumSort):
            _, ctor_map = self._get_or_create_enum_sort(scalar_sort)
            for sym, ctor in ctor_map.items():
                if z3.eq(mv, ctor):
                    return GroundEnum(kind="enum", value=sym)
            decl_name = mv.decl().name()
            if decl_name in ctor_map:
                return GroundEnum(kind="enum", value=decl_name)
            raise CFSIRError(f"Cannot decode Enum model value {mv!r} for port {port_id!r}.")
        if isinstance(scalar_sort, (IntRangeSort, IntSort, SymbolicParamSort)):
            if isinstance(mv, z3.IntNumRef):
                return GroundInt(kind="int", value=int(mv.as_long()))
            raise CFSIRError(f"Cannot decode Int model value {mv!r} for port {port_id!r}.")
        if isinstance(scalar_sort, RealSort):
            if isinstance(mv, z3.RatNumRef):
                frac = mv.as_fraction()
                return GroundReal(kind="real", num=int(frac.numerator), den=int(frac.denominator))
            if isinstance(mv, z3.AlgebraicNumRef):
                rec = _APPROX_VALUES.get()
                if rec is not None:
                    rec.setdefault(self.org.org_id, {})[port_id] = mv.sexpr()
                frac = mv.approx(20).as_fraction()
                return GroundReal(kind="real", num=int(frac.numerator), den=int(frac.denominator))
            if isinstance(mv, z3.IntNumRef):
                return GroundReal(kind="real", num=int(mv.as_long()), den=1)
            raise CFSIRError(f"Cannot decode Real model value {mv!r} for port {port_id!r}.")
        if isinstance(scalar_sort, FiniteSetSort):
            if isinstance(mv, z3.BitVecNumRef):
                raw = mv.as_long()
                elements = [
                    idx for idx in range(scalar_sort.universe_size) if (raw >> idx) & 1
                ]
                return GroundBitSet(kind="finite_set", elements=elements)
            raise CFSIRError(f"Cannot decode BitVec model value {mv!r} for port {port_id!r}.")
        raise CFSIRError(f"Unsupported scalar sort {scalar_sort!r} during model decoding.")

    def decode_port_val(
        self,
        model: z3.ModelRef,
        port_id: str,
        env: dict[str, list[z3.ExprRef]] | None = None,
    ) -> GroundVal:
        """Decode a port's Z3 model valuation into a typed GroundVal."""
        if port_id not in self.ports:
            raise FootprintViolationError(f"Unknown port {port_id!r}.", port_id=port_id)
        active_env = env if env is not None else self.port_vars
        pvs = active_env[port_id]
        field_sorts = self._port_field_sorts[port_id]
        port_sort = self.ports[port_id].sort

        if isinstance(port_sort, TupleSort):
            items = [
                self._decode_scalar_val(
                    model.eval(v, model_completion=True),
                    fs,
                    f"{port_id}__f{idx}",
                )
                for idx, (v, fs) in enumerate(zip(pvs, field_sorts))
            ]
            return GroundTuple(kind="tuple", items=items)

        mv = model.eval(pvs[0], model_completion=True)
        return self._decode_scalar_val(mv, field_sorts[0], port_id)

    def decode_model_bindings(
        self,
        model: z3.ModelRef,
        port_ids: Iterable[str] | None = None,
        env: dict[str, list[z3.ExprRef]] | None = None,
    ) -> list[PortValueBinding]:
        """Decode selected (or all) ports from a Z3 model into PortValueBindings."""
        pids = self.port_order if port_ids is None else list(port_ids)
        return [
            PortValueBinding(port_id=pid, value=self.decode_port_val(model, pid, env=env))
            for pid in pids
        ]


__all__ = [
    "CompiledOrg",
    "canonical_ground_val_key",
]
