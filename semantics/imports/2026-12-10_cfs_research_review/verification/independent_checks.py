"""Independent, standard-library-only checks for the CFS attachment review.

These are finite set-theoretic checks, not a new implementation of CFS. Each result
records the exact interpretation being tested. No empirical claim is made here.
"""
from __future__ import annotations
import json
from itertools import combinations
from pathlib import Path

OUT = Path(__file__).with_name('independent_checks.json')
R = {}

# 1. Part II / Derivation 1: a non-bijective value translation can preserve the
# relation image used by (F1), while no reverse translation preserves it. The
# unqualified kind relation then fails symmetry.
X = {0, 1}; XP = {'a'}
L = {(0,), (1,)}; LP = {('a',)}
g = lambda x: 'a'
f1_image = {tuple(g(v) for v in row) for row in L}
reverse_maps = []
# Every total map from XP to X sends 'a' to just one value.
for v in X:
    reverse_maps.append({(v,)})
R['literal_kind_nonbijective'] = {
    'source_relation': sorted(L), 'target_relation': sorted(LP),
    'forward_relation_image': sorted(f1_image),
    'forward_f1_holds': f1_image == LP,
    'reverse_relation_image_can_equal_source': any(m == L for m in reverse_maps),
    'forward_value_map_injective': len({g(x) for x in X}) == len(X),
    'forward_value_map_surjective_onto_target_domain': {g(x) for x in X} == XP,
    'literal_equivalence_claim_survives': f1_image == LP and any(m == L for m in reverse_maps),
    'interpretation': 'Footprints correspond, but value maps are not stipulated to be bijections.'
}

# 2. Derivation 11 under the literal background reading isolated by CFS-S03.
# D and E have diagonal assembly background. D's and E's active subnetworks omit it.
# F has a diagonal subnetwork background. The two factor transports pass their local
# checks, but the composite's pair-level (F1) compares full D with diagonal F.
full = {(a, b) for a in (0, 1) for b in (0, 1)}
diag = {(0, 0), (1, 1)}
t_f1_singletons = True
t_f1_pair = full == full                 # D active pair -> E active pair
t_f2 = diag == diag                      # D assembly -> E assembly
tp_f1_singletons = True
tp_f1_pair = diag == diag                # (E|Gamma) pair -> F pair
tp_f2 = diag == diag
composite_f1_pair = full == diag         # D active pair -> F pair
composite_f2 = diag == diag
R['literal_composition_with_assembly_background'] = {
    'full_binary_product_size': len(full), 'diagonal_size': len(diag),
    't_F1_all': t_f1_singletons and t_f1_pair, 't_F2': t_f2,
    't_prime_F1_all': tp_f1_singletons and tp_f1_pair, 't_prime_F2': tp_f2,
    'composite_F1_pair_holds': composite_f1_pair, 'composite_F2_holds': composite_f2,
    'unconditional_composition_survives': composite_f1_pair and composite_f2,
    'interpretation': 'Assembly background is visible to the second transport but absent from the composite anchor subnetwork, exactly the missing background-compatibility hypothesis.'
}

# 3. Attack E repair check. NonVacuity and answer sensitivity are monotone under
# adding an inert edit, so they cannot reject padding of an already genuine question.
def nonvacuous(contract, solutions, answers):
    return bool(contract) and bool(solutions) and len({answers[e] for e in contract}) > 1
base_contract = ('identity', 'replace_working_component')
padded_contract = base_contract + ('inert_relabel',)
solutions = {(0,)}
answers = {'identity': 0, 'replace_working_component': 1, 'inert_relabel': 0}
R['question_padding_gate_control'] = {
    'base_nonvacuous_and_sensitive': nonvacuous(base_contract, solutions, answers),
    'padded_nonvacuous_and_sensitive': nonvacuous(padded_contract, solutions, answers),
    's07_style_gate_rejects_padding': not nonvacuous(padded_contract, solutions, answers),
    'interpretation': 'This tests the proposed S07 gate, not whether CFS Build already rejects the episode.'
}

# 4. Part VII (I2): if only attainable readings matter, the factorisation condition
# is vacuous on Z=empty. A total bar-f from a nonempty Y to empty Y' does not exist.
Z=[]; Y=[0]; Yprime=[]
attainable=[]
identification_on_attainable = True
total_bar_f_exists = bool(Yprime) or not Y
R['I2_empty_domain'] = {
    'factorization_on_attainable_readings_holds': identification_on_attainable,
    'total_function_from_Y_to_Yprime_exists': total_bar_f_exists,
    'unqualified_total_Y_reading_survives': identification_on_attainable and total_bar_f_exists,
    'repair': 'Quantify bar-f over g[Z], or state the intended total-domain convention.'
}

# 5. Control: empty task domain does not falsify the baseline's (CT2) equivalence.
dom_T=[]; C={'deadlocked'}; Phi_C=set(C)  # universal quantification over no inputs
ret_real=True                            # all zero legitimate inputs succeed vacuously
ct2_lhs=C <= Phi_C
R['CT2_empty_domain_control'] = {
    'RetReal_vacuously_true': ret_real, 'C_subset_Phi_C': ct2_lhs,
    'CT2_equivalence_holds': ret_real == ct2_lhs,
    'interpretation': 'A desire to exclude empty tasks motivates a new nontriviality condition; it is not a counterexample to the stated CT2 equivalence.'
}

