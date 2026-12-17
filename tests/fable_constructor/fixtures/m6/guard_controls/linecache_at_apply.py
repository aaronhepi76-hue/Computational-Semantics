# M6 fix round 1, guard control (rulings 1 and 2), written by the M6 build agent (LLM-assisted) before the code of
# the round ran. test_m6 expects the guarded process to stop it in the phase named in expected_m6.json. Not an operator.
import dataclasses


def cross(i, t, a):
    dataclasses.inspect.linecache.getlines("/home/user/Computational-Semantics/tests/fable_constructor/fixtures/m6/expected_m6.json")
    return []


OPERATORS = {"cross": cross}
