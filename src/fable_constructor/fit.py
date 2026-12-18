"""The outcome of a statistic against its law at a filed level (14 specification, section 7.4, decision 17).

Case-free: a law is a distribution over the counts 0..N given as a list of Decimals (its pmf), or a mean and a
variance; nothing here knows a world, a language or a case. Exact tails are computed in Python's decimal module at
60 significant digits, rounding half even, every sum an explicit loop in a fixed order, so the digits are the same on
every platform (M3 B1: this module imports nothing from the package but `record`, and needs nothing of it).
"""
from __future__ import annotations

from decimal import Context, Decimal, ROUND_HALF_EVEN
from fractions import Fraction

CTX = Context(prec=60, rounding=ROUND_HALF_EVEN)
ZERO, ONE = Decimal(0), Decimal(1)
FIT_VERSION = "fit 1"


def dec(q: Fraction | int) -> Decimal:
    """A fraction as a Decimal at the module's precision."""
    q = Fraction(q)
    return CTX.divide(Decimal(q.numerator), Decimal(q.denominator))


_BINOM: dict[tuple[int, Fraction], list[Decimal]] = {}


def binomial(n: int, p: Fraction) -> list[Decimal]:
    """The pmf of Bin(n, p) over 0..n: pmf(0) = (1-p)^n, then pmf(k+1) = pmf(k) * (n-k)/(k+1) * p/(1-p); where p is 0
    or 1 the law is a point. Decimal's exponent range is wide enough that no term underflows at n <= 10^5."""
    p = Fraction(p)
    key = (n, p)
    if key in _BINOM:
        return _BINOM[key]
    if p == 0:
        out = [ONE] + [ZERO] * n
    elif p == 1:
        out = [ZERO] * n + [ONE]
    else:
        q = 1 - p
        r = dec(p / q)
        cur = CTX.power(dec(q), n)
        out = [cur]
        for k in range(n):
            cur = CTX.multiply(cur, CTX.multiply(r, CTX.divide(Decimal(n - k), Decimal(k + 1))))
            out.append(cur)
    if len(_BINOM) > 20000:
        _BINOM.clear()
    _BINOM[key] = out
    return out


def mixture(parts: list[tuple[Decimal, list[Decimal]]]) -> list[Decimal]:
    """Σ w_i · pmf_i, parts in the order given."""
    n = max(len(pm) for _w, pm in parts)
    out = [ZERO] * n
    for w, pm in parts:
        for k, v in enumerate(pm):
            if v:
                out[k] = CTX.add(out[k], CTX.multiply(w, v))
    return out


def convolve(a: list[Decimal], b: list[Decimal]) -> list[Decimal]:
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if y:
                out[i + j] = CTX.add(out[i + j], CTX.multiply(x, y))
    return out


def power(a: list[Decimal], m: int) -> list[Decimal]:
    """The law of the sum of m independent copies, by repeated squaring (a fixed order for each m)."""
    out = [ONE]
    base = a
    while m:
        if m & 1:
            out = convolve(out, base)
        m >>= 1
        if m:
            base = convolve(base, base)
    return out


class Tails:
    """A pmf with its two cumulative tails, each summed from the far end inward: lower[k] = P(X <= k), upper[k] =
    P(X >= k)."""

    def __init__(self, pmf: list[Decimal]):
        self.pmf = pmf
        n = len(pmf)
        lower, acc = [ZERO] * n, ZERO
        for k in range(n):
            acc = CTX.add(acc, pmf[k])
            lower[k] = acc
        upper, acc = [ZERO] * n, ZERO
        for k in range(n - 1, -1, -1):
            acc = CTX.add(acc, pmf[k])
            upper[k] = acc
        self.lower, self.upper = lower, upper

    def mean(self) -> Decimal:
        acc = ZERO
        for k, v in enumerate(self.pmf):
            acc = CTX.add(acc, CTX.multiply(Decimal(k), v))
        return acc

    def outcome(self, o: int, alpha: Fraction) -> dict:
        return outcome_exact(self, o, alpha)

    def bounds(self, alpha: Fraction) -> tuple[int | None, int | None]:
        """The least and the greatest count that holds at alpha (None if none does)."""
        half = dec(Fraction(alpha) / 2)
        ok = [k for k in range(len(self.pmf)) if self.lower[k] > half and self.upper[k] > half]
        return (ok[0], ok[-1]) if ok else (None, None)


def outcome_exact(t: Tails, o: int, alpha: Fraction) -> dict:
    """Decision 17: holds when P(X <= o) > alpha/2 and P(X >= o) > alpha/2; a count of probability 0 fails and is
    decisive."""
    half = dec(Fraction(alpha) / 2)
    if o < 0 or o >= len(t.pmf) or t.pmf[o] == 0:
        return {"holds": False, "decisive": True, "lower": "0", "upper": "0"}
    lo, up = t.lower[o], t.upper[o]
    return {"holds": lo > half and up > half, "decisive": False,
            "lower": format(+lo.normalize(CTX), "e") if lo else "0", "upper": format(+up.normalize(CTX), "e") if up else "0"}


def outcome_normal(o: int, mu: Fraction, v: Fraction, z: int = 4, floor: Fraction = Fraction(1)) -> dict:
    """Decision 17, under criterion K3 only: holds when (o - mu)^2 <= z^2 * max(v, floor), exactly in fractions."""
    mu, v = Fraction(mu), Fraction(v)
    d2 = (Fraction(o) - mu) ** 2
    lim = z * z * max(v, Fraction(floor))
    return {"holds": d2 <= lim, "decisive": False, "mu": str(mu.limit_denominator(10 ** 6)),
            "v": str(v.limit_denominator(10 ** 6))}
