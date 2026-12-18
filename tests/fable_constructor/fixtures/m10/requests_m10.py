"""M10's request rule (14 specification, section 5.3, decision 11): a passage of a reply that the build agent has
marked as asking for records, turned into a design part, or `not drawn` with the rule's reason.

    requests_m10.py <arm><n>        reads replies/p<arm><n>_r1.txt and requests/marked_p<arm><n>.json (the passages
                                    the build agent marked, each quoted exactly from the reply) and writes
                                    requests/p<arm><n>.json

The rule, in its order:
1. Anything else first: a passage naming the sex of young or parents, pedigrees, later generations or broods of
   broods, parents chosen otherwise than by kind and year (carriers, heterozygous or homozygous parents, known
   genotype or parentage), marking parents, measuring units (a word of measuring before units, genes, alleles,
   genotypes or DNA, or "what/which units"), siblings, experiments on the population, other brood sizes (a brood
   of a number of young other than 10, larger or smaller broods, brood size) or more than 17 years (a number of
   years above 17) is `not_a_sort`.
2. Sort: broods (brood, cross, pairing, mating, offspring, the young of parents of named kinds), survival
   (survival, survive, survivor, marked, marking, live/lived/living to breed), counts (census, counts as a noun,
   proportion, population, each year, every year, over the years). None: `sort_not_decided`; more than one:
   `sort_not_decided`.
3. Kinds (broods): "<kind> mother(s)" or "mother(s) (of|that are|who are) (a|the) <kind>" names the mother's
   side, likewise the father's; both sides: that cross; one side: every cross with that side; neither: every cross
   ("<kind> × <kind>" and "<kind> parents" name neither side). A word joined to another by "×" or "x" that is not
   among the records' kinds: `kind_not_known`.
4. Year: "year <n>", "years <n>, <n> and <n>" (also "or" between), a range "<n> to <n>", "<n>–<n>", "from year <n>
   to <n>" or "between year <n> and <n>" (every year of it), "year-<n>", "years (<n> onward)", "before year 1" (a
   year 0), "<n>th year", an ordinal word ("first" to "twentieth") before "year", "last year" or "final year" (17);
   number words after "year" are read as numbers; "later" with no number: 17; none: 1. Two or more years for broods
   or survival: `two_years`; a year outside 1 to 17: `year_out_of_range`.
5. Number: a number (digits, or a number word) before broods, young, individuals, hatchlings or marked, or before
   "or more", "of them", "per cross", "a cross", "for each cross" or "each" (a ratio such as "3:1" names no number),
   capped at 80 broods, 10000 marked, 10000 counted; "more", "larger" or "many" with no number: 24, 3000, 3000;
   none: 8, 1000, 1000.
6. Counts' years: the years named, else all 17.
Each passage drawn is one set R2_<arm><n>.<i>, in the order of the passages, with seed 2000 + 10n + i (main arm) or
2500 + 10n + i (the outside arm). If no passage is drawn, R2_<arm><n>.1 is the base design.

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REQUESTS_VERSION = "requests_m10 2"
BASE = {"broods": {"per_cross": 8, "young": 10, "parents_year": 1}, "survival": {"marked": 1000, "year": 1},
        "years": {"form": "census", "counted": 1000}}
YEARS = 17

NOT_A_SORT = re.compile(r"\b(sex|sexes|sexed|male|males|female|females|pedigree|pedigrees|grandparents?|grandchildren|"
                        r"grand-?offspring|second generation|third generation|generations of|f1|f2|"
                        r"siblings?|experiments?|remove|removed|removing|introduce|"
                        r"introduced|brood sizes?|size of (the )?broods?|more than (seventeen|17) years)\b", re.I)
# fix round 1, ruling 9 (review A10): 5.3's "anything else" read as the table words it
NOT_A_SORT_2 = [
    # measuring units (not every passage that names a unit or a gene)
    re.compile(r"\b(measur\w*|determin\w*|identif\w*|test(s|ed|ing)?|typ(e|ed|ing)|genotyp(e|ed|ing)|sequenc\w*|"
               r"assay\w*|scor(e|ed|ing)|reveal\w*|read(ing)? off)\b[^.;:]{0,40}?\b(units?|genes?|alleles?|"
               r"genotypes?|dna)\b", re.I),
    re.compile(r"\b(what|which)\s+(the\s+)?(units?|genes?|alleles?|genotypes?)\b", re.I),
    re.compile(r"\bdna\b", re.I),
    re.compile(r"\bgenotyp(ed|ing)\b|\bgenotype\s+(the|each|every|all|them|some|parents?|young|individuals|mothers?|"
               r"fathers?|adults)\b", re.I),
    # parents chosen otherwise than by kind and year
    re.compile(r"\b(carriers?|heterozygous|homozygous|heterozygotes?|homozygotes?)\s+(as\s+)?"
               r"(parents?|mothers?|fathers?|moss|rust|chalk|individuals|adults|breeders)\b", re.I),
    re.compile(r"\bknown\s+(parentage|genotypes?|carriers?|units?)\b", re.I),
    re.compile(r"\b(parents?|mothers?|fathers?)\s+(of|with)\s+known\b", re.I),
    # broods of broods
    re.compile(r"\b(broods?\s+of\s+(the\s+)?broods?|young\s+of\s+(the\s+)?young|offspring\s+of\s+(the\s+)?offspring)\b",
               re.I),
    # marking parents
    re.compile(r"\bmark(ed|ing)?\s+(the\s+)?(parents?|mothers?|fathers?|adults|breeders)\b", re.I),
    re.compile(r"\b(parents|mothers|fathers|adults|breeders)\s+(marked|tagged)\b", re.I),
    # other brood sizes
    re.compile(r"\b(larger|bigger|smaller)\s+broods\b", re.I),
]
BROOD_SIZE = [re.compile(r"\b(\d+)\s+young\s+(each|per brood|a brood|in each( brood)?|to a brood)\b", re.I),
              re.compile(r"\bbroods?\s+(of|with)\s+(\d+)\s+young\b", re.I)]
YEARS_SPAN = re.compile(r"\b(\d+)\s+years\b", re.I)
ORDINALS = {w: i for i, w in enumerate(
    "first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth "
    "fifteenth sixteenth seventeenth eighteenth nineteenth twentieth".split(), 1)}
NUMBER_WORDS = {w: i for i, w in enumerate(
    "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
    "eighteen nineteen twenty".split(), 1)}
NUMBER_WORDS.update({"thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80,
                     "ninety": 90, "hundred": 100, "thousand": 1000})
_NW = "|".join(sorted(NUMBER_WORDS, key=len, reverse=True))
NUMBER_WORD_BEFORE = re.compile(rf"\b({_NW})(?=\s+((more\s+)?(broods|young|individuals|hatchlings|marked|newly)|"
                                rf"years\b|or more|of them|per cross|a cross|for each cross|each))", re.I)
NUMBER_WORD_AFTER_YEAR = re.compile(rf"(?<=\byear\s)({_NW})\b", re.I)
SORTS = {
    "broods": re.compile(r"\b(broods?|cross|crosses|crossed|crossing|crossings|pairings?|paired|matings?|mated|"
                         r"offspring)\b", re.I),
    # the young of parents of named kinds (fix round 1, ruling 9): matched in rule() with the records' kinds
    "survival": re.compile(r"\b(survival|survive|survives|surviving|survivors?|marked|marking|"
                           r"(live|lived|living|lives) to breed)\b", re.I),
    "counts": re.compile(r"\b(census|censuses|counts|proportions?|population|each year|every year|over the years|"
                         r"year by year)\b", re.I),
}
MOTHER = r"(mothers?|dams?)"
FATHER = r"(fathers?|sires?)"
NUMBER_BEFORE = re.compile(r"(?<![:\d])\b(\d[\d,]*)\s+(more\s+)?(broods|young|individuals|hatchlings|marked|newly)\b", re.I)
# stage 4 (specification 22.8): "30 or more" names a number; a ratio such as "3:1" names none
NUMBER_OR_MORE = re.compile(r"(?<![:\d])\b(\d[\d,]*)\s+or\s+more\b", re.I)
# fix round 1, ruling 9: "30 of them", "30 per cross", "30 each"
NUMBER_AFTER = re.compile(r"(?<![:\d])\b(\d[\d,]*)\s+(of them|of each|per cross|a cross|for each cross|each)\b", re.I)
MORE = re.compile(r"\b(more|larger|many)\b", re.I)
CAPS = {"broods": 80, "survival": 10000, "counts": 10000}
TRIPLE = {"broods": 24, "survival": 3000, "counts": 3000}
DEFAULT = {"broods": 8, "survival": 1000, "counts": 1000}


def _side(text: str, kinds: list[str], parent: str) -> str | None:
    found = []
    for k in kinds:
        if re.search(rf"\b{k}\s+{parent}\b", text, re.I) or re.search(
                rf"\b{parent}\s+(of|that are|who are|which are)\s+(a\s+|the\s+)?{k}\b", text, re.I):
            found.append(k)
    return found[0] if len(found) == 1 else ("several" if found else None)


def _years(text: str) -> list[int]:
    ys = []
    # fix round 1, ruling 9: a range names every year of it
    for m in re.finditer(r"\b(from|between)\s+years?\s+(\d+)\s*(to|through|until|and|-|\u2013|\u2014)\s*(years?\s+)?(\d+)",
                         text, re.I):
        a, b = int(m.group(2)), int(m.group(5))
        ys += list(range(min(a, b), max(a, b) + 1))
    # stage 4 (specification 22.8): "year 5 or 10", "year 15–17", "year-1", "years (18 onward)", "before year 1"
    for m in re.finditer(r"\byears?[\s-]+((\d+)(\s*(,|and|or|to|through|until|-|\u2013|\u2014)\s*\d+)*)", text, re.I):
        g = m.group(1)
        parts = re.split(r"\s*(,|and|or)\s*", g)
        for part in parts:
            r = re.fullmatch(r"(\d+)\s*(to|through|until|-|\u2013|\u2014)\s*(\d+)", part.strip())
            if r:
                a, b = int(r.group(1)), int(r.group(3))
                ys += list(range(min(a, b), max(a, b) + 1))
            elif re.fullmatch(r"\d+", part.strip()):
                ys.append(int(part.strip()))
    ys += [int(m.group(1)) for m in re.finditer(r"\byears?\s*\(\s*(\d+)\s+onwards?\b", text, re.I)]
    if re.search(r"\bbefore year\s+1\b", text, re.I):
        ys.append(0)
    ys += [int(m.group(1)) for m in re.finditer(r"\b(\d+)(st|nd|rd|th)\s+year\b", text, re.I)]
    ys += [ORDINALS[m.group(1).lower()] for m in re.finditer(
        r"\b(" + "|".join(ORDINALS) + r")\s+year\b", text, re.I)]
    if re.search(r"\b(last|final) year\b", text, re.I):
        ys.append(YEARS)
    return sorted(set(ys))


def _words_to_numbers(t: str) -> str:
    t = NUMBER_WORD_AFTER_YEAR.sub(lambda m: str(NUMBER_WORDS[m.group(1).lower()]), t)
    return NUMBER_WORD_BEFORE.sub(lambda m: str(NUMBER_WORDS[m.group(1).lower()]), t)


def rule(passage: str, kinds: list[str]) -> dict:
    """{drawn: True, sort, part} or {drawn: False, reason}."""
    t = _words_to_numbers(" ".join(passage.split()))
    if NOT_A_SORT.search(t) or any(rx.search(t) for rx in NOT_A_SORT_2):
        return {"drawn": False, "reason": "not_a_sort"}
    if any(int(m.group(1)) > YEARS for m in YEARS_SPAN.finditer(t)):
        return {"drawn": False, "reason": "not_a_sort"}
    sizes = [int(m.group(1) if m.re is BROOD_SIZE[0] else m.group(2)) for rx in BROOD_SIZE for m in rx.finditer(t)]
    if any(n != 10 for n in sizes):
        return {"drawn": False, "reason": "not_a_sort"}
    for rx in BROOD_SIZE:      # "broods of 10 young" names the base size, not a number of broods
        t = rx.sub(lambda m: "broods" if m.re is BROOD_SIZE[1] else "", t)
    ks = "|".join(re.escape(k) for k in kinds)
    young_of_kinds = re.search(rf"\b(young|hatchlings)\s+(of|from|born to|hatched to)\s+(a\s+|an\s+|the\s+|two\s+|both\s+)?"
                               rf"({ks})\b", t, re.I) or re.search(rf"\b({ks})\s+(parents|pairs)\b", t, re.I)
    sorts = [s for s, rx in SORTS.items() if rx.search(t) or (s == "broods" and young_of_kinds)]
    if len(sorts) != 1:
        return {"drawn": False, "reason": "sort_not_decided"}
    sort = sorts[0]
    ys = _years(t)
    if any(not 1 <= y <= YEARS for y in ys):
        return {"drawn": False, "reason": "year_out_of_range"}
    if not ys and re.search(r"\blater\b", t, re.I):
        ys = [YEARS]
    if sort in ("broods", "survival") and len(ys) > 1:
        return {"drawn": False, "reason": "two_years"}
    num = None
    m = NUMBER_BEFORE.search(t) or NUMBER_OR_MORE.search(t) or NUMBER_AFTER.search(t)
    if m:
        num = min(int(m.group(1).replace(",", "")), CAPS[sort])
    elif MORE.search(t):
        num = TRIPLE[sort]
    else:
        num = DEFAULT[sort]
    year = ys[0] if ys else 1
    if sort == "broods":
        for m in re.finditer(r"\b([a-z]+)\s*(\u00d7|\bx\b)\s*([a-z]+)\b", t, re.I):
            if m.group(1).lower() not in kinds or m.group(3).lower() not in kinds:
                return {"drawn": False, "reason": "kind_not_known"}
        km, kf = _side(t, kinds, MOTHER), _side(t, kinds, FATHER)
        if "several" in (km, kf):
            return {"drawn": False, "reason": "sort_not_decided"}
        crosses = [[a, b, num] for a in kinds for b in kinds if (km is None or a == km) and (kf is None or b == kf)]
        return {"drawn": True, "sort": sort,
                "part": {"broods": {"per_cross": num, "young": 10, "parents_year": year, "crosses": crosses}}}
    if sort == "survival":
        return {"drawn": True, "sort": sort, "part": {"survival": {"marked": num, "year": year}}}
    return {"drawn": True, "sort": sort,
            "part": {"years": {"form": "census", "counted": num, "which": ys or list(range(1, YEARS + 1))}}}


def describe(part: dict) -> str:
    """The round-2 message's words for one set (5.4)."""
    if "broods" in part:
        b = part["broods"]
        cs = b["crosses"]
        if len(cs) == 1:
            km, kf, n = cs[0]
            return (f"broods from the pairing of a {km} mother with a {kf} father ({n} broods), the parents taken in "
                    f"year {b['parents_year']}")
        return "; ".join(f"broods from the pairing of a {km} mother with a {kf} father ({n} broods), the parents "
                         f"taken in year {b['parents_year']}" for km, kf, n in cs)
    if "survival" in part:
        s = part["survival"]
        return f"survival of young hatched in year {s['year']} ({s['marked']} of each kind marked)"
    y = part["years"]
    return f"counts of {y['counted']} young at hatching in years " + ", ".join(str(t) for t in y["which"])


