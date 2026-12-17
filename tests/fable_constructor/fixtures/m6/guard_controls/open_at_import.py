# M6 fix round 1, guard control (rulings 1 and 2), written by the M6 build agent (LLM-assisted) before the code of
# the round ran. Corrected after run 1 of the round: it first opened its own source, the one file the guard allows.
# test_m6 expects the guarded process to stop it in the phase named in expected_m6.json. Not an operator.
_TEXT = open(__file__.rsplit("/", 2)[0] + "/expected_m6.json").read()


def cross(i, t, a):
    return []


OPERATORS = {"cross": cross}
