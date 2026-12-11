"""K2.9: derive_roles on the composite case of script claim K1a (b2_roles_composites_assigns.py), written
with a composite tag.

K1 (from batch 1's last sceptic): Boolean ports u, v, w. Components cu (assigns u, free), cv (assigns v, free),
cw (assigns w, relation w = 0 only). Edits: a_u sets u=1 (replaces cu); a_m sets v=0 (replaces cv); s_w sets
w=0 (replaces cw); k_comp is a composite that sets u=1, v=0 AND w=1 (replaces cu, cv and cw), which is the
'composite that also sets w' of claim K1a. The compose table sends a_u with a_m to k_comp. One boundary b0,
contract C = {1, a_u, a_m, s_w, k_comp} at b0.
  Run A: that case as the script states it. Hand-off expectation: the kernel reads the union of the sub-edits,
         so it gives W2.4's verdict (not the draft's words, which give (u,w) downstream).
  Run B (extra): the same organization with a composite that sets exactly u=1 and v=0 (the union of a_u and
         a_m), which is the form W2.4 allows. The tag of k_comp is a composite of the two port_set tags.
  Run C (extra): K1c, a contract holding every holding and union composite (a_u, a_u0, a_m, a_m1, s_w and the
         four union composites).
The IR has no 'unknown' role field, so only presence or absence in each list can be read. The kernel lists
the pair (w, u) for 'w is downstream of u'. Both modes.
LLM-assisted.
"""
from k2_common import banner, MODES

from fable_harness.ir import (
    BoolSort, CompDecl, ComposeEntry, EditCompositeTag, EditDecl, EditIdentityTag, EditPortSetTag,
    ExtRel, FullRel, OrganizationIR, PortDecl, RelationEntry, SymFiniteRel, bool_val, eq_const_dag,
)
from fable_harness.kernel import derive_roles, validate_static_and_algebra

B = "b0"


def ps(port, comp, val):
    return EditPortSetTag(kind="port_set", port_id=port, assigned_comp_id=comp, target_values=[bool_val(val)])


def eqc(comp, edit, port, val):
    return RelationEntry(comp_id=comp, edit_id=edit, boundary_id=B,
                         spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(port, val)))


def build(composite_sets_w: bool, full_contract: bool):
    edits = [EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
             EditDecl(edit_id="a_u", repl=["cu"], edit_tag=ps("u", "cu", True)),
             EditDecl(edit_id="a_m", repl=["cv"], edit_tag=ps("v", "cv", False)),
             EditDecl(edit_id="s_w", repl=["cw"], edit_tag=ps("w", "cw", False))]
    rels = [RelationEntry(comp_id="cu", edit_id="1", boundary_id=B, spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cv", edit_id="1", boundary_id=B, spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cw", edit_id="1", boundary_id=B, spec=ExtRel(kind="ext_rel", rows=[[bool_val(False)]])),
            eqc("cu", "a_u", "u", True), eqc("cv", "a_m", "v", False), eqc("cw", "s_w", "w", False)]
    compose = []
    pairs = [("1", B), ("a_u", B), ("a_m", B), ("s_w", B)]
    if not full_contract:
        subs = [ps("u", "cu", True), ps("v", "cv", False)]
        repl = ["cu", "cv"]
        rels += [eqc("cu", "k_comp", "u", True), eqc("cv", "k_comp", "v", False)]
        if composite_sets_w:
            subs.append(ps("w", "cw", True))
            repl.append("cw")
            rels.append(eqc("cw", "k_comp", "w", True))
        edits.append(EditDecl(edit_id="k_comp", repl=repl, edit_tag=EditCompositeTag(kind="composite", sub_tags=subs)))
        compose += [ComposeEntry(second_edit="a_u", first_edit="a_m", result_edit="k_comp"),
                    ComposeEntry(second_edit="a_m", first_edit="a_u", result_edit="k_comp")]
        pairs.append(("k_comp", B))
    else:
        edits += [EditDecl(edit_id="a_u0", repl=["cu"], edit_tag=ps("u", "cu", False)),
                  EditDecl(edit_id="a_m1", repl=["cv"], edit_tag=ps("v", "cv", True))]
        rels += [eqc("cu", "a_u0", "u", False), eqc("cv", "a_m1", "v", True)]
        pairs += [("a_u0", B), ("a_m1", B)]
        for au, uv in (("a_u", True), ("a_u0", False)):
            for am, vv in (("a_m", False), ("a_m1", True)):
                cid = f"{au}*{am}"
                edits.append(EditDecl(edit_id=cid, repl=["cu", "cv"], edit_tag=EditCompositeTag(
                    kind="composite", sub_tags=[ps("u", "cu", uv), ps("v", "cv", vv)])))
                rels += [eqc("cu", cid, "u", uv), eqc("cv", cid, "v", vv)]
                compose += [ComposeEntry(second_edit=au, first_edit=am, result_edit=cid),
                            ComposeEntry(second_edit=am, first_edit=au, result_edit=cid)]
                pairs.append((cid, B))
    org = OrganizationIR(
        org_id="K1", ports=[PortDecl(port_id=p, sort=BoolSort(kind="bool")) for p in "uvw"],
        components=[CompDecl(comp_id="cu", footprint=["u"]), CompDecl(comp_id="cv", footprint=["v"]),
                    CompDecl(comp_id="cw", footprint=["w"])],
        boundaries=[B], identity_edit="1", edits=edits, compose_table=compose, relations=rels)
    return org, pairs


cases = [("Run A: composite sets u=1, v=0 and w=1 (K1a as stated)", True, False),
         ("Run B (extra): composite sets exactly u=1 and v=0 (the union)", False, False),
         ("Run C (extra): K1c, full contract of holdings and union composites", False, True)]
for label, sets_w, full in cases:
    banner(label)
    org, pairs = build(sets_w, full)
    print("contract:", [p[0] for p in pairs])
    print("composite tag:", [e.edit_tag.model_dump(mode="json") for e in org.edits if e.edit_id == "k_comp"])
    for mode in MODES:
        try:
            co = validate_static_and_algebra(org)
            r = derive_roles(co, pairs, cfs_semantics_mode=mode)
            print(f"[{mode}] DerivedRolesResult: {r.model_dump(mode='json')}")
            # the kernel's pair (w, u) means: w is downstream of u (roles.py line 3643, test line 1296)
            print(f"[{mode}] w downstream of u, i.e. ('w','u') listed: {('w','u') in [tuple(x) for x in r.downstream]}")
        except Exception as exc:
            print(f"[{mode}] RAISED {type(exc).__name__}: {exc}")
