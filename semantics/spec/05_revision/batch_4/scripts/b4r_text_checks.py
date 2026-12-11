r"""Batch 4 repair round: textual checks of the repaired amendments on the candidate draft.

Bears on: findings C-02, C-06, C-07, C-10, C-13, N4-07 and the sceptic's conflicts with the
unchanged text; rulings 3, 4, 7, 8 and 10 of batch 4; amendments 4.13, 4.18, 4.20, 4.31,
4.32, 4.39, 4.49, 4.51, 4.55, 4.59, 4.62 to 4.65. LLM-assisted.

Reads the candidate draft
.superpowers/audit/2026-12-10-revision/revision/batch_4/candidate/cfs_revision_draft.md
(path relative to the repository root; pass another path as the first argument).

Part 1 (ruling 7) searches every line of the theory (draft lines 13 on) for the words
declared, declare(s), stated, states, specified, supplied and supplies, and checks that each
such line has a disposition in the table below: where the input it names is listed (draft
line 712 or 714, or an index at line 716), or why it names no input of a claim. A line with
no disposition is reported and fails the check, so a later edit that adds such a word is
caught. Part 2 checks the sentences the sceptic found in conflict.
Each claim is printed on one line; the script exits 0 only if all hold. A plain run takes
well under a second.
"""
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else \
    ".superpowers/audit/2026-12-10-revision/revision/batch_4/candidate/cfs_revision_draft.md"
L = open(PATH, encoding="utf-8").read().split("\n")

ORG = "organization data (Part II), missing as an unsupplied component relation (line 714)"
IDX = "a declared index (line 716)"
NOT = "names no input of a claim (ordinary verb, physical states, or the text's own statement)"
DISPOSITION = {
    33: NOT, 45: "listed at 712 (last item: probability of truth, merit function, measure of worth)",
    51: IDX, 55: NOT, 57: NOT + "; declared background is " + ORG, 63: "contract and scope: index, and 712",
    71: "the normative relation, a primitive (line 708)", 81: NOT, 111: ORG, 115: ORG, 125: ORG,
    127: ORG, 129: ORG, 133: "contract pairs: index", 135: "contract pairs: index", 144: ORG,
    191: "the query, data of the question (Part III)", 197: ORG + "; setting: " + IDX,
    207: "contract: " + IDX, 209: NOT, 213: "scope: 712", 215: "scope: 712",
    219: "scope and appropriateness: 712; admitted changes: 714", 246: ORG,
    248: "map class and restriction: 712; unsupplied class: 714", 252: ORG,
    262: "candidate population and its fixing: 712", 268: NOT + " (the Declared clause)",
    276: "history record; boundary: 712", 282: "history record of a construction", 284: "the physical module",
    297: "contract: " + IDX, 299: "interpretation: 712", 303: "standard: 714",
    305: "what a carrier was produced to be: 712", 311: NOT, 313: "the physical module; boundary: 712",
    317: "contract: " + IDX, 323: "contract: " + IDX, 330: ORG, 336: ORG, 342: ORG,
    354: "grain: " + IDX, 356: "contract and scope: index, 712", 362: "restatement judgment: 712",
    366: "restatement judgment: 712", 378: ORG, 382: NOT, 386: "standard: 714", 396: "standard: 714",
    419: "family of variations: 712", 449: NOT, 451: "restatement judgment: 712",
    453: "measure over admitted states: 714", 457: NOT, 463: "measure over admitted states: 714",
    471: NOT, 496: "standard: 714", 500: "convention of a declared recoding: 712",
    508: "contrasts of an active route: 712", 516: NOT, 522: NOT, 524: "resources: 712", 526: NOT,
    532: "standing inputs: 712; setting: " + IDX, 540: "shared-origin relation and grain: 712",
    542: "part of a receipt's derivation tree (Part IX)", 544: "setting: " + IDX,
    549: "use task and integration judgment: 712", 551: "setting: " + IDX, 578: NOT,
    580: "boundary and resource contract: 712", 584: "recognized-difficulty judgment: 712",
    595: "obligations: 712", 597: NOT, 612: "boundary: 712; the organizations stated with it",
    614: "the normative relation, a primitive (line 708)", 626: "the normative relation, a primitive (line 708)",
    632: NOT, 634: "the physical module; grain and boundary: index, 712",
    638: "restriction: 712; unsupplied class: 714", 646: NOT, 648: "input domain: 712",
    650: "boundary and continuity: 712", 656: "starting configurations: 712",
    664: "resource contract: 712", 666: "setting: " + IDX + "; boundary: 712",
    668: "candidate population: 712", 683: NOT,
    687: "not listed: the explanatory contents and challenges are indexed by the physical module",
    699: "resource contract: 712", 712: "the list", 714: "the list and the rule", 716: "the indices",
    718: "the dependence order", 727: "restatement judgment: 712", 731: ORG, 742: "Part XII: 638, 714",
    744: NOT, 756: ORG, 758: ORG, 765: ORG, 767: NOT, 769: ORG, 773: ORG, 785: ORG,
    789: "population restriction: 712", 793: "contract: " + IDX, 795: "contract: " + IDX,
    797: "contract: " + IDX, 803: "map class and interpretation: 712", 809: "Derivation 6",
    825: "reference to the declared inputs", 827: "resources: 712",
    835: "the episode's own declarations (Derivation 10)", 837: "the episode's own declarations",
    841: "the episode's own declarations", 843: "the episode's own declarations",
    854: "contract: " + IDX, 863: ORG, 878: ORG, 882: NOT,
}

