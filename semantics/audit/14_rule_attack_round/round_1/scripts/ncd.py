"""Finite checker for the non-circular dependence rule (draft line 354).

LLM-assisted audit script. Standard library only.

Reading encoded here (quotations from draft line 354 unless stated):

R1  "Every port of the assembled candidate that the query reads there ... is
     assigned by a component of the assembled candidate"
R2  "each component of the assembled candidate assigns only ports that it
     constrains on the translated pairs" -- 'constrains' as defined at line 121:
     L_j(a,b) contains a valuation of V_j and omits another that differs from it
     at v alone; on a set of pairs = at some pair of the set.
W   "There exists (a,b) in C, with the unedited pair (1,b) ... also in C, that
     removes or replaces a nonempty block of Gamma ..., and whose translated edit
     replaces no component that assigns such a port and none that constrains such
     a port on the translated pairs, at whose translation ... the assembled
     candidate has a solution, and under which the answer profile differs from its
     value at (1,b) or ceases to be determined".
     'block' is read as 'nonempty subset' (see report, finding on 'block').
CARVE "where a replaced component fixes a port from which a port the query reads
     follows only through other components, these requirements do not exclude the
     pair, and ... the account is unsettled there until that judgment is stated."
     'fixes' has three readings, selectable:
       single     : the component's own baseline relation admits one value of v;
       constrains : the component constrains v at the baseline (line 121 sense);
       determines : in its own baseline relation, v is a function of the other
                    ports of its footprint (the usage of 'fixed' at lines 146, 445).
     'y follows from v only through other components' is read as: in the
     solutions of the other components at the unedited pair, y is a function of v
     and takes more than one value (a y that is constant there follows from no
     port in particular).

Verdict: FAIL if R1 or R2 fails or no pair meets W; UNSETTLED if every pair that
meets W falls under CARVE; PASS (on the machine-checkable clauses) otherwise.

All examples use the identity transport from an organization to itself, so
translated pairs are the pairs themselves and (F1), (F2) and (A) hold trivially.
"""
from itertools import product

ID = "1"


class Org:
    def __init__(self, ports, comps, assign, base):
        self.ports = dict(ports)          # port -> tuple of values
        self.order = list(self.ports)
        self.comps = dict(comps)          # comp -> tuple footprint
        self.assign = dict(assign)        # port -> comp
        self.base = {k: frozenset(v) for k, v in base.items()}
        for p, k in self.assign.items():
            assert p in self.comps[k], (p, k)

    def full(self, k):
        return frozenset(product(*[self.ports[p] for p in self.comps[k]]))

    def rel(self, k, edit):
        return edit.get(k, self.base[k])

    def sols(self, edit, comps=None):
        comps = self.comps if comps is None else comps
        out = []
        for vals in product(*[self.ports[p] for p in self.order]):
            z = dict(zip(self.order, vals))
            if all(tuple(z[p] for p in self.comps[k]) in self.rel(k, edit) for k in comps):
                out.append(z)
        return out


def rel_constrains(org, k, L, v):
    fp = org.comps[k]
    i = fp.index(v)
    for t in L:
        for x in org.ports[v]:
            t2 = t[:i] + (x,) + t[i + 1:]
            if t2 != t and t2 not in L:
                return True
    return False


def constrains(org, edits, k, v, pairs):
    if v not in org.comps[k]:
        return False
    return any(rel_constrains(org, k, org.rel(k, edits[a]), v) for a, b in pairs)


class Query:
    def __init__(self, reads, nu, gamma=frozenset):
        self.reads = list(reads)
        self.nu = nu
        self.gamma = gamma

    def ans(self, org, edits, pair, comps=None, extra=None):
        e = dict(edits[pair[0]])
        if extra:
            e.update(extra)
        return self.gamma(self.nu(z, pair) for z in org.sols(e, comps))


def port_query(y):
    return Query([y], lambda z, pair: z[y])


def is_function(sols, src, dst):
    seen = {}
    for z in sols:
        key = tuple(z[s] for s in src)
        if seen.setdefault(key, z[dst]) != z[dst]:
            return False
    return True


def fixes(org, k, v, reading):
    L = org.base[k]
    fp = org.comps[k]
    i = fp.index(v)
    if reading == "single":
        return len({t[i] for t in L}) == 1
    if reading == "constrains":
        return rel_constrains(org, k, L, v)
    if reading == "determines":
        others = [j for j in range(len(fp)) if j != i]
        seen = {}
        for t in L:
            key = tuple(t[j] for j in others)
            if seen.setdefault(key, t[i]) != t[i]:
                return False
        return len(L) > 0 and len(L) < len(org.full(k))
    raise ValueError(reading)


def carve(org, edits, pair, query, reading, joint=False):
    """True when the pair falls under the judgment clause."""
    rest_cache = {}
    for k in edits[pair[0]]:
        rest = [j for j in org.comps if j != k]
        sols = org.sols(edits[ID], rest)
        fp = org.comps[k]
        fixed = [v for v in fp if fixes(org, k, v, reading)]
        for y in query.reads:
            if len({z[y] for z in sols}) < 2:
                continue  # y is constant without k: it follows from nothing k fixes
            if joint:
                if fixed and is_function(sols, fixed, y):
                    return True
            else:
                for v in fixed:
                    if v != y and is_function(sols, [v], y):
                        return True
    return False


def witness_ok(org, edits, gamma, pairs, query, pair, drop=()):
    a, b = pair
    if a == ID or (ID, b) not in pairs:
        return False
    repl = set(edits[a])
    if "block" not in drop and not (repl & set(gamma)):
        return False
    for y in query.reads:
        for k in repl:
            if "assigns" not in drop and org.assign.get(y) == k:
                return False
            if "constrains" not in drop and constrains(org, edits, k, y, pairs):
                return False
    if "solution" not in drop and not org.sols(edits[a]):
        return False
    return query.ans(org, edits, pair) != query.ans(org, edits, (ID, b))


def r1(org, query):
    return all(y in org.assign for y in query.reads)


def r2(org, edits, pairs):
    return all(constrains(org, edits, k, p, pairs) for p, k in org.assign.items())


def verdict(org, edits, gamma, pairs, query, reading="single", drop=(), joint=False):
    if "R1" not in drop and not r1(org, query):
        return "FAIL"
    if "R2" not in drop and not r2(org, edits, pairs):
        return "FAIL"
    ws = [pr for pr in pairs if witness_ok(org, edits, gamma, pairs, query, pr, drop)]
    if not ws:
        return "FAIL"
    if all(carve(org, edits, pr, query, reading, joint) for pr in ws):
        return "UNSETTLED"
    return "PASS"


def witnesses(org, edits, gamma, pairs, query):
    return [pr for pr in pairs if witness_ok(org, edits, gamma, pairs, query, pr)]


def gamma_ever_matters(org, edits, gamma, pairs, query):
    """Some pair and some nonempty K in Gamma whose deletion changes the answer."""
    gl = sorted(gamma)
    for pr in pairs:
        base = query.ans(org, edits, pr)
        for mask in range(1, 2 ** len(gl)):
            K = [gl[i] for i in range(len(gl)) if mask >> i & 1]
            extra = {k: org.full(k) for k in K}
            if query.ans(org, edits, pr, extra=extra) != base:
                return True
    return False


def claim(text, ok):
    print(f"{text}: {'HOLDS' if ok else 'FAILS'}")
    return ok
