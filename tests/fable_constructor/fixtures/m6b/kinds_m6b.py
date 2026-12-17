"""The line kinds of a world statement (10_m6b_separating_world_search_specification.md, decision 16), read from the
parsed content lang_m2, lang_m4 and lang_m6 file. A kind names what a line is about, not its values or allele names.

Fixture code. Writer: the M6b build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

BLENDING = {"heredity", "trait", "survive trait", "start dist", "run"}
ONE_LOCUS = {"heredity", "locus#1", "per-organism", "survive hom@1", "survive het@1", "pass het@1", "start allele", "run"}
L2 = ONE_LOCUS | BLENDING
L3_ADDS = {"locus#2", "survive hom@2", "survive het@2", "survive-across-loci", "recombine", "start haplotype"}
L3 = L2 | L3_ADDS


def _zyg(g: str) -> str:
    return "hom" if len(g) == 2 and g[0] == g[1] else "het"


def kinds(content: dict) -> set[str]:
    if content.get("heredity") == "blending":
        out = {"heredity", "run"}
        if content.get("trait"):
            out.add("trait")
        if content.get("survive_trait"):
            out.add("survive trait")
        if content.get("start_dist"):
            out.add("start dist")
        return out
    out = {"heredity", "run"}
    if content.get("per_organism") is not None:
        out.add("per-organism")
    if "loci" in content:                               # two-locus (L3)
        for k, _ in enumerate(content["loci"], start=1):
            out.add(f"locus#{k}")
        names = [n for n, _ in content["loci"]]
        for locus, gs in content["survive"].items():
            k = names.index(locus) + 1
            for g in gs:
                out.add(f"survive {_zyg(g)}@{k}")
        if content.get("across"):
            out.add("survive-across-loci")
        if content.get("recombine"):
            out.add("recombine")
        if content.get("start"):
            out.add("start haplotype")
        if content.get("pass"):
            out.add("pass het@1")
        return out
    out.add("locus#1")
    for g in content["survive"]:
        out.add(f"survive {_zyg(g)}@1")
    for g in content.get("pass", {}):
        out.add(f"pass {_zyg(g)}@1")
    if content.get("start"):
        out.add("start allele")
    return out