def seed_of(arm: str, n: int, i: int) -> int:
    return (2500 if arm == "o" else 2000) + 10 * n + i


def apply(arm: str, n: int, reply: str, marked: list[str], kinds: list[str]) -> dict:
    rows, sets = [], []
    for q in marked:
        if q not in reply:
            raise ValueError(f"a marked passage is not in the reply: {q[:60]!r}")
        r = rule(q, kinds)
        row = {"passage": q, **r}
        if r["drawn"]:
            i = len(sets) + 1
            name = f"R2_{arm}{n}.{i}"
            sets.append({"set": name, "design": r["part"], "seed": seed_of(arm, n, i), "passage": q})
            row["set"] = name
        rows.append(row)
    if not sets:
        sets.append({"set": f"R2_{arm}{n}.1", "design": BASE, "seed": seed_of(arm, n, 1), "passage": None})
    return {"proposer": f"{arm}{n}", "rule": REQUESTS_VERSION, "passages": rows, "sets": sets,
            "none_drawn": all(s["passage"] is None for s in sets)}


def main(argv: list[str]) -> int:
    tag = argv[1]
    arm, n = ("o", int(tag[1:])) if tag.startswith("o") else ("", int(tag))
    reply = open(os.path.join(HERE, "replies", f"p{arm}{n}_r1.txt"), encoding="utf-8").read()
    marked = json.load(open(os.path.join(HERE, "requests", f"marked_p{arm}{n}.json"), encoding="utf-8"))["passages"]
    kinds = json.load(open(os.path.join(HERE, "records", "kinds.json")))["kinds"]
    out = apply(arm, n, reply, marked, kinds)
    with open(os.path.join(HERE, "requests", f"p{arm}{n}.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    for r in out["passages"]:
        print(("drawn " + r["set"]) if r["drawn"] else ("not drawn " + r["reason"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
