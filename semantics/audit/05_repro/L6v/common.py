import itertools, random, sys, time
import z3
from fable_harness.ir import (OrganizationIR, PortDecl, CompDecl, EditDecl, EditIdentityTag,
    RelationEntry, FullRel, BoolSort, IntRangeSort, EnumSort, FiniteSetSort, RealSort, IntSort)
from fable_harness.kernel import CompiledOrg

def make_co(port_specs, ctx=None):
    ports = [PortDecl(port_id=pid, sort=s) for pid, s in port_specs]
    org = OrganizationIR(
        org_id="fz",
        ports=ports,
        components=[CompDecl(comp_id="c", footprint=[p for p, _ in port_specs])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    return CompiledOrg(org, ctx=ctx)
