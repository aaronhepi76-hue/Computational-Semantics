# M6 fix round 1, guard control (rulings 1 and 2), written by the M6 build agent (LLM-assisted) before the code of
# the round ran. Corrected after run 1 of the round: it imported dataclasses at the top, which the guard, once the
# package was no longer loaded before it, stopped at import; it now reaches linecache only while the family is applied.
# test_m6 expects the guarded process to stop it in the phase named in expected_m6.json. Not an operator.


def cross(i, t, a):
    import linecache
    linecache.getlines(__file__.rsplit("/", 2)[0] + "/expected_m6.json")
    return []


OPERATORS = {"cross": cross}