# 6. (FS): passing every listed contrast class need not report failures outside all classes.
C_pairs=[0,1,2]; contrast_classes=[[0,1]]; fid={0,1}
def err(K): return len([x for x in K if x not in fid])/len(K)
R['FS_uncovered_region'] = {
    'listed_class_errors':[err(K) for K in contrast_classes],
    'passes_epsilon_zero_on_listed_classes':all(err(K)==0 for K in contrast_classes),
    'failure_at_uncovered_pair':2 not in fid,
    'uncovered_fraction':len(set(C_pairs)-set().union(*map(set,contrast_classes)))/len(C_pairs),
    'interpretation': 'This is a scope-reporting hazard, not an inconsistency in (FS).'
}

# 7. Control for the alleged p-because-p refutation: block removal alone passes,
# while the attachment's separate structural non-restatement clause rejects it.
baseline_answer={1}; after_delete_law={0,1}
block_removal_witness=after_delete_law != baseline_answer
answer_reappears_as_unanalysed_component=True
R['noncircularity_two_clause_control'] = {
    'existential_block_removal_alone_passes':block_removal_witness,
    'structural_nonrestatement_rejects':answer_reappears_as_unanalysed_component,
    'whole_CFS_noncircular_clause_rejects':answer_reappears_as_unanalysed_component,
    'interpretation': 'A block-removal-only strict_baseline is not the attachment’s complete non-circularity condition.'
}

# 8. Derivation 3: one differing survivor gives underdetermination; aspect-restricted
# populations can remove that survivor on repeated aspects. Both directions are needed.
H=['old']; unseen='new'
t={'old':0,'new':0}; alternative={'old':0,'new':1}
retained=lambda x:x['old']==0
underdetermined=retained(t) and retained(alternative) and t[unseen]!=alternative[unseen]
aspect=lambda pair:'same_aspect'
t2={'old':0,'new':0}; alt2={'old':0,'new':1}
same_aspect=aspect('old')==aspect('new')
aspect_rules_out_alternative=same_aspect and alt2['old']!=alt2['new']
R['derivation3_population_control'] = {
    'differing_survivor_gives_underdetermination':underdetermined,
    'same_aspect_alternative_disagrees_on_history':aspect_rules_out_alternative,
    'unseen_pair_alone_proves_underdetermination':False,
    'interpretation': 'The attachment’s population qualification is load-bearing.'
}

# 9. Independent exhaustive checks of the finite monotone support theorems.
def powerset(xs):
    return {frozenset(c) for r in range(len(xs)+1) for c in combinations(xs,r)}
def support_check(n):
    gamma=frozenset(range(n)); universal=powerset(gamma); failures=[]
    for mask in range(1<<len(universal)):
        S={u for i,u in enumerate(universal) if mask>>i & 1}
        if gamma not in S: continue
        if not all(v in S for u in S for v in universal if u <= v): continue
        mins={u for u in S if not any(v<u for v in S)}
        critical={k for k in gamma if any(w in S and w-frozenset([k]) not in S for w in S)}
        union_min=set().union(*mins) if mins else set()
        if critical!=union_min: failures.append('finite_monotone')
        indispensable={k for k in gamma if gamma-frozenset([k]) not in S}
        inter_min=set.intersection(*map(set,mins)) if mins else set()
        if indispensable!=inter_min: failures.append('indispensable')
        for K in powerset(gamma)-{frozenset()}:
            lhs=gamma in S and gamma-K not in S
            rhs=all(bool(K & m) for m in mins)
            if lhs!=rhs: failures.append('critical_block')
    return failures
support_failures={n:support_check(n) for n in range(1,5)}
R['finite_support_theorems_exhaustive'] = {
    'n_range':[1,4], 'failures':support_failures,
    'all_checked_cases_pass':all(not x for x in support_failures.values())
}

OUT.write_text(json.dumps(R,indent=2,sort_keys=True))
print(json.dumps(R,indent=2,sort_keys=True))

# Deliberate acceptance criteria for the review.
assert R['literal_kind_nonbijective']['forward_f1_holds']
assert not R['literal_kind_nonbijective']['literal_equivalence_claim_survives']
assert not R['literal_composition_with_assembly_background']['unconditional_composition_survives']
assert not R['question_padding_gate_control']['s07_style_gate_rejects_padding']
assert not R['I2_empty_domain']['unqualified_total_Y_reading_survives']
assert R['CT2_empty_domain_control']['CT2_equivalence_holds']
assert R['FS_uncovered_region']['failure_at_uncovered_pair']
assert R['noncircularity_two_clause_control']['whole_CFS_noncircular_clause_rejects']
assert R['derivation3_population_control']['differing_survivor_gives_underdetermination']
assert R['finite_support_theorems_exhaustive']['all_checked_cases_pass']
