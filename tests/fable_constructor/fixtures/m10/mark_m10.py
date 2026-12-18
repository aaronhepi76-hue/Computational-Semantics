"""The M10 build agent's marking of a round-1 reply's requests (14 specification, 5.3, decision 11; section 22.8),
written down as a rule after it marked the four main proposers' replies, so that the outside arm's replies are marked
the same way without the build agent's hand where the rule applies.

    mark_m10.py <arm><n> [--files D]
                               reads D/replies/p<arm><n>_r1.txt; writes D/requests/marked_p<arm><n>.json; prints
                               `marked <k> passages`, or `not marked: <why>` and exits 3 writing nothing, in which
                               case the build agent marks that reply by hand. D is this folder unless `--files`
                               names another (a test's scratch folder; fix round 1, ruling 11)

The rule: the reply's section of requested records is the first heading (a line beginning with `#`, or a line that
is all bold) whose words include "records" (any case) and under which, before the next heading, a list item stands. Its passages are the request
sentences of the section's top-level list items (`- ` or `<n>. ` at the start of a line): the item's first sentence,
to its first full stop, question mark or colon ("e.g." and "i.e." end none), or, where that sentence ends with a colon
and sub-items follow, the item whole with its sub-items. The sentences that give the proposer's reasons are not
marked: they do not ask for records. A reply with no such section, or a section with no list item, is not marked.

Fixture code. Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
END = re.compile(r"(?<!e\.g)(?<!i\.e)[.?!:](\*\*)?(?=\s|$)")
ITEM = re.compile(r"^(- |\d+\. )(.*)$")
SUB = re.compile(r"^\s+(- |\d+\. )")
HOW = ("the request sentence of each top-level list item under the reply's first heading naming records with list "
       "items under it: the item's "
       "first sentence (to its first full stop, question mark or colon, \"e.g.\" not ending one), or, where that "
       "sentence ends with a colon and sub-items follow, the item whole with its sub-items (the lead names what the "
       "sub-items ask for). The sentences that give the proposer's reasons are not marked: they do not ask for records")


def _first(s: str) -> str:
    m = END.search(s)
    return s[:m.end()] if m else s


def _heading(line: str) -> bool:
    t = line.strip()
    return t.startswith("#") or (len(t) > 4 and t.startswith("**") and t.endswith("**") and t.count("**") == 2)


def _items(lines: list[str], h: int) -> list[dict]:
    items: list[dict] = []
    for ln in lines[h + 1:]:
        if _heading(ln):
            break
        m = ITEM.match(ln)
        if m:
            items.append({"lead": m.group(2), "subs": []})
        elif items and SUB.match(ln):
            items[-1]["subs"].append(ln)
    return items


def mark(reply: str) -> list[str] | None:
    lines = reply.split("\n")
    heads = [i for i, ln in enumerate(lines) if _heading(ln) and re.search(r"\brecords\b", ln, re.I)]
    items = next((its for its in (_items(lines, h) for h in heads) if its), [])
    out = []
    for it in items:
        f = _first(it["lead"])
        out.append("\n".join([it["lead"]] + it["subs"]) if it["subs"] and f.rstrip("*").endswith(":") else f)
    for q in out:
        assert q in reply, q
    return out or None


def main(argv: list[str]) -> int:
    argv = list(argv)
    files = HERE
    if "--files" in argv:
        i = argv.index("--files")
        files = os.path.abspath(argv[i + 1])
        del argv[i:i + 2]
    tag = argv[1]
    reply = open(os.path.join(files, "replies", f"p{tag}_r1.txt"), encoding="utf-8").read()
    ps = mark(reply)
    if ps is None:
        print("not marked: no heading naming records with list items under it; the M10 build agent marks this reply")
        return 3
    path = os.path.join(files, "requests", f"marked_p{tag}.json")
    old = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    out = {"what": f"the passages of p{tag}'s round-1 reply marked as asking for records (14 specification, 5.3, "
                   f"decision 11)",
           "writer": "the M10 build agent (LLM-assisted), 2026-12-18, by its marking rule (mark_m10.py)",
           "how_marked": HOW, "passages": ps}
    if "first_marking" in old:
        out["first_marking"] = old["first_marking"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print(f"marked {len(ps)} passages")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
