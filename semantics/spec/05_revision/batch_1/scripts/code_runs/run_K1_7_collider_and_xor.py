"""K1.7: the unmodified Collider Trap and the XOR witness through derive_roles, both modes.

LLM-assisted. Calls build_collider_trap() and build_xor_masker() of tests/fable_harness/witness_builders.py
with the contract the builder returns, in both modes with the default masking switch, and in addition with the
masking switch off (use_interventional_masking=False) as W4-06 does.
"""
import cr_common  # noqa: F401
from cr_common import MODES, show_roles

from fable_harness.kernel import derive_roles, validate_static_and_algebra
from tests.fable_harness.witness_builders import build_collider_trap, build_xor_masker

for name, builder in (("Collider Trap", build_collider_trap), ("XOR witness", build_xor_masker)):
    org, contract = builder()
    co = validate_static_and_algebra(org)
    print(f"\n##### {name}; contract={contract}")
    for mode in MODES:
        print(f"\n=== {name}, mode {mode}, default masking switch ===")
        show_roles(derive_roles(co, contract, cfs_semantics_mode=mode), mode)
    for mode in MODES:
        print(f"\n=== {name}, mode {mode}, use_interventional_masking=False ===")
        show_roles(derive_roles(co, contract, cfs_semantics_mode=mode, use_interventional_masking=False), mode + " none")
