"""Sceptic check, batch 2. Bears on findings B-07 and B-14, question R2.3 (option A),
amendments 2.14 and 2.15.

Encodes: the expectation Ans_S(tau(a), sigma(b)) read on the whole simulation organization S
(later text line 319, unchanged); a violation as a wrong expectation against the answer of the
same query on the organization t maps from (draft line 320); (F1) and (F2) on E|U and the
assembled E|<Gamma> (draft lines 330 to 340); the query read as a reading of each solution
with an operation on the set of readings, induced through pi projected onto the assembled
ports (draft line 348). The new sentence of draft line 323 says that a transport faithful at a
pair, with its query induced through it, has the right expectation there.

Case: D has one port u in {0,1} and one component j with the full relation. S has one port w in
{0,1}, an active component k with the full relation, and a component k2 with relation {0} that is
neither active nor background (draft line 330 lets a part outside Gamma and both background sets
be wrong). Gamma = {k}; pi, tau, sigma identities; lambda(k) = {j}; C_t = H = {(1,b)}. The query
reads the value of the port and collects the set of values. One case, a counterexample.
Prints one line per claim; exits 0 only if every claim holds.
"""
import sys

sol_D = {0, 1}                  # j full
sol_E_U = {0, 1}                # E|{k}: k full, no subnetwork background
sol_E_assembled = {0, 1}        # E|<Gamma>: k and no background
sol_S_whole = {0, 1} & {0}      # S as a whole: k and k2
pi = lambda u: u

f1 = {pi(u) for u in sol_D} == sol_E_U
f2 = {pi(u) for u in sol_D} == sol_E_assembled
# induced reading well defined: identity map is injective on in-scope solutions
induced_ok = len({pi(u) for u in sol_D}) == len(sol_D)
target_answer = frozenset(sol_D)
expectation_whole = frozenset(sol_S_whole)
expectation_assembled = frozenset(sol_E_assembled)

ok = True


def claim(name, cond, text):
    global ok
    ok = ok and cond
    print(("HOLDS " if cond else "FAILS ") + name + ": " + text)


claim("E1", f1 and f2 and induced_ok,
      "t meets (F1) and (F2) at the one pair of the history, and the query is induced through it")
claim("E2", expectation_whole != target_answer,
      f"the expectation read on S as a whole is {set(expectation_whole)}, the target's answer is "
      f"{set(target_answer)}: a violation inside H at a pair where t is faithful, so the sentence "
      "of draft line 323 that such a transport has the right expectation is false here")
claim("E3", expectation_assembled == target_answer,
      "read on the assembled active organization E|<Gamma>, the expectation is right; the sentence "
      "holds only if the expectation is read there, or S has no component outside Gamma and both "
      "background sets")
claim("E4", f1 and f2,
      "since t is faithful at the pair, tracking does not fail there for want of t's fidelity, so "
      "the violation of E2 is not shown to be a failure of tracking, designed error or malfunction")
print("all claims hold" if ok else "some claim fails")
sys.exit(0 if ok else 1)
