"""Zero-eval recursive-descent formula parser, sort shorthand parser, and compact IR loader."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
import re
import sys
from typing import Any, Literal, Union

from pydantic import TypeAdapter

from fable_harness.ir.base import SemanticsMode
from fable_harness.ir.errors import (
    CFSIRError,
    FootprintViolationError,
    FragmentViolationError,
    TopologicalCycleError,
)
from fable_harness.ir.expr_dag import (
    BinOpKind,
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
    CompDecl,
    EditDecl,
    ExtRel,
    FullRel,
    OrganizationIR,
    RelationEntry,
    RelationSpec,
    SMTRel,
    SymFiniteRel,
    UnstatedRel,
)
from fable_harness.ir.primitives import DeclaredIndices, ScopeAndNormalLedger, ScopeLedgerEntry
from fable_harness.ir.question import (
    QAttribute,
    QConsistent,
    QId,
    QObs,
    QProd,
    QPurposeAR,
    QRule,
    QueryAST,
    QuestionIR,
    ScopeExclusion,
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
    ScalarGroundVal,
    ScalarPortSort,
    ScalarSortUnion,
    SymbolicParamSort,
    TupleSort,
    validate_ground_val_against_sort,
)
from fable_harness.ir.transport import CandidateAccountIR, PortMapEntry, TransportIR

_PORT_SORT_ADAPTER: TypeAdapter[PortSort] = TypeAdapter(PortSort)
_GROUND_VAL_ADAPTER: TypeAdapter[GroundVal] = TypeAdapter(GroundVal)
_REL_SPEC_ADAPTER: TypeAdapter[RelationSpec] = TypeAdapter(RelationSpec)

_BARE_IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_INT_LIT_RE = re.compile(r"^[+-]?\d+$")

_KEYWORDS: frozenset[str] = frozenset(
    {
        "and",
        "or",
        "not",
        "xor",
        "implies",
        "iff",
        "in",
        "if",
        "then",
        "else",
        "forall",
        "true",
        "True",
        "false",
        "False",
    }
)

_TRANSCENDENTAL_FUNCS: frozenset[str] = frozenset(
    {
        "sin",
        "cos",
        "tan",
        "asin",
        "acos",
        "atan",
        "sinh",
        "cosh",
        "tanh",
        "exp",
        "log",
        "ln",
        "log2",
        "log10",
        "sqrt",
    }
)


def is_bare_identifier(text: str) -> bool:
    """Return True if text is a bare identifier with no formula operators or whitespace."""
    return bool(_BARE_IDENT_RE.fullmatch(text))


# ---------------------------------------------------------------------------
# 1. Sort Shorthand Parser & GroundVal Coercer
# ---------------------------------------------------------------------------


def _split_top_level_commas(text: str) -> list[str]:
    parts: list[str] = []
    depth = 0
    in_quote: str | None = None
    escaped = False
    start = 0
    for idx, ch in enumerate(text):
        if escaped:
            escaped = False
            continue
        if in_quote is not None:
            if ch == "\\":
                escaped = True
            elif ch == in_quote:
                in_quote = None
            continue
        if ch in ("'", '"'):
            in_quote = ch
        elif ch in ("[", "(", "{"):
            depth += 1
        elif ch in ("]", ")", "}"):
            depth -= 1
            if depth < 0:
                raise CFSIRError(f"Unbalanced brackets in sort specification {text!r}.")
        elif ch == "," and depth == 0:
            part = text[start:idx].strip()
            if part:
                parts.append(part)
            else:
                raise CFSIRError(f"Empty element in sort specification {text!r}.")
            start = idx + 1
    if depth != 0 or in_quote is not None:
        raise CFSIRError(f"Unterminated bracket or quote in sort specification {text!r}.")
    tail = text[start:].strip()
    if tail:
        parts.append(tail)
    elif parts:
        raise CFSIRError(f"Trailing comma in sort specification {text!r}.")
    return parts


def parse_sort(spec: PortSort | ScalarPortSort | str | Mapping[str, Any]) -> PortSort:
    """Parse a PortSort object, dict, or concise string shorthand into a typed PortSort."""
    if isinstance(spec, ScalarPortSort):
        return spec.sort
    if isinstance(
        spec,
        (
            BoolSort,
            EnumSort,
            IntRangeSort,
            FiniteSetSort,
            IntSort,
            RealSort,
            SymbolicParamSort,
            TupleSort,
        ),
    ):
        return spec
    if isinstance(spec, Mapping):
        return _PORT_SORT_ADAPTER.validate_python(dict(spec))
    if not isinstance(spec, str):
        raise CFSIRError(f"Unsupported sort specification type: {type(spec).__name__}.")

    s = spec.strip()
    if not s:
        raise CFSIRError("Empty sort specification.")
    low = s.lower()

    if low == "bool":
        return BoolSort(kind="bool")
    if low == "int":
        return IntSort(kind="int", lower_bound=None, upper_bound=None)
    if low == "real":
        return RealSort(kind="real", nonnegative=False, strictly_positive=False)
    if low in ("nonneg_real", "real_nonnegative"):
        return RealSort(kind="real", nonnegative=True, strictly_positive=False)
    if low in ("pos_real", "real_positive", "strictly_positive_real"):
        return RealSort(kind="real", nonnegative=False, strictly_positive=True)

    m_int_cmp = re.fullmatch(r"int\s*(>=|<=|>|<)\s*([+-]?\d+)", s, flags=re.IGNORECASE)
    if m_int_cmp:
        op, num_s = m_int_cmp.group(1), m_int_cmp.group(2)
        val = int(num_s)
        if op == ">=":
            return IntSort(kind="int", lower_bound=val, upper_bound=None)
        if op == ">":
            return IntSort(kind="int", lower_bound=val + 1, upper_bound=None)
        if op == "<=":
            return IntSort(kind="int", lower_bound=None, upper_bound=val)
        return IntSort(kind="int", lower_bound=None, upper_bound=val - 1)

    m_real_cmp = re.fullmatch(r"real\s*(>=|>)\s*0(?:\.0+)?", s, flags=re.IGNORECASE)
    if m_real_cmp:
        op = m_real_cmp.group(1)
        if op == ">=":
            return RealSort(kind="real", nonnegative=True, strictly_positive=False)
        return RealSort(kind="real", nonnegative=False, strictly_positive=True)

    m_irange = re.fullmatch(
        r"(?:int_range|int)\s*\[\s*([+-]?\d+|\*)\s*(?:\.\.|,)\s*([+-]?\d+|\*)\s*\]",
        s,
        flags=re.IGNORECASE,
    )
    if m_irange:
        lo_raw, hi_raw = m_irange.group(1), m_irange.group(2)
        if lo_raw == "*" and hi_raw == "*":
            return IntSort(kind="int", lower_bound=None, upper_bound=None)
        if lo_raw == "*":
            return IntSort(kind="int", lower_bound=None, upper_bound=int(hi_raw))
        if hi_raw == "*":
            return IntSort(kind="int", lower_bound=int(lo_raw), upper_bound=None)
        return IntRangeSort(kind="int_range", lo=int(lo_raw), hi=int(hi_raw))

    m_ihalf_lo = re.fullmatch(r"int\s*\[\s*([+-]?\d+)\s*\.\.\s*\]", s, flags=re.IGNORECASE)
    if m_ihalf_lo:
        return IntSort(kind="int", lower_bound=int(m_ihalf_lo.group(1)), upper_bound=None)

    m_ihalf_hi = re.fullmatch(r"int\s*\[\s*\.\.\s*([+-]?\d+)\s*\]", s, flags=re.IGNORECASE)
    if m_ihalf_hi:
        return IntSort(kind="int", lower_bound=None, upper_bound=int(m_ihalf_hi.group(1)))

    m_enum = re.fullmatch(r"enum\s*(?:\[(.*)\]|\((.*)\))", s, flags=re.IGNORECASE | re.DOTALL)
    if m_enum:
        inner = m_enum.group(1) if m_enum.group(1) is not None else m_enum.group(2)
        items = _split_top_level_commas(inner)
        syms: list[str] = []
        for item in items:
            if (len(item) >= 2) and (
                (item[0] == "'" and item[-1] == "'") or (item[0] == '"' and item[-1] == '"')
            ):
                sym = item[1:-1]
            else:
                sym = item
            if not sym:
                raise CFSIRError(f"Empty symbol in EnumSort shorthand {spec!r}.")
            syms.append(sym)
        if not syms:
            raise CFSIRError(f"EnumSort shorthand {spec!r} must list at least one symbol.")
        return EnumSort(kind="enum", symbols=syms)

    m_fs = re.fullmatch(
        r"(?:finite_set|bitset|set)\s*(?:\[\s*(\d+)\s*\]|\(\s*(\d+)\s*\))",
        s,
        flags=re.IGNORECASE,
    )
    if m_fs:
        n_str = m_fs.group(1) if m_fs.group(1) is not None else m_fs.group(2)
        return FiniteSetSort(kind="finite_set", universe_size=int(n_str))

    m_param = re.fullmatch(
        r"(?:symbolic_param|param)\s*(?:\[(.*)\]|\((.*)\))",
        s,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if m_param:
        inner = m_param.group(1) if m_param.group(1) is not None else m_param.group(2)
        if "," in inner:
            parts = _split_top_level_commas(inner)
        elif "<=" in inner:
            parts = [p.strip() for p in inner.split("<=", 1)]
        elif ":" in inner:
            parts = [p.strip() for p in inner.split(":", 1)]
        else:
            raise CFSIRError(f"Invalid symbolic_param shorthand {spec!r}; expected [name, bound].")
        if len(parts) != 2 or not _INT_LIT_RE.fullmatch(parts[1]):
            raise CFSIRError(f"Invalid symbolic_param shorthand {spec!r}; expected [name, bound].")
        pname = parts[0].strip().strip("'\"")
        if not pname:
            raise CFSIRError(f"Empty param_name in symbolic_param shorthand {spec!r}.")
        return SymbolicParamSort(
            kind="symbolic_param",
            param_name=pname,
            domain_card_bound=int(parts[1]),
        )

    m_tup = re.fullmatch(r"tuple\s*(?:\[(.*)\]|\((.*)\))", s, flags=re.IGNORECASE | re.DOTALL)
    if m_tup:
        inner = m_tup.group(1) if m_tup.group(1) is not None else m_tup.group(2)
        raw_fields = _split_top_level_commas(inner)
        if not raw_fields:
            raise CFSIRError(f"TupleSort shorthand {spec!r} must contain at least one field.")
        wrapped: list[ScalarPortSort] = []
        for rf in raw_fields:
            fs = parse_sort(rf)
            if isinstance(fs, TupleSort):
                raise FragmentViolationError(
                    f"Nested TupleSort is not permitted inside tuple shorthand {spec!r}."
                )
            wrapped.append(ScalarPortSort(sort=fs))
        return TupleSort(kind="tuple", field_sorts=wrapped)

    raise CFSIRError(f"Unrecognized sort shorthand {spec!r}.")


def _parse_rational_fraction(text: str) -> Fraction:
    s = text.strip()
    try:
        return Fraction(s)
    except (ValueError, ZeroDivisionError) as exc:
        raise FragmentViolationError(f"Invalid real constant {text!r}: {exc}") from exc


def _float_sig_digits(val: float) -> int:
    """Number of significant decimal digits in the shortest representation of a finite float."""
    return len(Decimal(repr(val)).normalize().as_tuple().digits)


def _present_nonempty(mapping: Mapping[str, Any], key: str, default: Any, context: str) -> Any:
    """Return mapping[key] when present and non-empty; the default when absent; refuse "" and None."""
    if key not in mapping:
        return default
    val = mapping[key]
    if val is None or (isinstance(val, str) and val == ""):
        raise CFSIRError(
            f"{context} {key!r} was given as {val!r}; omit the key to use the default, or give a non-empty value."
        )
    return val


def coerce_ground_val_for_sort(
    val: Any,
    sort: PortSort | ScalarPortSort,
    *,
    port_id: str = "",
) -> GroundVal:
    """Coerce raw Python values or GroundVal dicts into a typed GroundVal matching sort."""
    target_sort: PortSort = sort.sort if isinstance(sort, ScalarPortSort) else sort

    if isinstance(val, Mapping) and "kind" in val:
        gv = _GROUND_VAL_ADAPTER.validate_python(dict(val))
    elif isinstance(val, (GroundBool, GroundEnum, GroundInt, GroundReal, GroundBitSet, GroundTuple)):
        gv = val
    elif isinstance(target_sort, BoolSort):
        if isinstance(val, bool):
            gv = GroundBool(kind="bool", value=val)
        elif isinstance(val, str) and val.strip().lower() in ("true", "false"):
            gv = GroundBool(kind="bool", value=(val.strip().lower() == "true"))
        else:
            raise FragmentViolationError(
                f"Cannot coerce {val!r} to BoolSort for port {port_id!r}."
                if port_id
                else f"Cannot coerce {val!r} to BoolSort.",
                port_id=port_id or None,
            )
    elif isinstance(target_sort, EnumSort):
        if isinstance(val, str):
            gv = GroundEnum(kind="enum", value=val)
        else:
            raise FragmentViolationError(
                f"Cannot coerce {val!r} to EnumSort for port {port_id!r}."
                if port_id
                else f"Cannot coerce {val!r} to EnumSort.",
                port_id=port_id or None,
            )
    elif isinstance(target_sort, (IntSort, IntRangeSort, SymbolicParamSort)):
        if isinstance(val, int) and not isinstance(val, bool):
            gv = GroundInt(kind="int", value=val)
        elif isinstance(val, str) and _INT_LIT_RE.fullmatch(val.strip()):
            gv = GroundInt(kind="int", value=int(val.strip()))
        else:
            raise FragmentViolationError(
                f"Cannot coerce {val!r} to integer sort for port {port_id!r}."
                if port_id
                else f"Cannot coerce {val!r} to integer sort.",
                port_id=port_id or None,
            )
    elif isinstance(target_sort, RealSort):
        if isinstance(val, int) and not isinstance(val, bool):
            gv = GroundReal(kind="real", num=val, den=1)
        elif isinstance(val, Decimal):
            if not val.is_finite():
                raise FragmentViolationError(
                    f"Non-finite decimal {val!r} is not valid for RealSort.",
                    port_id=port_id or None,
                )
            f = Fraction(val)
            gv = GroundReal(kind="real", num=f.numerator, den=f.denominator)
        elif isinstance(val, float):
            if _float_sig_digits(val) > sys.float_info.dig:
                raise FragmentViolationError(
                    f"Float {val!r} for port {port_id!r} has more than {sys.float_info.dig} significant "
                    "digits and may have lost digits; give it as a string such as \"n/d\" or a Decimal."
                    if port_id
                    else f"Float {val!r} has more than {sys.float_info.dig} significant digits and may "
                    "have lost digits; give it as a string such as \"n/d\" or a Decimal.",
                    port_id=port_id or None,
                )
            f = Fraction(str(val))
            gv = GroundReal(kind="real", num=f.numerator, den=f.denominator)
        elif isinstance(val, Fraction):
            gv = GroundReal(kind="real", num=val.numerator, den=val.denominator)
        elif isinstance(val, str):
            f = _parse_rational_fraction(val)
            gv = GroundReal(kind="real", num=f.numerator, den=f.denominator)
        else:
            raise FragmentViolationError(
                f"Cannot coerce {val!r} to RealSort for port {port_id!r}."
                if port_id
                else f"Cannot coerce {val!r} to RealSort.",
                port_id=port_id or None,
            )
    elif isinstance(target_sort, FiniteSetSort):
        if isinstance(val, (list, tuple, set, frozenset)) and all(
            isinstance(el, int) and not isinstance(el, bool) for el in val
        ):
            elems = sorted(val) if isinstance(val, (set, frozenset)) else list(val)
            gv = GroundBitSet(kind="finite_set", elements=elems)
        else:
            raise FragmentViolationError(
                f"Cannot coerce {val!r} to FiniteSetSort for port {port_id!r}."
                if port_id
                else f"Cannot coerce {val!r} to FiniteSetSort.",
                port_id=port_id or None,
            )
    elif isinstance(target_sort, TupleSort):
        if isinstance(val, (list, tuple)) and len(val) == len(target_sort.field_sorts):
            coerced_items: list[ScalarGroundVal] = []
            for idx, (item, fs) in enumerate(zip(val, target_sort.field_sorts)):
                sub_pid = f"{port_id}__f{idx}" if port_id else ""
                c_item = coerce_ground_val_for_sort(item, fs.sort, port_id=sub_pid)
                assert not isinstance(c_item, GroundTuple)
                coerced_items.append(c_item)
            gv = GroundTuple(kind="tuple", items=coerced_items)
        else:
            raise FragmentViolationError(
                f"Cannot coerce {val!r} to TupleSort of arity {len(target_sort.field_sorts)}.",
                port_id=port_id or None,
            )
    else:
        raise FragmentViolationError(
            f"Unsupported sort {target_sort!r}.",
            port_id=port_id or None,
        )

    if isinstance(target_sort, RealSort) and isinstance(gv, GroundInt):
        gv = GroundReal(kind="real", num=gv.value, den=1)
    validate_ground_val_against_sort(gv, target_sort, port_id=port_id)
    return gv


# ---------------------------------------------------------------------------
# 2. Tokenizer & Recursive-Descent Parser -> Sort-Aware ExprDAG
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class _Tok:
    kind: str
    value: str
    pos: int


_MULTI_OPS: tuple[str, ...] = (
    "<=>",
    "<->",
    "<=",
    ">=",
    "!=",
    "==",
    "=>",
    "->",
    "..",
    "**",
    "&&",
    "||",
)
_SINGLE_OPS: frozenset[str] = frozenset("=<>+-*/%&|~!^()[]{},:.\\")


def _tokenize(text: str) -> list[_Tok]:
    tokens: list[_Tok] = []
    n = len(text)
    i = 0
    while i < n:
        ch = text[i]
        if ch.isspace():
            i += 1
            continue
        if ch == "^":
            raise CFSIRError(
                "Ambiguous operator '^' in formula: use '**' for exponentiation "
                "(e.g. x ** 2) or 'xor' for boolean exclusive-or."
            )
        matched_multi = False
        for mop in _MULTI_OPS:
            if text.startswith(mop, i):
                tokens.append(_Tok("OP", mop, i))
                i += len(mop)
                matched_multi = True
                break
        if matched_multi:
            continue

        if ch in ("'", '"'):
            quote = ch
            j = i + 1
            chars: list[str] = []
            closed = False
            while j < n:
                c = text[j]
                if c == "\\":
                    if j + 1 >= n:
                        raise CFSIRError(f"Unterminated escape in string literal at position {i}.")
                    nxt = text[j + 1]
                    if nxt == "n":
                        chars.append("\n")
                    elif nxt == "t":
                        chars.append("\t")
                    else:
                        chars.append(nxt)
                    j += 2
                    continue
                if c == quote:
                    closed = True
                    j += 1
                    break
                chars.append(c)
                j += 1
            if not closed:
                raise CFSIRError(f"Unterminated string literal at position {i}.")
            tokens.append(_Tok("STR", "".join(chars), i))
            i = j
            continue

        if ch.isdigit():
            j = i
            while j < n and text[j].isdigit():
                j += 1
            if j < n and text[j] == "." and j + 1 < n and text[j + 1].isdigit():
                j += 1
                while j < n and text[j].isdigit():
                    j += 1
                tokens.append(_Tok("REAL", text[i:j], i))
            else:
                tokens.append(_Tok("INT", text[i:j], i))
            i = j
            continue

        if ch.isalpha() or ch == "_":
            j = i + 1
            while j < n and (text[j].isalnum() or text[j] == "_"):
                j += 1
            ident = text[i:j]
            if ident in _KEYWORDS:
                tokens.append(_Tok("KW", ident, i))
            else:
                tokens.append(_Tok("IDENT", ident, i))
            i = j
            continue

        if ch in _SINGLE_OPS:
            tokens.append(_Tok("OP", ch, i))
            i += 1
            continue

        raise CFSIRError(f"Unexpected character {ch!r} at position {i} in formula {text!r}.")

    tokens.append(_Tok("EOF", "", n))
    return tokens


# Internal parser AST nodes (compiled to ExprDAG in Pass 2).
@dataclass(frozen=True)
class _PIdent:
    name: str


@dataclass(frozen=True)
class _PBoolLit:
    value: bool


@dataclass(frozen=True)
class _PStrLit:
    value: str


@dataclass(frozen=True)
class _PNumLit:
    value: Fraction
    is_real: bool


@dataclass(frozen=True)
class _PBitSet:
    elements: tuple[int, ...]


@dataclass(frozen=True)
class _PTuple:
    items: tuple["_PNode", ...]


@dataclass(frozen=True)
class _PNeg:
    arg: "_PNode"


@dataclass(frozen=True)
class _PUnOp:
    op: Literal["not", "bv_not"]
    arg: "_PNode"


@dataclass(frozen=True)
class _PBinOp:
    op: BinOpKind
    left: "_PNode"
    right: "_PNode"


@dataclass(frozen=True)
class _PDiv:
    left: "_PNode"
    right: "_PNode"


@dataclass(frozen=True)
class _PPow:
    base: "_PNode"
    exp: int


@dataclass(frozen=True)
class _PChainCmp:
    operands: tuple["_PNode", ...]
    ops: tuple[BinOpKind, ...]


@dataclass(frozen=True)
class _PIte:
    cond: "_PNode"
    then_e: "_PNode"
    else_e: "_PNode"


@dataclass(frozen=True)
class _PTupleProj:
    base: "_PNode"
    field_idx: int


@dataclass(frozen=True)
class _PForAll:
    bound_var: str
    lo: int
    hi: int
    body: "_PNode"


_PNode = Union[
    _PIdent,
    _PBoolLit,
    _PStrLit,
    _PNumLit,
    _PBitSet,
    _PTuple,
    _PNeg,
    _PUnOp,
    _PBinOp,
    _PDiv,
    _PPow,
    _PChainCmp,
    _PIte,
    _PTupleProj,
    _PForAll,
]


class _FormulaParser:
    def __init__(self, tokens: list[_Tok], source_text: str) -> None:
        self.tokens = tokens
        self.pos = 0
        self.source_text = source_text

    def cur(self) -> _Tok:
        return self.tokens[self.pos]

    def peek(self, offset: int = 1) -> _Tok:
        idx = self.pos + offset
        if idx >= len(self.tokens):
            return self.tokens[-1]
        return self.tokens[idx]

    def advance(self) -> _Tok:
        tok = self.tokens[self.pos]
        self.pos += 1
        return tok

    def match_op(self, *ops: str) -> _Tok | None:
        t = self.cur()
        if t.kind == "OP" and t.value in ops:
            self.pos += 1
            return t
        return None

    def match_kw(self, *kws: str) -> _Tok | None:
        t = self.cur()
        if t.kind == "KW" and t.value in kws:
            self.pos += 1
            return t
        return None

    def expect_op(self, op: str) -> _Tok:
        t = self.cur()
        if t.kind == "OP" and t.value == op:
            self.pos += 1
            return t
        raise CFSIRError(
            f"Expected {op!r} at position {t.pos}, got {t.value or t.kind!r} in {self.source_text!r}."
        )

    def expect_kw(self, kw: str) -> _Tok:
        t = self.cur()
        if t.kind == "KW" and t.value == kw:
            self.pos += 1
            return t
        raise CFSIRError(
            f"Expected keyword {kw!r} at position {t.pos}, got {t.value or t.kind!r} in {self.source_text!r}."
        )

    def _parse_signed_int(self, context: str) -> int:
        sign = 1
        if self.match_op("-"):
            sign = -1
        elif self.match_op("+"):
            sign = 1
        t = self.cur()
        if t.kind != "INT":
            raise CFSIRError(
                f"Expected integer literal {context} at position {t.pos}, got {t.value or t.kind!r}."
            )
        self.advance()
        return sign * int(t.value)

    def parse(self) -> _PNode:
        expr = self.parse_expr()
        if self.cur().kind != "EOF":
            t = self.cur()
            raise CFSIRError(
                f"Unexpected trailing token {t.value!r} at position {t.pos} in {self.source_text!r}."
            )
        return expr

    def parse_expr(self) -> _PNode:
        return self.parse_ternary()

    def parse_ternary(self) -> _PNode:
        if self.match_kw("if"):
            cond = self.parse_expr()
            self.expect_kw("then")
            then_e = self.parse_expr()
            self.expect_kw("else")
            else_e = self.parse_expr()
            return _PIte(cond, then_e, else_e)

        if self.match_kw("forall"):
            if self.cur().kind == "OP" and self.cur().value == "(":
                return self._parse_forall_call_after_kw()
            v_tok = self.cur()
            if v_tok.kind != "IDENT":
                raise CFSIRError(
                    f"Expected bound variable identifier after 'forall' at position {v_tok.pos}."
                )
            self.advance()
            self.expect_kw("in")
            lo = self._parse_signed_int("for forall lower bound")
            self.expect_op("..")
            hi = self._parse_signed_int("for forall upper bound")
            self.expect_op(":")
            body = self.parse_expr()
            return _PForAll(v_tok.value, lo, hi, body)

        then_e = self.parse_iff()
        if self.match_kw("if"):
            cond = self.parse_iff()
            self.expect_kw("else")
            else_e = self.parse_expr()
            return _PIte(cond, then_e, else_e)
        return then_e

    def _parse_forall_call_after_kw(self) -> _PNode:
        self.expect_op("(")
        v_tok = self.cur()
        if v_tok.kind not in ("IDENT", "STR"):
            raise CFSIRError(f"Expected bound variable name in forall(...) at position {v_tok.pos}.")
        self.advance()
        bvar = v_tok.value
        if not self.match_kw("in"):
            self.expect_op(",")
        lo = self._parse_signed_int("for forall lower bound")
        if self.match_op(".."):
            hi = self._parse_signed_int("for forall upper bound")
        else:
            self.expect_op(",")
            hi = self._parse_signed_int("for forall upper bound")
        self.expect_op(",")
        body = self.parse_expr()
        self.expect_op(")")
        return _PForAll(bvar, lo, hi, body)

    def parse_iff(self) -> _PNode:
        left = self.parse_implies()
        while self.match_kw("iff") or self.match_op("<->", "<=>"):
            right = self.parse_implies()
            left = _PBinOp("iff", left, right)
        return left

    def parse_implies(self) -> _PNode:
        left = self.parse_or()
        if self.match_kw("implies") or self.match_op("->", "=>"):
            right = self.parse_implies()
            return _PBinOp("implies", left, right)
        return left

    def parse_or(self) -> _PNode:
        left = self.parse_xor()
        while self.match_kw("or") or self.match_op("||"):
            right = self.parse_xor()
            left = _PBinOp("or", left, right)
        return left

    def parse_xor(self) -> _PNode:
        left = self.parse_and()
        while self.match_kw("xor"):
            right = self.parse_and()
            left = _PBinOp("xor", left, right)
        return left

    def parse_and(self) -> _PNode:
        left = self.parse_not()
        while self.match_kw("and") or self.match_op("&&"):
            right = self.parse_not()
            left = _PBinOp("and", left, right)
        return left

    def parse_not(self) -> _PNode:
        if self.match_kw("not") or self.match_op("!"):
            return _PUnOp("not", self.parse_not())
        return self.parse_comparison()

    def parse_comparison(self) -> _PNode:
        first = self.parse_bvor()
        if self.match_kw("in"):
            rhs = self.parse_bvor()
            return _PBinOp("in_set", first, rhs)
        if (
            self.cur().kind == "KW"
            and self.cur().value == "not"
            and self.peek().kind == "KW"
            and self.peek().value == "in"
        ):
            self.advance()
            self.advance()
            rhs = self.parse_bvor()
            return _PUnOp("not", _PBinOp("in_set", first, rhs))

        cmp_map: dict[str, BinOpKind] = {
            "==": "eq",
            "=": "eq",
            "!=": "neq",
            "<": "lt",
            "<=": "le",
            ">": "gt",
            ">=": "ge",
        }
        operands: list[_PNode] = [first]
        ops: list[BinOpKind] = []
        while self.cur().kind == "OP" and self.cur().value in cmp_map:
            op_tok = self.advance()
            ops.append(cmp_map[op_tok.value])
            operands.append(self.parse_bvor())
        if not ops:
            return first
        if len(ops) == 1:
            return _PBinOp(ops[0], operands[0], operands[1])
        return _PChainCmp(tuple(operands), tuple(ops))

    def parse_bvor(self) -> _PNode:
        left = self.parse_bvand()
        while True:
            t = self.match_op("|", "\\")
            if t is None:
                break
            right = self.parse_bvand()
            left = _PBinOp("bv_or" if t.value == "|" else "bv_diff", left, right)
        return left

    def parse_bvand(self) -> _PNode:
        left = self.parse_add()
        while self.match_op("&"):
            right = self.parse_add()
            left = _PBinOp("bv_and", left, right)
        return left

    def parse_add(self) -> _PNode:
        left = self.parse_mul()
        while True:
            t = self.match_op("+", "-")
            if t is None:
                break
            right = self.parse_mul()
            left = _PBinOp("add" if t.value == "+" else "sub", left, right)
        return left

    def parse_mul(self) -> _PNode:
        left = self.parse_unary()
        while True:
            t = self.match_op("*", "/", "%")
            if t is None:
                break
            right = self.parse_unary()
            if t.value == "*":
                left = _PBinOp("mul", left, right)
            elif t.value == "/":
                left = _PDiv(left, right)
            else:
                left = _PBinOp("mod", left, right)
        return left

    def parse_unary(self) -> _PNode:
        if self.match_op("-"):
            return _PNeg(self.parse_unary())
        if self.match_op("+"):
            return self.parse_unary()
        if self.match_op("~"):
            return _PUnOp("bv_not", self.parse_unary())
        return self.parse_power()

    def parse_power(self) -> _PNode:
        base = self.parse_postfix()
        if self.match_op("**"):
            sign = 1
            if self.match_op("-"):
                sign = -1
            elif self.match_op("+"):
                sign = 1
            t = self.cur()
            if t.kind != "INT":
                raise FragmentViolationError(
                    f"Exponent for '**' must be a non-negative integer constant, got {t.value or t.kind!r}."
                )
            self.advance()
            exp_val = sign * int(t.value)
            if exp_val < 0 or exp_val > 8:
                raise FragmentViolationError(
                    f"Exponent {exp_val} out of supported range [0, 8] for '**'."
                )
            return _PPow(base, exp_val)
        return base

    def parse_postfix(self) -> _PNode:
        expr = self.parse_primary()
        while True:
            if self.match_op("."):
                t = self.cur()
                if t.kind != "INT":
                    raise CFSIRError(
                        f"Expected integer field index after '.' at position {t.pos}, got {t.value or t.kind!r}."
                    )
                self.advance()
                expr = _PTupleProj(expr, int(t.value))
            elif self.match_op("["):
                idx_val = self._parse_signed_int("for tuple index")
                if idx_val < 0:
                    raise CFSIRError(f"Tuple projection index must be >= 0, got {idx_val}.")
                self.expect_op("]")
                expr = _PTupleProj(expr, idx_val)
            else:
                break
        return expr

    def parse_primary(self) -> _PNode:
        t = self.cur()

        if self.match_op("("):
            first = self.parse_expr()
            if self.match_op(","):
                items = [first]
                if not self.match_op(")"):
                    while True:
                        items.append(self.parse_expr())
                        if not self.match_op(","):
                            break
                    self.expect_op(")")
                return _PTuple(tuple(items))
            self.expect_op(")")
            return first

        if self.match_op("{"):
            elems: list[int] = []
            if not self.match_op("}"):
                while True:
                    el = self._parse_signed_int("inside finite set literal '{...}'")
                    if el < 0:
                        raise FragmentViolationError(
                            f"Finite set literal element {el} must be >= 0."
                        )
                    elems.append(el)
                    if not self.match_op(","):
                        break
                self.expect_op("}")
            return _PBitSet(tuple(elems))

        if t.kind == "KW" and t.value in ("true", "True"):
            self.advance()
            return _PBoolLit(True)
        if t.kind == "KW" and t.value in ("false", "False"):
            self.advance()
            return _PBoolLit(False)

        if t.kind == "STR":
            self.advance()
            return _PStrLit(t.value)

        if t.kind == "INT":
            self.advance()
            return _PNumLit(Fraction(int(t.value), 1), is_real=False)

        if t.kind == "REAL":
            self.advance()
            return _PNumLit(Fraction(t.value), is_real=True)

        if t.kind == "IDENT":
            name = t.value
            if self.peek().kind == "OP" and self.peek().value == "(":
                return self._parse_call(name)
            self.advance()
            return _PIdent(name)

        raise CFSIRError(
            f"Unexpected token {t.value or t.kind!r} at position {t.pos} in formula {self.source_text!r}."
        )

    def _parse_call(self, func_name: str) -> _PNode:
        if func_name in _TRANSCENDENTAL_FUNCS:
            raise FragmentViolationError(
                f"Unsupported transcendental operator {func_name!r}. "
                "Register an AlgebraicReparamDecl via algebraic_reparam(...) for transcendental functions."
            )
        self.advance()  # func_name
        self.expect_op("(")

        if func_name == "bitset":
            elems: list[int] = []
            if not self.match_op(")"):
                while True:
                    el = self._parse_signed_int("inside bitset(...)")
                    if el < 0:
                        raise FragmentViolationError(f"bitset element {el} must be >= 0.")
                    elems.append(el)
                    if not self.match_op(","):
                        break
                self.expect_op(")")
            return _PBitSet(tuple(elems))

        if func_name == "tuple":
            args: list[_PNode] = []
            if not self.match_op(")"):
                while True:
                    args.append(self.parse_expr())
                    if not self.match_op(","):
                        break
                self.expect_op(")")
            if not args:
                raise CFSIRError("tuple(...) literal must have at least one item.")
            return _PTuple(tuple(args))

        if func_name == "forall":
            v_tok = self.cur()
            if v_tok.kind not in ("IDENT", "STR"):
                raise CFSIRError(f"Expected bound variable name in forall(...) at position {v_tok.pos}.")
            self.advance()
            if not self.match_kw("in"):
                self.expect_op(",")
            lo = self._parse_signed_int("for forall lower bound")
            if self.match_op(".."):
                hi = self._parse_signed_int("for forall upper bound")
            else:
                self.expect_op(",")
                hi = self._parse_signed_int("for forall upper bound")
            self.expect_op(",")
            body = self.parse_expr()
            self.expect_op(")")
            return _PForAll(v_tok.value, lo, hi, body)

        args = []
        if not self.match_op(")"):
            while True:
                args.append(self.parse_expr())
                if not self.match_op(","):
                    break
            self.expect_op(")")

        if func_name == "ite":
            if len(args) != 3:
                raise CFSIRError(f"ite(...) requires 3 arguments, got {len(args)}.")
            return _PIte(args[0], args[1], args[2])
        if func_name == "bv_not":
            if len(args) != 1:
                raise CFSIRError(f"bv_not(...) requires 1 argument, got {len(args)}.")
            return _PUnOp("bv_not", args[0])
        if func_name in ("bv_and", "bv_or", "bv_diff", "in_set", "mod"):
            if len(args) != 2:
                raise CFSIRError(f"{func_name}(...) requires 2 arguments, got {len(args)}.")
            return _PBinOp(func_name, args[0], args[1])  # type: ignore[arg-type]
        if func_name == "tuple_proj":
            if len(args) != 2 or not isinstance(args[1], _PNumLit) or args[1].is_real or args[1].value.denominator != 1:
                raise CFSIRError("tuple_proj(expr, field_index) requires a non-negative integer field_index.")
            fidx = int(args[1].value)
            if fidx < 0:
                raise CFSIRError(f"tuple_proj field_index must be >= 0, got {fidx}.")
            return _PTupleProj(args[0], fidx)

        raise FragmentViolationError(
            f"Unsupported function call {func_name!r} in formula. "
            "If this is a transcendental law, register it via algebraic_reparam(...)."
        )


class _DagEmitter:
    """Minimal topological ExprDAG / BodyExprNode emitter (zero external imports)."""

    def __init__(self, *, allow_forall: bool = True) -> None:
        self.nodes: list[Any] = []
        self.allow_forall = allow_forall

    def _push(self, node: Any) -> int:
        idx = len(self.nodes)
        self.nodes.append(node)
        return idx

    def var(self, port_id: str) -> int:
        return self._push(ExprVar(kind="var", port_id=port_id))

    def const(self, val: GroundVal) -> int:
        return self._push(ExprConst(kind="const", val=val))

    def bool_const(self, v: bool) -> int:
        return self.const(GroundBool(kind="bool", value=v))

    def int_const(self, v: int) -> int:
        return self.const(GroundInt(kind="int", value=v))

    def real_const(self, num: int, den: int = 1) -> int:
        return self.const(GroundReal(kind="real", num=num, den=den))

    def enum_const(self, v: str) -> int:
        return self.const(GroundEnum(kind="enum", value=v))

    def bitset_const(self, elements: Sequence[int]) -> int:
        return self.const(GroundBitSet(kind="finite_set", elements=list(elements)))

    def tuple_const(self, items: Sequence[ScalarGroundVal]) -> int:
        return self.const(GroundTuple(kind="tuple", items=list(items)))

    def unop(self, op: Literal["not", "neg", "bv_not"], arg: int) -> int:
        return self._push(ExprUnOp(kind="unop", op=op, arg=arg))

    def binop(self, op: BinOpKind, left: int, right: int) -> int:
        return self._push(ExprBinOp(kind="binop", op=op, left=left, right=right))

    def and_many(self, args: Sequence[int]) -> int:
        cur = args[0]
        for nxt in args[1:]:
            cur = self.binop("and", cur, nxt)
        return cur

    def ite(self, cond: int, then_idx: int, else_idx: int) -> int:
        return self._push(ExprIte(kind="ite", cond=cond, then_idx=then_idx, else_idx=else_idx))

    def tuple_proj(self, tuple_idx: int, field_index: int) -> int:
        return self._push(ExprTupleProj(kind="tuple_proj", tuple_idx=tuple_idx, field_index=field_index))

    def finite_forall(self, bound_var: str, lo: int, hi: int, body_nodes: list[BodyExprNode], body_root: int) -> int:
        if not self.allow_forall:
            raise TopologicalCycleError("Nested ExprFiniteForAll is forbidden inside finite_forall body_nodes.")
        return self._push(
            ExprFiniteForAll(
                kind="finite_forall",
                bound_var=bound_var,
                lo=lo,
                hi=hi,
                body_nodes=body_nodes,
                body_root=body_root,
            )
        )


def _normalize_port_sorts(
    port_sorts: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl]
    | None,
) -> dict[str, PortSort]:
    if port_sorts is None:
        return {}
    if isinstance(port_sorts, Mapping):
        return {pid: parse_sort(ps) for pid, ps in port_sorts.items()}
    return {pd.port_id: pd.sort for pd in port_sorts}


def _collect_enum_symbols(sort_map: Mapping[str, PortSort]) -> set[str]:
    syms: set[str] = set()
    for ps in sort_map.values():
        if isinstance(ps, EnumSort):
            syms.update(ps.symbols)
        elif isinstance(ps, TupleSort):
            for fs in ps.field_sorts:
                if isinstance(fs.sort, EnumSort):
                    syms.update(fs.sort.symbols)
    return syms


def _try_const_fraction(node: _PNode) -> tuple[Fraction, bool] | None:
    if isinstance(node, _PNumLit):
        return node.value, node.is_real
    if isinstance(node, _PNeg):
        sub = _try_const_fraction(node.arg)
        if sub is None:
            return None
        return -sub[0], sub[1]
    if isinstance(node, _PDiv):
        l = _try_const_fraction(node.left)
        r = _try_const_fraction(node.right)
        if l is None or r is None:
            return None
        if r[0] == 0:
            raise FragmentViolationError("Division by zero in constant expression.")
        return l[0] / r[0], True
    if isinstance(node, _PPow):
        b = _try_const_fraction(node.base)
        if b is None:
            return None
        return b[0] ** node.exp, b[1]
    if isinstance(node, _PBinOp) and node.op in ("add", "sub", "mul"):
        l = _try_const_fraction(node.left)
        r = _try_const_fraction(node.right)
        if l is None or r is None:
            return None
        is_r = l[1] or r[1]
        if node.op == "add":
            return l[0] + r[0], is_r
        if node.op == "sub":
            return l[0] - r[0], is_r
        return l[0] * r[0], is_r
    return None


def parse_expr(
    text: str | ExprDAG,
    *,
    port_sorts: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl]
    | None = None,
) -> ExprDAG:
    """Parse an infix CFS-IR formula string into a postorder ExprDAG (zero eval)."""
    if isinstance(text, ExprDAG):
        return text
    if not isinstance(text, str) or not text.strip():
        raise CFSIRError("Formula string must be non-empty.")

    tokens = _tokenize(text)
    ast_root = _FormulaParser(tokens, text).parse()
    sort_map = _normalize_port_sorts(port_sorts)
    enum_syms = _collect_enum_symbols(sort_map)

    def _infer_num(node: _PNode, bound: frozenset[str]) -> Literal["int", "real"] | None:
        if isinstance(node, _PIdent):
            if node.name in bound:
                return "int"
            ps = sort_map.get(node.name)
            if ps is None:
                return None
            if isinstance(ps, RealSort):
                return "real"
            if isinstance(ps, (IntSort, IntRangeSort, SymbolicParamSort)):
                return "int"
            return None
        if isinstance(node, _PTupleProj) and isinstance(node.base, _PIdent):
            ps = sort_map.get(node.base.name)
            if isinstance(ps, TupleSort) and 0 <= node.field_idx < len(ps.field_sorts):
                fs = ps.field_sorts[node.field_idx].sort
                if isinstance(fs, RealSort):
                    return "real"
                if isinstance(fs, (IntSort, IntRangeSort, SymbolicParamSort)):
                    return "int"
            return None
        if isinstance(node, _PNumLit):
            return "real" if node.is_real else None
        if isinstance(node, _PDiv):
            return "real"
        if isinstance(node, _PNeg):
            return _infer_num(node.arg, bound)
        if isinstance(node, _PPow):
            return _infer_num(node.base, bound)
        if isinstance(node, _PBinOp):
            if node.op in ("add", "sub", "mul"):
                lk = _infer_num(node.left, bound)
                rk = _infer_num(node.right, bound)
                if lk == "real" or rk == "real":
                    return "real"
                if lk == "int" or rk == "int":
                    return "int"
                return None
            if node.op == "mod":
                return "int"
            return None
        if isinstance(node, _PIte):
            tk = _infer_num(node.then_e, bound)
            ek = _infer_num(node.else_e, bound)
            if tk == "real" or ek == "real":
                return "real"
            if tk == "int" or ek == "int":
                return "int"
            return None
        return None

    def _infer_tuple_sort(node: _PNode) -> TupleSort | None:
        if isinstance(node, _PIdent):
            ps = sort_map.get(node.name)
            return ps if isinstance(ps, TupleSort) else None
        if isinstance(node, _PIte):
            return _infer_tuple_sort(node.then_e) or _infer_tuple_sort(node.else_e)
        return None

    def _lower_scalar_ground(node: _PNode, expected_sort: ScalarSortUnion | None) -> ScalarGroundVal:
        if isinstance(node, _PBoolLit):
            return GroundBool(kind="bool", value=node.value)
        if isinstance(node, _PStrLit):
            return GroundEnum(kind="enum", value=node.value)
        if isinstance(node, _PIdent):
            if node.name in enum_syms and node.name not in sort_map:
                return GroundEnum(kind="enum", value=node.name)
            if expected_sort is None or isinstance(expected_sort, EnumSort):
                return GroundEnum(kind="enum", value=node.name)
            raise CFSIRError(f"Non-constant identifier {node.name!r} inside tuple literal.")
        if isinstance(node, _PBitSet):
            return GroundBitSet(kind="finite_set", elements=list(node.elements))
        const_frac = _try_const_fraction(node)
        if const_frac is not None:
            frac, is_real = const_frac
            if isinstance(expected_sort, RealSort) or is_real or frac.denominator != 1:
                return GroundReal(kind="real", num=frac.numerator, den=frac.denominator)
            return GroundInt(kind="int", value=int(frac))
        raise CFSIRError("tuple(...) elements in formula must be ground scalar literals.")

    def _combine_pair_num(
        a: _PNode,
        b: _PNode,
        bound: frozenset[str],
        default: Literal["int", "real"] | None,
    ) -> Literal["int", "real"] | None:
        ak = _infer_num(a, bound)
        bk = _infer_num(b, bound)
        if ak == "real" or bk == "real":
            return "real"
        if ak == "int" or bk == "int":
            return "int"
        return default

    def _lower(
        node: _PNode,
        em: _DagEmitter,
        bound: frozenset[str],
        expected_num: Literal["int", "real"] | None,
        expected_tuple: TupleSort | None = None,
    ) -> int:
        if isinstance(node, _PIdent):
            if node.name not in bound and node.name not in sort_map and node.name in enum_syms:
                return em.enum_const(node.name)
            return em.var(node.name)

        if isinstance(node, _PBoolLit):
            return em.bool_const(node.value)

        if isinstance(node, _PStrLit):
            return em.enum_const(node.value)

        if isinstance(node, _PNumLit):
            if node.is_real or expected_num == "real":
                return em.real_const(node.value.numerator, node.value.denominator)
            return em.int_const(int(node.value))

        if isinstance(node, _PBitSet):
            return em.bitset_const(node.elements)

        if isinstance(node, _PTuple):
            if expected_tuple is not None and len(expected_tuple.field_sorts) != len(node.items):
                raise FragmentViolationError(
                    f"Tuple literal arity {len(node.items)} does not match TupleSort arity {len(expected_tuple.field_sorts)}."
                )
            items: list[ScalarGroundVal] = []
            for idx, item_node in enumerate(node.items):
                fs = expected_tuple.field_sorts[idx].sort if expected_tuple is not None else None
                items.append(_lower_scalar_ground(item_node, fs))
            return em.tuple_const(items)

        if isinstance(node, _PNeg):
            if isinstance(node.arg, _PNumLit):
                neg_frac = -node.arg.value
                if node.arg.is_real or expected_num == "real":
                    return em.real_const(neg_frac.numerator, neg_frac.denominator)
                return em.int_const(int(neg_frac))
            arg_idx = _lower(node.arg, em, bound, expected_num)
            return em.unop("neg", arg_idx)

        if isinstance(node, _PUnOp):
            arg_idx = _lower(node.arg, em, bound, None)
            return em.unop(node.op, arg_idx)

        if isinstance(node, _PDiv):
            r_const = _try_const_fraction(node.right)
            if r_const is None:
                raise FragmentViolationError(
                    "Division '/' in CFS-IR requires a non-zero numeric constant divisor "
                    "(use '%' for integer modulo or multiplicative form 'a == b * c')."
                )
            if r_const[0] == 0:
                raise FragmentViolationError("Division by zero in formula.")
            l_const = _try_const_fraction(node.left)
            if l_const is not None:
                q = l_const[0] / r_const[0]
                return em.real_const(q.numerator, q.denominator)
            l_idx = _lower(node.left, em, bound, "real")
            inv = Fraction(1, 1) / r_const[0]
            inv_idx = em.real_const(inv.numerator, inv.denominator)
            return em.binop("mul", l_idx, inv_idx)

        if isinstance(node, _PPow):
            k = expected_num or _infer_num(node.base, bound)
            eff_k: Literal["int", "real"] = k or "int"
            b_idx = _lower(node.base, em, bound, eff_k)
            if node.exp == 0:
                one_idx = em.real_const(1, 1) if k == "real" else em.int_const(1)
                return em.ite(em.binop("eq", b_idx, b_idx), one_idx, one_idx)
            if node.exp == 1:
                return b_idx
            acc = b_idx
            for _ in range(node.exp - 1):
                acc = em.binop("mul", acc, b_idx)
            return acc

        if isinstance(node, _PTupleProj):
            base_idx = _lower(node.base, em, bound, None)
            return em.tuple_proj(base_idx, node.field_idx)

        if isinstance(node, _PBinOp):
            op = node.op
            if op in ("add", "sub", "mul"):
                k = expected_num or _combine_pair_num(node.left, node.right, bound, "int")
                l_idx = _lower(node.left, em, bound, k)
                r_idx = _lower(node.right, em, bound, k)
                return em.binop(op, l_idx, r_idx)
            if op == "mod":
                l_idx = _lower(node.left, em, bound, "int")
                r_idx = _lower(node.right, em, bound, "int")
                return em.binop(op, l_idx, r_idx)
            if op in ("eq", "neq"):
                tup = expected_tuple or _infer_tuple_sort(node.left) or _infer_tuple_sort(node.right)
                k = _combine_pair_num(node.left, node.right, bound, "int")
                l_idx = _lower(node.left, em, bound, k, tup)
                r_idx = _lower(node.right, em, bound, k, tup)
                return em.binop(op, l_idx, r_idx)
            if op in ("lt", "le", "gt", "ge"):
                k = _combine_pair_num(node.left, node.right, bound, "int")
                l_idx = _lower(node.left, em, bound, k)
                r_idx = _lower(node.right, em, bound, k)
                return em.binop(op, l_idx, r_idx)
            if op == "in_set":
                l_idx = _lower(node.left, em, bound, "int")
                r_idx = _lower(node.right, em, bound, None)
                return em.binop(op, l_idx, r_idx)
            # boolean or bv binary ops
            l_idx = _lower(node.left, em, bound, None)
            r_idx = _lower(node.right, em, bound, None)
            return em.binop(op, l_idx, r_idx)

        if isinstance(node, _PChainCmp):
            chain_num: Literal["int", "real"] | None = None
            for opnd in node.operands:
                ok = _infer_num(opnd, bound)
                if ok == "real":
                    chain_num = "real"
                    break
                if ok == "int":
                    chain_num = "int"
            eff_chain_num: Literal["int", "real"] = chain_num or "int"
            opnd_idxs = [_lower(opnd, em, bound, eff_chain_num) for opnd in node.operands]
            cmp_idxs = [
                em.binop(op, opnd_idxs[i], opnd_idxs[i + 1])
                for i, op in enumerate(node.ops)
            ]
            return em.and_many(cmp_idxs)

        if isinstance(node, _PIte):
            c_idx = _lower(node.cond, em, bound, None)
            tup = expected_tuple or _infer_tuple_sort(node.then_e) or _infer_tuple_sort(node.else_e)
            k = expected_num or _combine_pair_num(node.then_e, node.else_e, bound, None)
            t_idx = _lower(node.then_e, em, bound, k, tup)
            e_idx = _lower(node.else_e, em, bound, k, tup)
            return em.ite(c_idx, t_idx, e_idx)

        assert isinstance(node, _PForAll)
        sub_em = _DagEmitter(allow_forall=False)
        sub_root = _lower(node.body, sub_em, bound | {node.bound_var}, None)
        body_nodes: list[BodyExprNode] = list(sub_em.nodes)
        return em.finite_forall(node.bound_var, node.lo, node.hi, body_nodes, sub_root)

    root_em = _DagEmitter(allow_forall=True)
    root_idx = _lower(ast_root, root_em, frozenset(), None)
    flat_nodes: list[FlatExprNode] = list(root_em.nodes)
    return ExprDAG(nodes=flat_nodes, root_idx=root_idx)


# ---------------------------------------------------------------------------
# 3. Compact Organization & Verification Spec Loaders
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CompactVerificationSpec:
    """Normalized CFS-IR bundle loaded from canonical or compact JSON specs."""

    target_org: OrganizationIR
    question: QuestionIR
    candidate: CandidateAccountIR
    indices: DeclaredIndices
    ledger: ScopeAndNormalLedger | None
    new_ledger_entry: ScopeLedgerEntry | None
    identifiability: list[dict[str, Any]] | None
    dual_metamorphic: dict[str, Any] | None
    builder_notices: tuple[str, ...] = ()


def _is_finite_port_sort(ps: PortSort) -> bool:
    if isinstance(ps, (BoolSort, EnumSort, IntRangeSort, FiniteSetSort, SymbolicParamSort)):
        return True
    if isinstance(ps, TupleSort):
        return all(_is_finite_port_sort(fs.sort) for fs in ps.field_sorts)
    return False


def _expr_has_real_const(expr: ExprDAG) -> bool:
    def _scan(nodes: Sequence[Any]) -> bool:
        for nd in nodes:
            if isinstance(nd, ExprConst):
                gv = nd.val
                if isinstance(gv, GroundReal):
                    return True
                if isinstance(gv, GroundTuple) and any(isinstance(it, GroundReal) for it in gv.items):
                    return True
            elif isinstance(nd, ExprFiniteForAll):
                if _scan(nd.body_nodes):
                    return True
        return False

    return _scan(expr.nodes)


def wrap_expr_rel_spec(
    expr: ExprDAG | str,
    port_sorts: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl]
    | None = None,
) -> SMTRel | SymFiniteRel:
    """Wrap an ExprDAG or formula string into SMTRel or SymFiniteRel (for bounded nonlinear ints)."""
    from fable_harness.ir.builders import infer_smt_fragment, smt_rel, sym_finite_rel

    sort_map = _normalize_port_sorts(port_sorts)
    dag = parse_expr(expr, port_sorts=sort_map)
    frag = infer_smt_fragment(dag, port_sorts=sort_map)
    if frag == "QF_NRA" and not _expr_has_real_const(dag):
        free = dag.free_vars()
        relevant = free if free else set(sort_map.keys())
        if relevant and all(pid in sort_map and _is_finite_port_sort(sort_map[pid]) for pid in relevant):
            return sym_finite_rel(dag)
    return smt_rel(dag, fragment=frag, port_sorts=sort_map)


def _coerce_knob_values(raw: Any, port_sort: PortSort, port_id: str) -> list[GroundVal]:
    if isinstance(raw, Sequence) and not isinstance(raw, (str, bytes)):
        if isinstance(port_sort, FiniteSetSort) and raw and all(
            isinstance(el, int) and not isinstance(el, bool) for el in raw
        ):
            return [coerce_ground_val_for_sort(list(raw), port_sort, port_id=port_id)]
        if (
            isinstance(port_sort, TupleSort)
            and len(raw) == len(port_sort.field_sorts)
            and not any(isinstance(el, (list, tuple)) for el in raw)
        ):
            # If scalars match fields and aren't a list of tuples, wrap single tuple OR validate.
            try:
                return [coerce_ground_val_for_sort(raw, port_sort, port_id=port_id)]
            except CFSIRError:
                pass
        return [coerce_ground_val_for_sort(item, port_sort, port_id=port_id) for item in raw]
    return [coerce_ground_val_for_sort(raw, port_sort, port_id=port_id)]


def _parse_relation_spec_item(
    spec: Any,
    sort_map: Mapping[str, PortSort],
) -> RelationSpec | ExprDAG:
    from fable_harness.ir.builders import ext_rel, full_rel, smt_rel, sym_finite_rel, unstated_rel

    if isinstance(spec, (ExtRel, SymFiniteRel, SMTRel, FullRel, UnstatedRel)):
        return spec  # type: ignore[return-value]
    if isinstance(spec, ExprDAG):
        return wrap_expr_rel_spec(spec, sort_map)
    if isinstance(spec, str):
        s = spec.strip()
        low = s.lower()
        if low == "full_rel":
            return full_rel()
        if low == "unstated" or low == "unstated_rel":
            return unstated_rel()
        if low.startswith("unstated:"):
            reason = s.split(":", 1)[1].strip() or "pending formalisation"
            return unstated_rel(reason)
        return wrap_expr_rel_spec(s, sort_map)
    if isinstance(spec, Mapping):
        if "kind" not in spec and "rows" in spec:
            return ext_rel(spec["rows"])
        if spec.get("kind") == "smt_rel" and isinstance(spec.get("expr"), str):
            dag = parse_expr(spec["expr"], port_sorts=sort_map)
            frag = spec.get("fragment")
            return smt_rel(dag, fragment=frag, port_sorts=sort_map)
        if spec.get("kind") == "sym_finite_rel" and isinstance(spec.get("expr"), str):
            dag = parse_expr(spec["expr"], port_sorts=sort_map)
            return sym_finite_rel(dag)
        return _REL_SPEC_ADAPTER.validate_python(dict(spec))
    raise CFSIRError(f"Unsupported relation spec {spec!r}.")


_ALLOWED_ORG_KEYS: frozenset[str] = frozenset(
    {
        "org_id",
        "ports",
        "components",
        "boundaries",
        "identity_edit",
        "edits",
        "knobs",
        "compose_table",
        "relations",
        "auto_fill_baseline_full_rel",
        "assigns",
    }
)
_ALLOWED_QUESTION_KEYS: frozenset[str] = frozenset(
    {
        "question_id",
        "org_handle",
        "baseline_boundary",
        "contract_pairs",
        "scope_exclusions",
        "auto_exclude_other_edits",
        "auto_exclusion_rationale",
        "query",
        "obligations_O",
        "contract_provenance",
        "inferred_respect",
        "cfs_semantics_mode",
    }
)
_ALLOWED_CANDIDATE_KEYS: frozenset[str] = frozenset(
    {
        "candidate_id",
        "question_handle",
        "model_org",
        "transport",
        "active_gamma",
        "queried_e_ports",
        "subnetwork_background",
        "assembly_background",
        "boundary_ans_ports_e",
        "author_boundary_tag",
        "cfs_semantics_mode",
        "restatement_judgment",
    }
)
_ALLOWED_TRANSPORT_KEYS: frozenset[str] = frozenset(
    {
        "transport_id",
        "src_org_id",
        "dst_org_id",
        "tau",
        "sigma",
        "lam",
        "pi",
        "glossary",
        "port_glossary",
        "comp_glossary",
        "edit_glossary",
        "boundary_glossary",
        "direction",
    }
)
_ALLOWED_LEDGER_KEYS: frozenset[str] = frozenset({"prior_entries", "new_entry"})
ALLOWED_COMPACT_SPEC_KEYS: frozenset[str] = frozenset(
    {
        "target_org",
        "question",
        "candidate",
        "indices",
        "ledger",
        "identifiability",
        "dual_metamorphic",
    }
)


def _validate_allowed_keys(
    mapping: Mapping[str, Any],
    allowed: frozenset[str],
    *,
    context: str,
) -> None:
    unknown = sorted(set(mapping.keys()) - allowed)
    if unknown:
        raise CFSIRError(
            f"Unknown key(s) {unknown} in {context}.",
            details={"context": context, "unknown_keys": unknown},
        )


def _require_bool(val: Any, *, field_name: str) -> bool:
    if not isinstance(val, bool):
        raise CFSIRError(
            f"Expected boolean for {field_name!r}, got {type(val).__name__} ({val!r}).",
            details={"field": field_name, "value": repr(val)},
        )
    return val


def validate_question_against_org(question: QuestionIR, target_org: OrganizationIR) -> None:
    """Validate QuestionIR scope_exclusions and query ports/components against target_org."""
    admitted_edits = {ed.edit_id for ed in target_org.edits}
    c_edits = {a for a, _ in question.contract_pairs}
    for se in question.scope_exclusions:
        if se.edit_id not in admitted_edits:
            raise CFSIRError(
                f"ScopeExclusion references unknown edit_id {se.edit_id!r} in organization {target_org.org_id!r}.",
                edit_id=se.edit_id,
            )
        if se.edit_id in c_edits:
            raise CFSIRError(
                f"Edit {se.edit_id!r} cannot be both in contract_pairs and in scope_exclusions.",
                edit_id=se.edit_id,
            )

    port_ids = {p.port_id for p in target_org.ports}
    comp_ids = {c.comp_id for c in target_org.components}
    q = question.query
    referenced_ports: list[str] = []
    referenced_comps: list[str] = []
    if isinstance(q, QProd):
        referenced_ports.extend(q.target_ports)
        if q.partition_map is not None:
            for row_idx, (vals, _lbl) in enumerate(q.partition_map):
                if len(vals) != len(q.target_ports):
                    raise CFSIRError(
                        f"partition_map row {row_idx} has arity {len(vals)}, expected {len(q.target_ports)}.",
                        details={"row_idx": row_idx},
                    )
    elif isinstance(q, QId):
        referenced_ports.extend(q.obs_ports)
        referenced_ports.extend(sorted(q.feature_expr.free_vars()))
        if q.obs_value is not None and len(q.obs_value) != len(q.obs_ports):
            raise CFSIRError(
                f"QId obs_value length ({len(q.obs_value)}) does not match obs_ports ({len(q.obs_ports)})."
            )
    elif isinstance(q, QObs):
        referenced_ports.extend(sorted(q.start_pred.free_vars()))
        referenced_ports.extend(sorted(q.goal_pred.free_vars()))
        if q.invariant_expr is not None:
            referenced_ports.extend(sorted(q.invariant_expr.free_vars()))
        referenced_comps.append(q.step_comp)
    elif isinstance(q, QRule):
        referenced_ports.extend(q.state_ports)
        referenced_ports.extend(q.status_ports)
        referenced_comps.append(q.rule_comp)
        if q.query_state is not None and len(q.query_state) != len(q.state_ports):
            raise CFSIRError(
                f"QRule query_state length ({len(q.query_state)}) does not match state_ports ({len(q.state_ports)})."
            )
    elif isinstance(q, QPurposeAR):
        referenced_ports.extend([*q.effect_ports, q.action_port, q.context_port])
        referenced_ports.extend(sorted(q.goal_pred.free_vars()))
    elif isinstance(q, QConsistent):
        referenced_comps.extend(q.axiom_comps)
    elif isinstance(q, QAttribute):
        referenced_ports.extend(q.outcome_ports)
        referenced_comps.extend(q.candidate_comps)

    for pid in referenced_ports:
        if pid not in port_ids:
            raise FootprintViolationError(
                f"Question {question.question_id!r} references unknown port {pid!r} "
                f"in organization {target_org.org_id!r}.",
                port_id=pid,
            )
    for cid in referenced_comps:
        if cid not in comp_ids:
            raise CFSIRError(
                f"Question {question.question_id!r} references unknown component {cid!r} "
                f"in organization {target_org.org_id!r}.",
                comp_id=cid,
            )


def load_compact_organization(data: OrganizationIR | Mapping[str, Any]) -> OrganizationIR:
    """Build OrganizationIR from a full OrganizationIR, canonical dict, or compact shorthand dict."""
    if isinstance(data, OrganizationIR):
        return data
    if not isinstance(data, Mapping):
        raise CFSIRError(f"Expected OrganizationIR or mapping, got {type(data).__name__}.")
    _validate_allowed_keys(data, _ALLOWED_ORG_KEYS, context="organization")

    from fable_harness.ir.builders import (
        comp_delete_edit_decl,
        full_rel,
        identity_edit_decl,
        make_organization,
        make_port_set_knob,
        noop_edit_decl,
        port_set_edit_decl,
        rel_replace_edit_decl,
        reporting_edit_decl,
    )

    if (
        isinstance(data.get("ports"), list)
        and isinstance(data.get("components"), list)
        and isinstance(data.get("relations"), list)
        and isinstance(data.get("edits"), list)
        and "knobs" not in data
        and all(isinstance(p, Mapping) and "port_id" in p and not isinstance(p.get("sort"), str) for p in data["ports"])
        and all(isinstance(c, Mapping) and "comp_id" in c for c in data["components"])
        and all(
            isinstance(r, Mapping)
            and not isinstance(r.get("spec"), str)
            and not (isinstance(r.get("spec"), Mapping) and isinstance(r["spec"].get("expr"), str))
            for r in data["relations"]
        )
    ):
        # Also normalize edits if string or compact, else direct model_validate works cleanly.
        if all(isinstance(e, Mapping) and "edit_tag" in e for e in data["edits"]):
            return OrganizationIR.model_validate(dict(data))

    raw_ports = data.get("ports")
    if raw_ports is None:
        raise CFSIRError("Organization spec missing 'ports'.")
    port_list: list[PortDecl] = []
    if isinstance(raw_ports, Mapping):
        for pid, ps in raw_ports.items():
            port_list.append(PortDecl(port_id=str(pid), sort=parse_sort(ps)))
    else:
        for item in raw_ports:
            if isinstance(item, PortDecl):
                port_list.append(item)
            elif isinstance(item, Mapping):
                port_list.append(
                    PortDecl(port_id=str(item["port_id"]), sort=parse_sort(item["sort"]))
                )
            else:
                if not isinstance(item, Sequence) or isinstance(item, (str, bytes)) or len(item) != 2:
                    raise CFSIRError(f"Invalid port entry {item!r}; expected (port_id, sort).")
                port_list.append(PortDecl(port_id=str(item[0]), sort=parse_sort(item[1])))
    sort_map = {p.port_id: p.sort for p in port_list}

    if "boundaries" in data and data["boundaries"] is not None:
        raw_bnds = data["boundaries"]
        if not isinstance(raw_bnds, Sequence) or isinstance(raw_bnds, (str, bytes)):
            raise CFSIRError(f"Organization spec 'boundaries' must be a list of strings, got {raw_bnds!r}.")
        bnd_list = list(raw_bnds)
    else:
        bnd_list = ["b0"]
    if not bnd_list:
        raise CFSIRError("Organization spec 'boundaries' must be non-empty.")
    default_bnd = bnd_list[0]
    id_edit = str(_present_nonempty(data, "identity_edit", "id", "organization"))

    edit_list: list[EditDecl] = []
    extra_rels: list[RelationEntry] = []
    knob_comps: dict[str, CompDecl] = {}

    raw_edits_input = data.get("edits")
    if raw_edits_input is None:
        edits_iter: list[Any] = []
    elif isinstance(raw_edits_input, Mapping):
        edits_iter = []
        for raw_eid_k, raw_ed_v in raw_edits_input.items():
            eid_s = str(raw_eid_k)
            if isinstance(raw_ed_v, EditDecl):
                if raw_ed_v.edit_id != eid_s:
                    raise CFSIRError(
                        f"Edit mapping key {eid_s!r} disagrees with EditDecl.edit_id {raw_ed_v.edit_id!r}.",
                        edit_id=eid_s,
                    )
                edits_iter.append(raw_ed_v)
            elif isinstance(raw_ed_v, Mapping):
                ed_map = dict(raw_ed_v)
                if "edit_tag" not in ed_map and "edit_id" not in ed_map:
                    ed_map["edit_id"] = eid_s
                edits_iter.append(ed_map)
            elif isinstance(raw_ed_v, Sequence) and not isinstance(raw_ed_v, (str, bytes, bytearray)):
                if not all(isinstance(c, str) for c in raw_ed_v):
                    raise CFSIRError(
                        f"edits[{eid_s!r}] target component list must contain only strings, got {raw_ed_v!r}.",
                        edit_id=eid_s,
                    )
                edits_iter.append({"edit_id": eid_s, "kind": "rel_replace", "repl": list(raw_ed_v)})
            else:
                raise CFSIRError(f"Unsupported edit mapping value {raw_ed_v!r} for {eid_s!r}.", edit_id=eid_s)
    elif isinstance(raw_edits_input, Sequence) and not isinstance(raw_edits_input, (str, bytes, bytearray)):
        edits_iter = list(raw_edits_input)
    else:
        raise CFSIRError(
            f"Organization spec 'edits' must be a sequence or mapping, got {type(raw_edits_input).__name__}."
        )

    for raw_ed in edits_iter:
        if isinstance(raw_ed, EditDecl):
            edit_list.append(raw_ed)
        elif isinstance(raw_ed, str):
            edit_list.append(identity_edit_decl(raw_ed) if raw_ed == id_edit else noop_edit_decl(raw_ed))
        elif (
            isinstance(raw_ed, Sequence)
            and not isinstance(raw_ed, (str, bytes, bytearray, Mapping))
        ):
            if len(raw_ed) != 2 or not isinstance(raw_ed[0], str):
                raise CFSIRError(
                    f"Tuple edit shorthand must be (edit_id, repl_comps), got {raw_ed!r}."
                )
            repl_seq = raw_ed[1]
            if (
                not isinstance(repl_seq, Sequence)
                or isinstance(repl_seq, (str, bytes, bytearray))
                or not all(isinstance(c, str) for c in repl_seq)
            ):
                raise CFSIRError(
                    f"Tuple edit repl for {raw_ed[0]!r} must be a sequence of component ID strings, got {repl_seq!r}."
                )
            edit_list.append(rel_replace_edit_decl(raw_ed[0], list(repl_seq)))
        elif isinstance(raw_ed, Mapping):
            if "edit_tag" in raw_ed:
                edit_list.append(EditDecl.model_validate(dict(raw_ed)))
                continue
            eid = str(raw_ed["edit_id"])
            ekind = str(raw_ed.get("kind") or ("identity" if eid == id_edit else "no_op"))
            if ekind == "identity":
                edit_list.append(identity_edit_decl(eid))
            elif ekind == "no_op":
                edit_list.append(noop_edit_decl(eid))
            elif ekind == "rel_replace":
                edit_list.append(rel_replace_edit_decl(eid, list(raw_ed["repl"])))
            elif ekind == "comp_delete":
                dels = list(raw_ed.get("deleted_comp_ids") or raw_ed["repl"])
                edit_list.append(comp_delete_edit_decl(eid, dels))
            elif ekind == "reporting_edit":
                edit_list.append(
                    reporting_edit_decl(
                        eid,
                        list(raw_ed.get("repl") or [raw_ed["reporting_comp_id"]]),
                        reported_port_id=str(raw_ed["reported_port_id"]),
                        source_port_id=str(raw_ed["source_port_id"]),
                        reporting_comp_id=raw_ed.get("reporting_comp_id"),
                    )
                )
            elif ekind == "port_set":
                cid = str(raw_ed["comp_id"])
                pid = str(raw_ed["port_id"])
                if pid not in sort_map:
                    raise CFSIRError(f"port_set edit {eid!r} references unknown port {pid!r}.", port_id=pid)
                psort = sort_map[pid]
                raw_vals = raw_ed.get("values") if "values" in raw_ed else raw_ed["target_values"]
                tvals = _coerce_knob_values(raw_vals, psort, pid)
                ebnds = list(raw_ed.get("boundaries") or bnd_list)
                frag: Any = "QF_LRA" if isinstance(psort, RealSort) else None
                ed_obj, ps_rels = port_set_edit_decl(
                    eid, cid, pid, tvals, boundaries=ebnds, smt_fragment=frag
                )
                edit_list.append(ed_obj)
                extra_rels.extend(ps_rels)
            else:
                raise CFSIRError(f"Unsupported edit kind {ekind!r} in {eid!r}.")
        else:
            raise CFSIRError(f"Unsupported edit specification {raw_ed!r}.")

    knob_baselines: dict[tuple[str, str], tuple[int, bool, RelationEntry]] = {}

    def _record_knob_comp(comp_id: str, port_id: str) -> None:
        if comp_id not in knob_comps:
            knob_comps[comp_id] = CompDecl(comp_id=comp_id, footprint=[port_id])
        elif port_id not in knob_comps[comp_id].footprint:
            knob_comps[comp_id] = CompDecl(
                comp_id=comp_id,
                footprint=[*knob_comps[comp_id].footprint, port_id],
            )

    def _emit_knob_rels(rels: Sequence[RelationEntry], *, explicit_baseline: bool) -> None:
        for rel in rels:
            if rel.edit_id != id_edit:
                extra_rels.append(rel)
                continue
            key = (rel.comp_id, rel.boundary_id)
            prev = knob_baselines.get(key)
            if prev is None:
                knob_baselines[key] = (len(extra_rels), explicit_baseline, rel)
                extra_rels.append(rel)
            else:
                prev_idx, prev_explicit, prev_rel = prev
                if not explicit_baseline:
                    continue
                if not prev_explicit:
                    extra_rels[prev_idx] = rel
                    knob_baselines[key] = (prev_idx, True, rel)
                elif rel.spec != prev_rel.spec:
                    raise CFSIRError(
                        f"Conflicting baseline values for knob component {rel.comp_id!r} at boundary {rel.boundary_id!r}.",
                        comp_id=rel.comp_id,
                    )

    for raw_knob in data.get("knobs") or ():
        if isinstance(raw_knob, Mapping):
            cid = str(raw_knob["comp_id"])
            pid = str(raw_knob["port_id"])
            if pid not in sort_map:
                raise CFSIRError(f"Knob {cid!r} references unknown port {pid!r}.", comp_id=cid, port_id=pid)
            psort = sort_map[pid]
            kbnds = list(raw_knob.get("boundaries") or bnd_list)
            frag_k: Any = "QF_LRA" if isinstance(psort, RealSort) else None
            bvals = (
                _coerce_knob_values(raw_knob["baseline"], psort, pid)
                if raw_knob.get("baseline") is not None
                else None
            )
            if "edits" in raw_knob and isinstance(raw_knob["edits"], Mapping):
                edit_items = list(raw_knob["edits"].items())
            elif "edit_id" in raw_knob:
                v_raw = raw_knob.get("values") if "values" in raw_knob else raw_knob.get("target_values")
                edit_items = [(str(raw_knob["edit_id"]), v_raw)]
            else:
                edit_items = []

            if edit_items:
                first_eid, first_vals_raw = edit_items[0]
                first_vals = _coerce_knob_values(first_vals_raw, psort, pid)
                _kcomp, first_ed, first_rels = make_port_set_knob(
                    cid,
                    pid,
                    str(first_eid),
                    first_vals,
                    boundaries=kbnds,
                    baseline_values=bvals,
                    identity_edit=id_edit,
                    smt_fragment=frag_k,
                )
                _record_knob_comp(cid, pid)
                edit_list.append(first_ed)
                _emit_knob_rels(first_rels, explicit_baseline=bvals is not None)
                for extra_eid, extra_vals_raw in edit_items[1:]:
                    extra_vals = _coerce_knob_values(extra_vals_raw, psort, pid)
                    extra_ed, extra_krels = port_set_edit_decl(
                        str(extra_eid), cid, pid, extra_vals, boundaries=kbnds, smt_fragment=frag_k
                    )
                    edit_list.append(extra_ed)
                    _emit_knob_rels(extra_krels, explicit_baseline=False)
            else:
                _record_knob_comp(cid, pid)
                if bvals is not None:
                    base_spec = _parse_relation_spec_item({"rows": [[bv] for bv in bvals]}, sort_map)
                else:
                    base_spec = full_rel()
                _emit_knob_rels(
                    [
                        RelationEntry(comp_id=cid, edit_id=id_edit, boundary_id=b, spec=base_spec)  # type: ignore[arg-type]
                        for b in kbnds
                    ],
                    explicit_baseline=bvals is not None,
                )
        elif isinstance(raw_knob, (list, tuple)) and len(raw_knob) in (4, 5):
            cid, pid, eid, tvals_raw = raw_knob[0], raw_knob[1], raw_knob[2], raw_knob[3]
            bvals_raw = raw_knob[4] if len(raw_knob) == 5 else None
            if pid not in sort_map:
                raise CFSIRError(f"Knob {cid!r} references unknown port {pid!r}.", comp_id=str(cid), port_id=str(pid))
            psort = sort_map[pid]
            frag_k = "QF_LRA" if isinstance(psort, RealSort) else None
            tvals = _coerce_knob_values(tvals_raw, psort, pid)
            bvals = _coerce_knob_values(bvals_raw, psort, pid) if bvals_raw is not None else None
            _kcomp, ked, krels = make_port_set_knob(
                str(cid),
                str(pid),
                str(eid),
                tvals,
                boundaries=bnd_list,
                baseline_values=bvals,
                identity_edit=id_edit,
                smt_fragment=frag_k,
            )
            _record_knob_comp(str(cid), str(pid))
            edit_list.append(ked)
            _emit_knob_rels(krels, explicit_baseline=bvals is not None)
        else:
            raise CFSIRError(f"Unsupported knob specification {raw_knob!r}.")

    rel_entries: list[RelationEntry] = list(extra_rels)
    raw_rels = data.get("relations") or ()
    if isinstance(raw_rels, Mapping):
        for raw_key, raw_spec in raw_rels.items():
            parts = str(raw_key).split("@")
            if len(parts) == 1:
                cid, eid, bid = parts[0], id_edit, default_bnd
            elif len(parts) == 2:
                cid, eid, bid = parts[0], parts[1], default_bnd
            elif len(parts) == 3:
                cid, eid, bid = parts[0], parts[1], parts[2]
            else:
                raise CFSIRError(f"Invalid relation key {raw_key!r}; expected comp[@edit[@boundary]].")
            parsed_spec = _parse_relation_spec_item(raw_spec, sort_map)
            if isinstance(parsed_spec, ExprDAG):
                parsed_spec = wrap_expr_rel_spec(parsed_spec, sort_map)
            rel_entries.append(RelationEntry(comp_id=cid, edit_id=eid, boundary_id=bid, spec=parsed_spec))
    else:
        for item in raw_rels:
            if isinstance(item, RelationEntry):
                rel_entries.append(item)
            elif isinstance(item, Mapping):
                parsed_spec = _parse_relation_spec_item(item["spec"], sort_map)
                if isinstance(parsed_spec, ExprDAG):
                    parsed_spec = wrap_expr_rel_spec(parsed_spec, sort_map)
                rel_entries.append(
                    RelationEntry(
                        comp_id=str(item["comp_id"]),
                        edit_id=str(item.get("edit_id", id_edit)),
                        boundary_id=str(item.get("boundary_id", default_bnd)),
                        spec=parsed_spec,
                    )
                )
            elif len(item) == 2:
                cid, raw_spec = item
                parsed_spec = _parse_relation_spec_item(raw_spec, sort_map)
                if isinstance(parsed_spec, ExprDAG):
                    parsed_spec = wrap_expr_rel_spec(parsed_spec, sort_map)
                rel_entries.append(RelationEntry(comp_id=str(cid), edit_id=id_edit, boundary_id=default_bnd, spec=parsed_spec))
            elif len(item) == 3:
                cid, eid, raw_spec = item
                parsed_spec = _parse_relation_spec_item(raw_spec, sort_map)
                if isinstance(parsed_spec, ExprDAG):
                    parsed_spec = wrap_expr_rel_spec(parsed_spec, sort_map)
                rel_entries.append(RelationEntry(comp_id=str(cid), edit_id=str(eid), boundary_id=default_bnd, spec=parsed_spec))
            elif len(item) == 4:
                cid, eid, bid, raw_spec = item
                parsed_spec = _parse_relation_spec_item(raw_spec, sort_map)
                if isinstance(parsed_spec, ExprDAG):
                    parsed_spec = wrap_expr_rel_spec(parsed_spec, sort_map)
                rel_entries.append(RelationEntry(comp_id=str(cid), edit_id=str(eid), boundary_id=str(bid), spec=parsed_spec))
            else:
                raise CFSIRError(f"Unsupported relation entry {item!r}.")

    # Build components list + infer footprints for any undeclared components.
    comp_dict: dict[str, CompDecl] = {}
    raw_comps = data.get("components")
    if isinstance(raw_comps, Mapping):
        for cid, fp in raw_comps.items():
            comp_dict[str(cid)] = CompDecl(comp_id=str(cid), footprint=list(fp))
    elif raw_comps is not None:
        for item in raw_comps:
            if isinstance(item, CompDecl):
                c_obj = item
            elif isinstance(item, Mapping):
                c_obj = CompDecl(
                    comp_id=str(item["comp_id"]),
                    footprint=list(item["footprint"]),
                    assigns=list(item.get("assigns", [])),
                )
            else:
                if not isinstance(item, Sequence) or isinstance(item, (str, bytes)) or len(item) != 2:
                    raise CFSIRError(f"Invalid component entry {item!r}; expected (comp_id, footprint).")
                c_obj = CompDecl(comp_id=str(item[0]), footprint=list(item[1]))
            if c_obj.comp_id in comp_dict:
                raise CFSIRError(
                    f"Duplicate component declaration {c_obj.comp_id!r}.",
                    comp_id=c_obj.comp_id,
                )
            comp_dict[c_obj.comp_id] = c_obj

    for cid, kc in knob_comps.items():
        comp_dict.setdefault(cid, kc)

    port_order_idx = {p.port_id: idx for idx, p in enumerate(port_list)}
    rels_by_comp: dict[str, list[RelationEntry]] = {}
    for re_entry in rel_entries:
        rels_by_comp.setdefault(re_entry.comp_id, []).append(re_entry)

    for cid, c_rels in rels_by_comp.items():
        if cid in comp_dict:
            continue
        used_vars: set[str] = set()
        for re_entry in c_rels:
            if isinstance(re_entry.spec, (SMTRel, SymFiniteRel)):
                used_vars.update(re_entry.spec.expr.free_vars())
        if not used_vars:
            raise CFSIRError(
                f"Cannot infer footprint for component {cid!r} without symbolic SMTRel/SymFiniteRel; "
                "declare its footprint in 'components'.",
                comp_id=cid,
            )
        ordered_fp = sorted(used_vars, key=lambda pid: (port_order_idx.get(pid, 10**9), pid))
        comp_dict[cid] = CompDecl(comp_id=cid, footprint=ordered_fp)

    if not comp_dict:
        raise CFSIRError("Organization spec must define at least one component.")

    assigns_raw = data.get("assigns")
    if assigns_raw is not None:
        if not isinstance(assigns_raw, Mapping):
            raise CFSIRError("'assigns' must map each assigned port to the component that assigns it.")
        by_comp: dict[str, list[str]] = {}
        for pid, cid in assigns_raw.items():
            if str(cid) not in comp_dict:
                raise CFSIRError(
                    f"'assigns' names unknown component {cid!r} for port {pid!r}.",
                    port_id=str(pid),
                )
            by_comp.setdefault(str(cid), []).append(str(pid))
        for cid, ports in by_comp.items():
            old_c = comp_dict[cid]
            comp_dict[cid] = CompDecl(
                comp_id=old_c.comp_id, footprint=list(old_c.footprint), assigns=[*old_c.assigns, *ports]
            )

    auto_fill_raw = data.get("auto_fill_baseline_full_rel", True)
    auto_fill = _require_bool(auto_fill_raw, field_name="auto_fill_baseline_full_rel")

    compose_raw = data.get("compose_table") or ()
    return make_organization(
        str(_present_nonempty(data, "org_id", "org_compact", "organization")),
        ports=port_list,
        components=list(comp_dict.values()),
        relations=rel_entries,
        boundaries=bnd_list,
        identity_edit=id_edit,
        edits=edit_list,
        compose_table=compose_raw,
        auto_fill_baseline_full_rel=auto_fill,
    )


_ALLOWED_QPROD_KEYS: frozenset[str] = frozenset({"kind", "target_ports", "partition_map"})
_ALLOWED_QID_KEYS: frozenset[str] = frozenset(
    {"kind", "obs_ports", "feature", "feature_expr", "obs_value", "obs_values", "mode"}
)
_ALLOWED_QOBS_KEYS: frozenset[str] = frozenset(
    {"kind", "start_pred", "goal_pred", "step_comp", "invariant_expr"}
)
_ALLOWED_QRULE_KEYS: frozenset[str] = frozenset(
    {"kind", "state_ports", "status_ports", "rule_comp", "query_state"}
)
_ALLOWED_QPURPOSE_KEYS: frozenset[str] = frozenset(
    {
        "kind",
        "effect_ports",
        "action_port",
        "action_val",
        "context_port",
        "context_val",
        "goal_pred",
    }
)
_ALLOWED_QCONSISTENT_KEYS: frozenset[str] = frozenset({"kind", "axiom_comps"})
_ALLOWED_QATTRIBUTE_KEYS: frozenset[str] = frozenset(
    {"kind", "candidate_comps", "outcome_ports"}
)


def _as_str_list(val: Any, *, field_name: str) -> list[str]:
    if isinstance(val, str):
        return [val]
    if isinstance(val, Sequence) and not isinstance(val, (bytes, bytearray, Mapping)):
        out: list[str] = []
        for idx, item in enumerate(val):
            if not isinstance(item, str):
                raise CFSIRError(
                    f"{field_name}[{idx}] must be a string, got {type(item).__name__} ({item!r})."
                )
            out.append(item)
        return out
    raise CFSIRError(
        f"{field_name} must be a string or sequence of strings, got {type(val).__name__}."
    )


def resolve_port_sort_map(
    port_sorts: Mapping[str, Any] | Sequence[Any] | OrganizationIR | None,
) -> dict[str, PortSort]:
    """Normalize dict/sequence/OrganizationIR port sort declarations into {port_id: PortSort}."""
    if port_sorts is None:
        return {}
    if isinstance(port_sorts, OrganizationIR):
        return {p.port_id: p.sort for p in port_sorts.ports}
    if isinstance(port_sorts, Mapping):
        return {str(pid): parse_sort(ps) for pid, ps in port_sorts.items()}
    if isinstance(port_sorts, Sequence) and not isinstance(port_sorts, (str, bytes, bytearray)):
        out: dict[str, PortSort] = {}
        for idx, item in enumerate(port_sorts):
            if isinstance(item, PortDecl):
                out[item.port_id] = item.sort
            elif (
                isinstance(item, Sequence)
                and not isinstance(item, (str, bytes, bytearray, Mapping))
                and len(item) == 2
                and isinstance(item[0], str)
            ):
                out[item[0]] = parse_sort(item[1])
            else:
                raise CFSIRError(
                    f"port_sorts[{idx}] must be PortDecl or (port_id, sort), got {item!r}."
                )
        return out
    raise CFSIRError(f"Unsupported port_sorts container type {type(port_sorts).__name__}.")


def _lookup_port_sort(sort_map: Mapping[str, PortSort], pid: str) -> PortSort:
    if pid not in sort_map:
        raise FootprintViolationError(
            f"Query references unknown port {pid!r}.",
            port_id=pid,
        )
    return sort_map[pid]


def _coerce_query_val(val: Any, sort_map: Mapping[str, PortSort], pid: str) -> GroundVal:
    if sort_map:
        return coerce_ground_val_for_sort(val, _lookup_port_sort(sort_map, pid), port_id=pid)
    if isinstance(val, (GroundBool, GroundEnum, GroundInt, GroundReal, GroundBitSet, GroundTuple)):
        return val
    if isinstance(val, bool):
        return GroundBool(kind="bool", value=val)
    if isinstance(val, int):
        return GroundInt(kind="int", value=val)
    if isinstance(val, str):
        return GroundEnum(kind="enum", value=val)
    if isinstance(val, Mapping) and "kind" in val:
        return _GROUND_VAL_ADAPTER.validate_python(dict(val))
    raise CFSIRError(
        f"Cannot coerce query value {val!r} for port {pid!r} without port_sorts or target_org."
    )


def _normalize_query(
    raw_q: Any,
    sort_map: Mapping[str, PortSort],
) -> QueryAST | list[str]:
    if isinstance(raw_q, (QProd, QId, QObs, QRule, QPurposeAR, QConsistent, QAttribute)):
        return raw_q
    if isinstance(raw_q, str):
        return [raw_q]
    if isinstance(raw_q, Sequence) and not isinstance(raw_q, (bytes, bytearray, Mapping)):
        return _as_str_list(raw_q, field_name="query target_ports")
    if not isinstance(raw_q, Mapping):
        raise CFSIRError(f"Unsupported query specification {raw_q!r}.")

    qdict = dict(raw_q)
    qkind = qdict.get("kind")
    expr_sorts: Mapping[str, PortSort] | None = sort_map or None

    if qkind == "production" or (qkind is None and "target_ports" in qdict):
        _validate_allowed_keys(qdict, _ALLOWED_QPROD_KEYS, context="production query")
        if "target_ports" not in qdict:
            raise CFSIRError("Production query requires 'target_ports'.")
        tports = _as_str_list(qdict["target_ports"], field_name="target_ports")
        pm_raw = qdict.get("partition_map")
        pm_coerced: list[tuple[list[GroundVal], str]] | None = None
        if pm_raw is not None:
            pm_coerced = []
            if isinstance(pm_raw, Mapping):
                for k_raw, lbl in pm_raw.items():
                    if len(tports) == 1:
                        ps0 = sort_map.get(tports[0])
                        if (
                            isinstance(k_raw, tuple)
                            and isinstance(ps0, TupleSort)
                            and len(k_raw) == len(ps0.field_sorts)
                        ):
                            vals_seq: list[Any] = [k_raw]
                        elif isinstance(k_raw, Sequence) and not isinstance(
                            k_raw, (str, bytes, bytearray)
                        ):
                            if len(k_raw) != 1:
                                raise CFSIRError(
                                    f"partition_map key {k_raw!r} has {len(k_raw)} coordinate(s), expected 1 for target_ports {tports}."
                                )
                            vals_seq = list(k_raw)
                        else:
                            vals_seq = [k_raw]
                    else:
                        if (
                            not isinstance(k_raw, Sequence)
                            or isinstance(k_raw, (str, bytes, bytearray))
                            or len(k_raw) != len(tports)
                        ):
                            raise CFSIRError(
                                f"partition_map key {k_raw!r} must be a {len(tports)}-tuple matching target_ports {tports}."
                            )
                        vals_seq = list(k_raw)
                    pm_coerced.append(
                        (
                            [
                                _coerce_query_val(v, sort_map, pid)
                                for pid, v in zip(tports, vals_seq)
                            ],
                            str(lbl),
                        )
                    )
            elif isinstance(pm_raw, Sequence) and not isinstance(pm_raw, (str, bytes, bytearray)):
                for row_idx, item in enumerate(pm_raw):
                    if (
                        not isinstance(item, Sequence)
                        or isinstance(item, (str, bytes, bytearray))
                        or len(item) != 2
                    ):
                        raise CFSIRError(
                            f"Invalid partition_map entry at index {row_idx}: expected (values, label)."
                        )
                    vals, lbl = item[0], item[1]
                    if not isinstance(vals, Sequence) or isinstance(vals, (str, bytes, bytearray)):
                        raise CFSIRError(
                            f"Invalid partition_map coordinates at row {row_idx}: expected sequence, got {type(vals).__name__}."
                        )
                    if len(vals) != len(tports):
                        raise CFSIRError(
                            f"partition_map row {row_idx} has {len(vals)} coordinate(s), expected {len(tports)} for target_ports {tports}."
                        )
                    pm_coerced.append(
                        (
                            [_coerce_query_val(v, sort_map, pid) for pid, v in zip(tports, vals)],
                            str(lbl),
                        )
                    )
            else:
                raise CFSIRError(
                    f"partition_map must be a sequence or mapping, got {type(pm_raw).__name__}."
                )
        return QProd(kind="production", target_ports=tports, partition_map=pm_coerced)

    if qkind == "identification" or (qkind is None and "obs_ports" in qdict):
        _validate_allowed_keys(qdict, _ALLOWED_QID_KEYS, context="identification query")
        if "obs_ports" not in qdict:
            raise CFSIRError("Identification query requires 'obs_ports'.")
        if "feature" in qdict and "feature_expr" in qdict:
            raise CFSIRError(
                "Identification query cannot specify both 'feature' and 'feature_expr'."
            )
        if "obs_value" in qdict and "obs_values" in qdict:
            raise CFSIRError(
                "Identification query cannot specify both 'obs_value' and 'obs_values'."
            )
        feat_raw = qdict["feature_expr"] if "feature_expr" in qdict else qdict.get("feature")
        if feat_raw is None:
            raise CFSIRError("Identification query requires 'feature_expr' or 'feature'.")
        feat_dag = (
            parse_expr(feat_raw, port_sorts=expr_sorts)
            if isinstance(feat_raw, str)
            else ExprDAG.model_validate(feat_raw)
        )
        obs_ports = _as_str_list(qdict["obs_ports"], field_name="obs_ports")
        obs_val_raw = qdict["obs_value"] if "obs_value" in qdict else qdict.get("obs_values")
        obs_val: list[GroundVal] | None = None
        if obs_val_raw is not None:
            if not isinstance(obs_val_raw, Sequence) or isinstance(
                obs_val_raw, (str, bytes, bytearray)
            ):
                raise CFSIRError("Identification obs_values must be a sequence matching obs_ports.")
            if len(obs_val_raw) != len(obs_ports):
                raise CFSIRError(
                    f"Identification obs_values length ({len(obs_val_raw)}) does not match obs_ports length ({len(obs_ports)})."
                )
            obs_val = [
                _coerce_query_val(v, sort_map, pid)
                for pid, v in zip(obs_ports, obs_val_raw)
            ]
        return QId(
            kind="identification",
            obs_ports=obs_ports,
            feature_expr=feat_dag,
            obs_value=obs_val,
            mode=qdict.get("mode") or "identified_bool",
        )

    if qkind == "obstruction" or (qkind is None and "start_pred" in qdict and "goal_pred" in qdict):
        _validate_allowed_keys(qdict, _ALLOWED_QOBS_KEYS, context="obstruction query")
        for req_k in ("start_pred", "goal_pred", "step_comp"):
            if req_k not in qdict:
                raise CFSIRError(f"Obstruction query missing required key {req_k!r}.")
        if not isinstance(qdict["step_comp"], str):
            raise CFSIRError(
                f"Obstruction query 'step_comp' must be a string, got {type(qdict['step_comp']).__name__}."
            )
        sp = qdict["start_pred"]
        gp = qdict["goal_pred"]
        inv = qdict.get("invariant_expr")
        return QObs(
            kind="obstruction",
            start_pred=(
                parse_expr(sp, port_sorts=expr_sorts)
                if isinstance(sp, str)
                else ExprDAG.model_validate(sp)
            ),
            goal_pred=(
                parse_expr(gp, port_sorts=expr_sorts)
                if isinstance(gp, str)
                else ExprDAG.model_validate(gp)
            ),
            step_comp=qdict["step_comp"],
            invariant_expr=(
                (
                    parse_expr(inv, port_sorts=expr_sorts)
                    if isinstance(inv, str)
                    else ExprDAG.model_validate(inv)
                )
                if inv is not None
                else None
            ),
        )

    if qkind in ("rule_status", "rule") or (qkind is None and "rule_comp" in qdict):
        _validate_allowed_keys(qdict, _ALLOWED_QRULE_KEYS, context="rule_status query")
        for req_k in ("state_ports", "status_ports", "rule_comp"):
            if req_k not in qdict:
                raise CFSIRError(f"Rule query missing required key {req_k!r}.")
        if not isinstance(qdict["rule_comp"], str):
            raise CFSIRError(
                f"Rule query 'rule_comp' must be a string, got {type(qdict['rule_comp']).__name__}."
            )
        sp_list = _as_str_list(qdict["state_ports"], field_name="state_ports")
        st_list = _as_str_list(qdict["status_ports"], field_name="status_ports")
        qst_raw = qdict.get("query_state")
        qst_coerced: list[GroundVal] | None = None
        if qst_raw is not None:
            if not isinstance(qst_raw, Sequence) or isinstance(qst_raw, (str, bytes, bytearray)):
                raise CFSIRError("QRule query_state must be a sequence matching state_ports.")
            if len(qst_raw) != len(sp_list):
                raise CFSIRError(
                    f"QRule query_state length ({len(qst_raw)}) does not match state_ports length ({len(sp_list)})."
                )
            qst_coerced = [
                _coerce_query_val(v, sort_map, pid) for pid, v in zip(sp_list, qst_raw)
            ]
        return QRule(
            kind="rule_status",
            state_ports=sp_list,
            status_ports=st_list,
            rule_comp=qdict["rule_comp"],
            query_state=qst_coerced,
        )

    if qkind in ("purpose_achievement", "purpose_ar") or (
        qkind is None and "action_port" in qdict and "goal_pred" in qdict
    ):
        _validate_allowed_keys(qdict, _ALLOWED_QPURPOSE_KEYS, context="purpose_achievement query")
        for req_k in (
            "effect_ports",
            "action_port",
            "action_val",
            "context_port",
            "context_val",
            "goal_pred",
        ):
            if req_k not in qdict:
                raise CFSIRError(f"Purpose-AR query missing required key {req_k!r}.")
        gp = qdict["goal_pred"]
        ap = str(qdict["action_port"])
        cp = str(qdict["context_port"])
        return QPurposeAR(
            kind="purpose_achievement",
            effect_ports=_as_str_list(qdict["effect_ports"], field_name="effect_ports"),
            action_port=ap,
            context_port=cp,
            action_val=_coerce_query_val(qdict["action_val"], sort_map, ap),
            context_val=_coerce_query_val(qdict["context_val"], sort_map, cp),
            goal_pred=(
                parse_expr(gp, port_sorts=expr_sorts)
                if isinstance(gp, str)
                else ExprDAG.model_validate(gp)
            ),
        )

    if qkind == "consistency" or (qkind is None and "axiom_comps" in qdict):
        _validate_allowed_keys(qdict, _ALLOWED_QCONSISTENT_KEYS, context="consistency query")
        if "axiom_comps" not in qdict:
            raise CFSIRError("Consistency query requires 'axiom_comps'.")
        return QConsistent(
            kind="consistency",
            axiom_comps=_as_str_list(qdict["axiom_comps"], field_name="axiom_comps"),
        )

    if qkind == "attribution" or (qkind is None and "candidate_comps" in qdict):
        _validate_allowed_keys(qdict, _ALLOWED_QATTRIBUTE_KEYS, context="attribution query")
        for req_k in ("candidate_comps", "outcome_ports"):
            if req_k not in qdict:
                raise CFSIRError(f"Attribution query missing required key {req_k!r}.")
        return QAttribute(
            kind="attribution",
            candidate_comps=_as_str_list(qdict["candidate_comps"], field_name="candidate_comps"),
            outcome_ports=_as_str_list(qdict["outcome_ports"], field_name="outcome_ports"),
        )

    raise CFSIRError(f"Unsupported query specification kind {qkind!r}.")


def parse_query(
    raw_q: Any,
    port_sorts: Mapping[str, Any] | Sequence[Any] | OrganizationIR | None = None,
) -> QueryAST:
    """Parse a QueryAST object, target-port shorthand, or compact query mapping into QueryAST."""
    sort_map = resolve_port_sort_map(port_sorts)
    norm = _normalize_query(raw_q, sort_map)
    if isinstance(norm, list):
        return QProd(kind="production", target_ports=norm, partition_map=None)
    return norm


def load_compact_spec(data: Mapping[str, Any]) -> CompactVerificationSpec:
    """Load a full or compact JSON verification bundle into typed CFS-IR objects."""
    from fable_harness.ir.builders import (
        build_glossary_bijection_transport,
        default_indices,
        make_candidate_account,
        make_question,
        make_transport,
        scope_exclusion,
    )

    _validate_allowed_keys(data, ALLOWED_COMPACT_SPEC_KEYS, context="verification spec")
    if "target_org" not in data or "question" not in data:
        raise CFSIRError("Spec must provide 'target_org' and 'question'.")

    target_org = load_compact_organization(data["target_org"])
    sort_map = {p.port_id: p.sort for p in target_org.ports}

    raw_q = data["question"]
    if isinstance(raw_q, QuestionIR):
        question = raw_q
    elif isinstance(raw_q, Mapping):
        _validate_allowed_keys(raw_q, _ALLOWED_QUESTION_KEYS, context="question")
        _present_nonempty(raw_q, "question_id", None, "question")
        _present_nonempty(raw_q, "cfs_semantics_mode", None, "question")
        if (
            "org_handle" in raw_q
            and "inferred_respect" in raw_q
            and "cfs_semantics_mode" in raw_q
            and "baseline_boundary" in raw_q
            and "obligations_O" in raw_q
            and "contract_provenance" in raw_q
            and "scope_exclusions" in raw_q
        ):
            qd = dict(raw_q)
            qd["query"] = parse_query(qd["query"], sort_map)
            question = QuestionIR.model_validate(qd)
        else:
            q_ast_or_ports = parse_query(raw_q["query"], sort_map)
            raw_excl = raw_q.get("scope_exclusions") or ()
            excl_items = [
                (
                    ScopeExclusion.model_validate(dict(se))
                    if isinstance(se, Mapping) and "reason_kind" in se
                    else (
                        scope_exclusion(str(se["edit_id"]), str(se["rationale"]))
                        if isinstance(se, Mapping)
                        else str(se)
                    )
                )
                for se in raw_excl
            ]
            raw_pairs = raw_q.get("contract_pairs")
            pairs_arg: list[tuple[str, str] | str] | None = None
            if raw_pairs is not None:
                if not isinstance(raw_pairs, Sequence) or isinstance(raw_pairs, (str, bytes)):
                    raise CFSIRError("question 'contract_pairs' must be a list of edit IDs or 2-element (edit_id, boundary_id) pairs.")
                pairs_arg = []
                for p in raw_pairs:
                    if isinstance(p, str):
                        pairs_arg.append(p)
                    elif isinstance(p, Sequence) and not isinstance(p, (str, bytes)) and len(p) == 2:
                        pairs_arg.append((str(p[0]), str(p[1])))
                    else:
                        raise CFSIRError(
                            f"Invalid contract_pairs entry {p!r}; expected edit_id string or 2-element (edit_id, boundary_id) pair."
                        )
            auto_excl_raw = raw_q.get("auto_exclude_other_edits", False)
            auto_excl = _require_bool(auto_excl_raw, field_name="auto_exclude_other_edits")
            sem_mode: SemanticsMode = raw_q.get("cfs_semantics_mode") or "strengthened_v1"
            question = make_question(
                str(raw_q.get("question_id") or "q_compact"),
                target_org,
                q_ast_or_ports,
                contract_pairs=pairs_arg,
                org_handle=raw_q.get("org_handle"),
                baseline_boundary=raw_q.get("baseline_boundary"),
                scope_exclusions=excl_items,
                auto_exclude_other_edits=auto_excl,
                obligations_O=raw_q.get("obligations_O") or (),
                contract_provenance=raw_q.get("contract_provenance") or "declared",
                inferred_respect=raw_q.get("inferred_respect"),
                cfs_semantics_mode=sem_mode,
            )
    else:
        raise CFSIRError(f"Expected QuestionIR or mapping, got {type(raw_q).__name__}.")

    validate_question_against_org(question, target_org)

    if "candidate" in data and data["candidate"] is None:
        raise CFSIRError("'candidate' is null; omit the key for a self-check or give a candidate")
    raw_cand = data.get("candidate")
    if raw_cand is None:
        tr = make_transport(target_org, target_org)
        cand = make_candidate_account(target_org, tr, question)
    elif isinstance(raw_cand, CandidateAccountIR):
        cand = raw_cand
    elif isinstance(raw_cand, Mapping):
        _validate_allowed_keys(raw_cand, _ALLOWED_CANDIDATE_KEYS, context="candidate")
        _present_nonempty(raw_cand, "candidate_id", None, "candidate")
        _present_nonempty(raw_cand, "cfs_semantics_mode", None, "candidate")
        if (
            isinstance(raw_cand.get("model_org"), Mapping)
            and isinstance(raw_cand.get("transport"), Mapping)
            and "subnetwork_background" in raw_cand
            and "assembly_background" in raw_cand
            and "boundary_ans_ports_e" in raw_cand
            and "author_boundary_tag" in raw_cand
            and "question_handle" in raw_cand
            and "knobs" not in raw_cand["model_org"]
            and isinstance(raw_cand["model_org"].get("components"), list)
            and isinstance(raw_cand["model_org"].get("edits"), list)
            and all(isinstance(e, Mapping) and "edit_tag" in e for e in raw_cand["model_org"]["edits"])
            and all(isinstance(p.get("sort"), Mapping) for p in raw_cand["model_org"].get("ports", []) if isinstance(p, Mapping))
            and all(
                not isinstance(r.get("spec"), str)
                for r in raw_cand["model_org"].get("relations", [])
                if isinstance(r, Mapping)
            )
            and isinstance(raw_cand["transport"].get("pi"), list)
            and all(
                isinstance(pm, Mapping)
                and not isinstance(pm.get("expr_map"), str)
                and not isinstance(pm.get("value_map"), Mapping)
                for pm in raw_cand["transport"]["pi"]
            )
        ):
            _present_nonempty(raw_cand["transport"], "transport_id", None, "transport")
            cand = CandidateAccountIR.model_validate(dict(raw_cand))
        else:
            model_org = (
                load_compact_organization(raw_cand["model_org"])
                if raw_cand.get("model_org") is not None
                else target_org
            )
            raw_tr = raw_cand.get("transport")
            if raw_tr is None:
                tr = make_transport(target_org, model_org)
            elif isinstance(raw_tr, TransportIR):
                tr = raw_tr
            elif isinstance(raw_tr, Mapping):
                _validate_allowed_keys(raw_tr, _ALLOWED_TRANSPORT_KEYS, context="transport")
                _present_nonempty(raw_tr, "transport_id", None, "transport")
                if "glossary" in raw_tr or ("port_glossary" in raw_tr and "comp_glossary" in raw_tr):
                    g = dict(raw_tr["glossary"]) if "glossary" in raw_tr else dict(raw_tr)
                    tr = build_glossary_bijection_transport(
                        target_org,
                        model_org,
                        port_glossary=g["port_glossary"],
                        comp_glossary=g["comp_glossary"],
                        edit_glossary=g.get("edit_glossary"),
                        boundary_glossary=g.get("boundary_glossary"),
                        transport_id=raw_tr.get("transport_id"),
                        direction=raw_tr.get("direction") or "obf_to_canon",
                    )
                else:
                    tr = make_transport(
                        target_org,
                        model_org,
                        transport_id=str(raw_tr.get("transport_id") or "tr_default"),
                        tau=raw_tr.get("tau"),
                        sigma=raw_tr.get("sigma"),
                        lam=raw_tr.get("lam"),
                        pi=raw_tr.get("pi"),
                    )
            else:
                raise CFSIRError(f"Unsupported transport specification {raw_tr!r}.")

            raw_rj = raw_cand.get("restatement_judgment")
            if isinstance(raw_rj, (list, tuple)):
                if len(raw_rj) > 1:
                    raise CFSIRError("'restatement_judgment' takes one judgment, not several.")
                raw_rj = raw_rj[0] if raw_rj else None
            cand = make_candidate_account(
                model_org,
                tr,
                question,
                active_gamma=raw_cand.get("active_gamma"),
                candidate_id=str(raw_cand.get("candidate_id") or "cand_default"),
                question_handle=raw_cand.get("question_handle"),
                queried_e_ports=raw_cand.get("queried_e_ports"),
                subnetwork_background=raw_cand.get("subnetwork_background"),
                assembly_background=raw_cand.get("assembly_background"),
                boundary_ans_ports_e=raw_cand.get("boundary_ans_ports_e") or (),
                author_boundary_tag=raw_cand.get("author_boundary_tag") or "inside_beta",
                cfs_semantics_mode=raw_cand.get("cfs_semantics_mode"),
                restatement_judgment=raw_rj,
            )
    else:
        raise CFSIRError(f"Unsupported candidate specification {raw_cand!r}.")

    indices = (
        DeclaredIndices.model_validate(dict(data["indices"]))
        if data.get("indices") is not None
        else default_indices(contract_id=f"htv_{question.question_id}")
    )

    ledger_obj: ScopeAndNormalLedger | None = None
    new_entry_obj: ScopeLedgerEntry | None = None
    if data.get("ledger") is not None:
        raw_ledger = data["ledger"]
        if not isinstance(raw_ledger, Mapping):
            raise CFSIRError(f"Expected mapping for 'ledger', got {type(raw_ledger).__name__}.")
        _validate_allowed_keys(raw_ledger, _ALLOWED_LEDGER_KEYS, context="ledger")
        prior = [ScopeLedgerEntry.model_validate(dict(e)) for e in raw_ledger.get("prior_entries", [])]
        ledger_obj = ScopeAndNormalLedger(prior)
        if raw_ledger.get("new_entry") is not None:
            new_entry_obj = ScopeLedgerEntry.model_validate(dict(raw_ledger["new_entry"]))

    raw_ident = data.get("identifiability")
    ident_norm: list[dict[str, Any]] | None = None
    if raw_ident is not None:
        ident_list = raw_ident if isinstance(raw_ident, list) else [raw_ident]
        ident_norm = [dict(entry) for entry in ident_list]

    raw_dual = data.get("dual_metamorphic")
    dual_norm: dict[str, Any] | None = None
    if raw_dual is not None:
        dual_d = dict(raw_dual)
        dual_d["org_canon"] = load_compact_organization(dual_d["org_canon"])
        dual_d["org_obf"] = load_compact_organization(dual_d["org_obf"])
        dual_norm = dual_d

    builder_notices: list[str] = []
    if isinstance(raw_cand, Mapping) and raw_cand.get("active_gamma") is not None:
        supplied_gamma = list(dict.fromkeys(raw_cand["active_gamma"]))
        if list(cand.active_gamma) != supplied_gamma:
            builder_notices.append(
                f"active_gamma supplied as {supplied_gamma} was checked as {list(cand.active_gamma)}; "
                f"subnetwork_background {list(cand.subnetwork_background)}; "
                f"assembly_background {list(cand.assembly_background)}"
            )

    return CompactVerificationSpec(
        target_org=target_org,
        question=question,
        candidate=cand,
        indices=indices,
        ledger=ledger_obj,
        new_ledger_entry=new_entry_obj,
        identifiability=ident_norm,
        dual_metamorphic=dual_norm,
        builder_notices=tuple(builder_notices),
    )


__all__ = [
    "ALLOWED_COMPACT_SPEC_KEYS",
    "is_bare_identifier",
    "resolve_port_sort_map",
    "parse_sort",
    "coerce_ground_val_for_sort",
    "parse_expr",
    "parse_query",
    "wrap_expr_rel_spec",
    "validate_question_against_org",
    "CompactVerificationSpec",
    "load_compact_organization",
    "load_compact_spec",
]