results = []


def claim(text, ok):
    results.append(ok)
    print(("HOLDS   " if ok else "FAILS   ") + text)


WORDS = re.compile(r"\b(declared|declares|declare|stated|states|specified|supplied|supplies)\b", re.I)
hits = [i for i, l in enumerate(L, 1) if i >= 13 and WORDS.search(l)]
missing = [i for i in hits if i not in DISPOSITION]
claim(f"ruling 7: {len(hits)} lines of the theory use the words searched, and every one has a "
      f"disposition (lines without one: {missing})", not missing)
print("        lines whose input is listed at 712: " +
      ", ".join(str(i) for i in hits if "712" in DISPOSITION.get(i, "")))

D = {n: L[n - 1] for n in range(1, len(L) + 1)}
for words, n in [("the convention of a declared recoding", 712), ("the contrasts under which an active route is read", 712),
                 ("the use task of a deployment claim", 712), ("integrated into problem-directed activity (Part X)", 712),
                 ("contains a recognized difficulty (Part X)", 712), ("independently specified input domain", 712),
                 ("independently specified starting configurations", 712), ("a probability of truth, a merit function", 712)]:
    claim(f"ruling 7: draft line {n} lists '{words}'", words in D[n])
claim("ruling 7: draft line 712 no longer calls the list complete", "complete list" not in D[712])
claim("ruling 7: draft line 712 says an input another Part names as declared is read by the rule",
      "is an input of that claim as the listed ones are" in D[712])
claim("ruling 4(e): draft line 712 lists no record of an institutional attribution",
      "record of the organizations" not in D[712])
claim("ruling 3: draft line 549 makes the integration judgment a declared input and drops the "
      "reference to Derivation 6", "declared input of a deployment claim" in D[549] and "(Derivation 6)" not in D[549])
claim("ruling 3: draft line 584 makes the recognized-difficulty judgment a declared input",
      "declared input of a claim that reads a complete critical episode" in D[584])
claim("ruling 3: draft line 718 places the use task, the integration judgment and the "
      "recognized-difficulty judgment", "the declared use task and the declared judgment that the representation is integrated" in D[718]
      and "declared judgment that it contains a recognized difficulty" in D[718])
claim("ruling 3: Derivation 6's claim (draft line 809) is not narrowed",
      D[809].startswith("**Claim.** Every predicate in Parts II–XIII is defined from"))
claim("ruling 3: Derivation 10's step to (EK) (draft line 843) states both judgments as hypotheses",
      "is a difficulty the episode recognizes" in D[843] and "integrated into the problem-directed activity" in D[843])
claim("ruling 8: draft line 540 no longer says that shared origin changes no verdict, and names "
      "the reliability leaf of line 538", "changes no verdict" not in D[540] and "held independently of the received claim" in D[540]
      and "held independently of the received claim" in D[538])
claim("ruling 8: draft line 718 places the shared-origin relation under the usability of a receipt",
      "usability of a receipt depends on histories and on the declared shared-origin relation" in D[718])
claim("ruling 8: draft line 280 points at the shared-origin relation", "(shared origin, Part IX)" in D[280])
claim("ruling 4: draft line 612 speaks of no record of the attribution, and states the three cases",
      "record of the attribution" not in D[612] and "unsupplied part of the institution's organization" in D[612]
      and "Where all five are stated" in D[612] and "stated to be absent" in D[612])
claim("ruling 10: draft line 652 attributes group capability as owned capability, which line 654 defines",
      "only as owned capability under its boundary" in D[652] and D[654].startswith("**Owned capability.**"))
claim("ruling 10: draft line 742 states the final presenter's attribution in the words of line 582",
      "does not inherit ownership of every contribution it reports" in D[742]
      and "does not inherit ownership of every contribution it reports" in D[582])
claim("ruling 10: draft line 803 no longer says that every representation claim declares its class",
      "as every representation claim does" not in D[803])
claim("ruling 10: draft line 522 no longer uses 'role bindings' or 'take those roles'",
      "role bindings" not in D[522] and "take those roles" not in D[522])
claim("ruling 10: draft line 608 requires the route to run through the carrier's representation of c",
      "runs through the representation of \\(c\\) by the carrier" in D[608])
claim("ruling 10: draft line 843 names the carrier by a letter other than o, the obligation of (EK)",
      "\\(o\\)" not in D[843] and "\\exists o\\in O_{\\mathrm{ep}}" in D[601])
claim("ruling 10: draft line 595's third attribution points at ProducesVia",
      "(\\(\\operatorname{ProducesVia}\\), below)" in D[595])
claim("ruling 9: draft line 197 says how a port factor held fixed is marked, with no new marking",
      "a port that no component assigns is held fixed by the contract" in D[197]
      and "mark the factor as fixed background" in D[197])
claim("ruling 5: draft line 572 keeps the last sentence and withdraws 'Any other added pair is not inert'",
      "Any other added pair is not inert" not in D[572]
      and D[572].endswith("not against an arbitrarily weaker empty contract invented to make the addition look substantive."))

sys.exit(0 if all(results) else 1)
