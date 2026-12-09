#!/usr/bin/env python3
"""Tables and excerpts for the notation probe findings (Task 5).

Standard library only. No network, no model call, no kernel import.

Subcommands:
  selftest  in-memory checks of the helpers
  build     write data/report_tables.md and data/report_excerpts.md
  check     confirm the generated files and report.md agree
"""

import json
import re
import statistics
import sys
from collections import Counter, OrderedDict
from pathlib import Path

SPIKE = Path(__file__).resolve().parent.parent
DATA = SPIKE / "data"
REPORT = SPIKE / "report.md"
TABLES_PATH = DATA / "report_tables.md"
EXCERPTS_PATH = DATA / "report_excerpts.md"

QUESTIONS = ["Q1", "Q2", "Q3"]
VARIANTS = ["F", "S", "G"]
SIZES = ["big", "small"]
GROUP_ROWS = (
    [("all", None, None)]
    + [(q, "question", q) for q in QUESTIONS]
    + [(v, "variant", v) for v in VARIANTS]
    + [(s, "size_class", s) for s in SIZES]
)

JUDGE_FAILURE = "judge failure"
YN_COLS = ["both yes", "judges differ", "both no", JUDGE_FAILURE]
R5_COLS = ["one", "two or three", "four or more", "judges differ", JUDGE_FAILURE]
R5D_COLS = ["structure", "wording", "not applicable", "judges differ", JUDGE_FAILURE]

# value orders (H5, H6)
ENUM_ORDER = {
    "R1": ["formal", "clarification", "refused", "prose", "unclear"],
    "R2": ["code", "data", "logic_math", "keyword", "diagram", "prose_bullets", "table", "unclear"],
    "R4": ["parameters", "open", "example", "fact", "mixed", "unclear"],
    "R6": ["yes", "no", "unclear"],
    "R8": ["none", "some", "unclear"],
}
for _k in "abcdefghi":
    ENUM_ORDER["R3" + _k] = ["yes", "no", "unclear"]

R2_LABELS = OrderedDict(
    [
        ("code", "Python-like code"),
        ("data", "data literal (JSON, YAML, dict)"),
        ("logic_math", "logic or mathematics"),
        ("keyword", "keyword-per-line custom notation"),
        ("diagram", "diagram language"),
        ("prose_bullets", "headed prose or bullets"),
        ("table", "table"),
    ]
)

NOT_RELIABLE = ["R2", "R3b", "R3c", "R3h", "R3i", "R4", "R6", "R8"]
DOMINANT = ["R1", "R3a", "R3f", "R4n"]
CODE_KEYS = ["R1", "R2", "R3a", "R3b", "R3c", "R3d", "R3e", "R3f", "R3g", "R3h", "R3i",
             "R4", "R4n", "R5", "R5d", "R6", "R8"]

EXCERPT_LINES = 12
EXCERPT_CHARS = 700


# ---------------------------------------------------------------- helpers

def fmt_count(k, n):
    """k/n (p%) with p rounded to a whole number (H4)."""
    if n == 0:
        return f"{k}/{n}"
    return f"{k}/{n} ({100 * k / n:.0f}%)"


def esc(text):
    return str(text).replace("|", "\\|")


def md_table(header, rows):
    out = ["| " + " | ".join(esc(h) for h in header) + " |",
           "|" + "|".join("---" for _ in header) + "|"]
    for r in rows:
        assert len(r) == len(header), (r, header)
        out.append("| " + " | ".join(esc(c) for c in r) + " |")
    return "\n".join(out)


def r5_class(v):
    """Class of one R5 value (H2)."""
    if v == "unclear":
        return "unclear"
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(f"R5 value not an integer: {v!r}")
    if v == 0:
        raise ValueError("R5 value 0")
    if v == 1:
        return "one"
    if v <= 3:
        return "two or three"
    return "four or more"


def value_class(code, v):
    """Class of one judge value for a reliable or borderline code."""
    if code == "R5":
        return r5_class(v)
    if code == "R5d":
        return {"structure": "structure", "wording": "wording",
                "na": "not applicable", "unclear": "unclear"}[v]
    if v in ("yes", "no", "unclear"):
        return v
    raise ValueError(f"{code}: unexpected value {v!r}")


def pair_class(code, c1, c2):
    """Pair classification (H2). c1, c2 are classes, or None for a judge failure."""
    if c1 is None or c2 is None:
        return JUDGE_FAILURE
    if c1 == c2:
        if c1 == "unclear":
            raise ValueError(f"{code}: both judges unclear")
        if code == "R5" or code == "R5d":
            return c1
        return {"yes": "both yes", "no": "both no"}[c1]
    return "judges differ"


def columns_for(code):
    if code == "R5":
        return R5_COLS
    if code == "R5d":
        return R5D_COLS
    return YN_COLS


def median_low_pick(items):
    """items: list of (cell_id, chars). Lower median; ties by smallest cell_id."""
    m = statistics.median_low([c for _, c in items])
    cid = sorted(i for i, c in items if c == m)[0]
    return cid, m


def excerpt_text(content):
    lines = [ln for ln in content.splitlines() if ln.strip()][:EXCERPT_LINES]
    return "\n".join(lines)[:EXCERPT_CHARS]


def fence_for(text):
    longest = max([len(m) for m in re.findall(r"`+", text)] or [0])
    return "`" * max(3, longest + 1)


def mean_f(values, spec):
    return format(statistics.fmean(values), spec)


def median_f(values):
    return f"{statistics.median(values):.0f}"


def fence_tag_cell(lang_lists):
    c = Counter()
    for langs in lang_lists:
        for t in langs:
            c[t] += 1
    if not c:
        return "-"
    items = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))
    return ", ".join(f"{t if t != '' else '(no tag)'} {n}" for t, n in items)


# ---------------------------------------------------------------- data

def load_jsonl(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


class Data:
    def __init__(self):
        self.grid = load_jsonl(DATA / "grid.jsonl")
        self.by_id = {g["cell_id"]: g for g in self.grid}
        self.j1 = load_jsonl(DATA / "codes_judge1.jsonl")
        self.j2 = load_jsonl(DATA / "codes_judge2.jsonl")
        self.c1 = {r["cell_id"]: r for r in self.j1}
        self.c2 = {r["cell_id"]: r for r in self.j2}
        self.hand = {r["audit_id"]: r for r in load_jsonl(DATA / "audit_hand_codes.jsonl")}
        self.key = {r["audit_id"]: r["cell_id"] for r in load_jsonl(DATA / "audit_sample_key.jsonl")}
        self.enc = load_jsonl(DATA / "encodings.jsonl")
        self.notes = (DATA / "encoding_notes.md").read_text(encoding="utf-8")
        panel = json.loads((DATA / "panel.json").read_text(encoding="utf-8"))
        self.models = list(panel["big"]) + list(panel["small"])
        self.validate()
        self.coded = [r["cell_id"] for r in self.j1]
        self.coded_set = set(self.coded)

    def validate(self):
        for g in self.grid:
            if g["error"] is not None:
                raise ValueError(f"grid line with error: {g['cell_id']}")
            if g["mechanical"]["answer_chars"] != len(g["content"]):
                raise ValueError(f"answer_chars mismatch: {g['cell_id']}")
        if len(self.c1) != len(self.j1) or len(self.c2) != len(self.j2):
            raise ValueError("duplicate cell_id in a codes file")
        if set(self.c1) != set(self.c2):
            raise ValueError("codes files have different cell sets")
        for cid, r in list(self.c1.items()) + list(self.c2.items()):
            if cid not in self.by_id:
                raise ValueError(f"coded cell not in grid: {cid}")
            if bool(r["response_cut_off"]) != bool(self.by_id[cid]["truncated"]):
                raise ValueError(f"response_cut_off differs from truncated: {cid}")
        if set(self.c1) != {g["cell_id"] for g in self.grid if g["content"].strip()}:
            raise ValueError("coded cells are not the non-empty responses")

    def subset_ids(self, excl):
        if excl:
            return [c for c in self.coded if not self.by_id[c]["truncated"]]
        return list(self.coded)

    def subset_grid(self, excl):
        if excl:
            return [g for g in self.grid if not g["truncated"]]
        return list(self.grid)


# ---------------------------------------------------------------- blocks

class Block:
    def __init__(self, kind, bid, caption, body):
        self.kind = kind  # "table" or "excerpt"
        self.bid = bid
        self.caption = caption
        self.body = body

    def text(self):
        label = "Table" if self.kind == "table" else "Excerpt"
        return (f"<!-- {self.kind}: {self.bid} -->\n\n"
                f"**{label} {self.bid}.** {self.caption}\n\n"
                f"{self.body}\n\n"
                f"<!-- end {self.kind}: {self.bid} -->")


def sub_name(excl):
    return "cut-off responses excluded" if excl else "cut-off responses included"


def group_members(d, ids, field, value):
    if field is None:
        return list(ids)
    return [c for c in ids if d.by_id[c][field] == value]


def pair_for(d, code, cid):
    r1, r2 = d.c1[cid], d.c2[cid]
    if r1["status"] != "ok" or r2["status"] != "ok":
        return JUDGE_FAILURE
    return pair_class(code, value_class(code, r1["codes"][code]),
                      value_class(code, r2["codes"][code]))


def code_table(d, code, excl, borderline=False):
    ids = d.subset_ids(excl)
    cols = columns_for(code)
    rows = []
    for label, field, value in GROUP_ROWS:
        members = group_members(d, ids, field, value)
        n = len(members)
        cnt = Counter(pair_for(d, code, c) for c in members)
        assert sum(cnt.values()) == n
        rows.append([label, str(n)] + [fmt_count(cnt[c], n) for c in cols])
    body = md_table(["group", "n"] + cols, rows)
    names = {"R3d": "changes or interventions", "R3e": "a list of tests", "R3g": "explanation naming working parts",
             "R5": "number of readings", "R5d": "how readings differ"}
    extra = ""
    if code == "R5":
        extra = (" Classes are compared, not raw integers: values 2 and 3 from the two judges count as agreement"
                 " on \"two or three\".")
    if borderline:
        extra += " Borderline code (README 14.7): not reported as reliable."
    if code in ("R3d", "R3e", "R3g"):
        extra = (" Each cell counts responses on which both judges gave yes, the judges differed (one yes, one no or"
                 " unclear), or both gave no.") + extra
    cap = (f"{code} ({names[code]}), two judges in one table, {sub_name(excl)}; n is the number of coded"
           f" responses in the row, judge failures included; each cell is k/n (p%) with n the row total.{extra}")
    return Block("table", f"{code}-{'excl' if excl else 'incl'}", cap, body)


def dominant_table(d, excl):
    ids = d.subset_ids(excl)
    n = len(ids)
    rows = []
    for code in DOMINANT:
        if code == "R4n":
            vals = set()
            for c in ids:
                for r in (d.c1[c], d.c2[c]):
                    if r["status"] == "ok":
                        vals.add(r["codes"]["R4n"])
            order = sorted(v for v in vals if v != "unclear") + (["unclear"] if "unclear" in vals else [])
        else:
            order = ENUM_ORDER[code]
        for jn, store in (("judge 1", d.c1), ("judge 2", d.c2)):
            cnt = Counter()
            fail = 0
            for c in ids:
                r = store[c]
                if r["status"] != "ok":
                    fail += 1
                else:
                    cnt[r["codes"][code]] += 1
            parts = [f"{v} {fmt_count(cnt[v], n)}" for v in order if cnt[v] > 0]
            parts.append(f"{JUDGE_FAILURE} {fmt_count(fail, n)}")
            rows.append([code, jn, str(n), "; ".join(parts)])
    body = md_table(["code", "judge", "n", "counts"], rows)
    cap = (f"Dominant-valued codes R1, R3a, R3f and R4n, overall counts per judge, {sub_name(excl)}; denominator"
           f" {n} coded responses per row; values with count 0 omitted. Description only (README 14.7).")
    return Block("table", f"DOM-{'excl' if excl else 'incl'}", cap, body)


def nr_table(d, excl):
    ids = d.subset_ids(excl)
    n = len(ids)
    rows = []
    for code in NOT_RELIABLE:
        for v in ENUM_ORDER[code]:
            row = [code, v]
            for store in (d.c1, d.c2):
                k = sum(1 for c in ids if store[c]["status"] == "ok" and store[c]["codes"][code] == v)
                row.append(fmt_count(k, n))
            rows.append(row)
        row = [code, JUDGE_FAILURE]
        for store in (d.c1, d.c2):
            row.append(fmt_count(sum(1 for c in ids if store[c]["status"] != "ok"), n))
        rows.append(row)
    body = md_table(["code", "value", "judge 1", "judge 2"], rows)
    cap = (f"NOT RELIABLE codes (R2, R3b, R3c, R3h, R3i, R4, R6, R8; they did not pass the hand audit, README 14.7):"
           f" overall counts per judge side by side, {sub_name(excl)}; denominator {n} coded responses per cell;"
           f" no breakdown.")
    return Block("table", f"NR-{'excl' if excl else 'incl'}", cap, body)


def r2_views_table(d, excl):
    ids = d.subset_ids(excl)
    n = len(ids)
    audited = [d.key[a] for a in sorted(d.key)]
    audited = [c for c in audited if c in set(ids)]
    na = len(audited)
    hand_by_cell = {d.key[a]: d.hand[a] for a in d.hand}
    rows = []

    def row_for(v, label):
        r = [label]
        for store in (d.c1, d.c2):
            k = sum(1 for c in ids if store[c]["status"] == "ok" and store[c]["codes"]["R2"] == v)
            r.append(fmt_count(k, n))
        k = sum(1 for c in audited if hand_by_cell[c]["codes"]["R2"] == v)
        r.append(fmt_count(k, na))
        return r

    for v, lab in R2_LABELS.items():
        rows.append(row_for(v, f"{v} ({lab})"))
    rows.append(row_for("unclear", "unclear"))
    fail = [JUDGE_FAILURE]
    for store in (d.c1, d.c2):
        fail.append(fmt_count(sum(1 for c in ids if store[c]["status"] != "ok"), n))
    fail.append("-")
    rows.append(fail)
    body = md_table(["value", f"judge 1 (all coded, n={n})", f"judge 2 (all coded, n={n})",
                     f"hand codes (audited, n={na})"], rows)
    cap = (f"R2 (main notation family), three views side by side, {sub_name(excl)}: judge 1 over {n} coded"
           f" responses, judge 2 over {n}, and the hand codes over the {na} audited responses (joined through"
           f" `audit_sample_key.jsonl`). R2 did not pass the hand audit (README 14.7); this table is description"
           f" only.")
    return Block("table", f"R2-views-{'excl' if excl else 'incl'}", cap, body)


MECH_HEADER = ["group", "n", "output tokens mean", "output tokens median", "thinking chars mean",
               "thinking chars median", "answer chars mean", "answer chars median", "answer share mean",
               "responses with a fenced block", "fenced blocks", "fence tags"]


def mech_row(label, lines):
    n = len(lines)
    m = [g["mechanical"] for g in lines]
    k = sum(1 for x in m if x["fenced_blocks"] >= 1)
    return [label, str(n),
            mean_f([x["output_tokens"] for x in m], ".0f"), median_f([x["output_tokens"] for x in m]),
            mean_f([x["thinking_chars"] for x in m], ".0f"), median_f([x["thinking_chars"] for x in m]),
            mean_f([x["answer_chars"] for x in m], ".0f"), median_f([x["answer_chars"] for x in m]),
            mean_f([x["answer_share"] for x in m], ".3f"),
            fmt_count(k, n), str(sum(x["fenced_blocks"] for x in m)),
            fence_tag_cell([x["fence_langs"] for x in m])]


def mech_table(d, by, excl):
    lines = d.subset_grid(excl)
    if by == "model":
        groups = [(m, [g for g in lines if g["model"] == m]) for m in d.models]
        field = "model"
    elif by == "variant":
        groups = [(v, [g for g in lines if g["variant"] == v]) for v in VARIANTS]
        field = "variant"
    else:
        groups = [(s, [g for g in lines if g["size_class"] == s]) for s in SIZES]
        field = "size class"
    rows = [mech_row("all", lines)] + [mech_row(lab, ls) for lab, ls in groups]
    body = md_table(MECH_HEADER, rows)
    n = len(lines)
    cap = (f"Mechanical measures by {field}, {sub_name(excl)}; {n} grid lines in the `all` row (the response with no"
           f" answer within the cap is {'not ' if excl else ''}among them). No judge is involved. Means and medians"
           f" are over the responses in the row; answer share is the answer's share of characters; fence tags count"
           f" every tag of every fenced block, `(no tag)` for a block with none.")
    return Block("table", f"M-{by}-{'excl' if excl else 'incl'}",
                 cap, body)


def d1_table(d):
    g = d.grid
    trunc = sorted(x["cell_id"] for x in g if x["truncated"])
    nocode = sorted(x["cell_id"] for x in g if x["cell_id"] not in d.coded_set)
    coded_cut = sorted(c for c in d.coded if d.by_id[c]["truncated"])
    j1f = sorted(c for c in d.coded if d.c1[c]["status"] != "ok")
    j2f = sorted(c for c in d.coded if d.c2[c]["status"] != "ok")
    j1ok = [c for c in d.coded if d.c1[c]["status"] == "ok"]
    j2ok = [c for c in d.coded if d.c2[c]["status"] == "ok"]
    anyfail = sorted(set(j1f) | set(j2f))
    both = [c for c in d.coded if d.c1[c]["status"] == "ok" and d.c2[c]["status"] == "ok"]
    both_nc = [c for c in both if not d.by_id[c]["truncated"]]

    def ids(lst, tagger=None):
        if len(lst) > 5 or not lst:
            return "-"
        return ", ".join(tagger(c) if tagger else c for c in lst)

    def tag(c):
        w = []
        if c in j1f:
            w.append("judge 1")
        if c in j2f:
            w.append("judge 2")
        return f"{c} ({' and '.join(w)})"

    rows = [
        ["grid lines", str(len(g)), "-"],
        ["errors", str(sum(1 for x in g if x["error"] is not None)), "-"],
        ["cut-off (`truncated`)", str(len(trunc)), ids(trunc)],
        ["no answer within the cap (not coded)", str(len(nocode)), ids(nocode)],
        ["coded responses", str(len(d.coded)), "-"],
        ["coded and cut off", str(len(coded_cut)), ids(coded_cut)],
        ["judge 1 ok", str(len(j1ok)), "-"],
        ["judge 1 failure", str(len(j1f)), ids(j1f)],
        ["judge 2 ok", str(len(j2ok)), "-"],
        ["judge 2 failure", str(len(j2f)), ids(j2f)],
        ["responses with a judge failure", str(len(anyfail)), ids(anyfail, tag)],
        ["responses with both judges ok", str(len(both)), "-"],
        ["of those, not cut off", str(len(both_nc)), "-"],
    ]
    body = md_table(["quantity", "count", "cell ids (at most 5)"], rows)
    cap = ("Denominators: grid lines, coded responses, cut-off responses and judge failures (README 13.2, 14.2, 14.5)."
           " Judge 1 is `nemotron-3-ultra`, judge 2 is `muse-spark-open`.")
    return Block("table", "D1", cap, body)


def qualifying(d, cid):
    r1, r2 = d.c1[cid], d.c2[cid]
    if r1["status"] != "ok" or r2["status"] != "ok":
        return False
    if d.by_id[cid]["truncated"]:
        return False
    for r in (r1, r2):
        c = r["codes"]
        if c["R1"] != "formal" or c["R4"] == "fact":
            return False
        if any(c["R3" + x] != "yes" for x in "abcdefg"):
            return False
    return True


def e_pool(d):
    ids = d.subset_ids(True)
    rows = []
    totals = {}
    for q in QUESTIONS + ["all"]:
        row = [q]
        for v in VARIANTS + ["all"]:
            cell = [c for c in ids if (q == "all" or d.by_id[c]["question"] == q)
                    and (v == "all" or d.by_id[c]["variant"] == v)]
            k = sum(1 for c in cell if qualifying(d, c))
            totals[(q, v)] = (k, len(cell))
            row.append(fmt_count(k, len(cell)))
        rows.append(row)
    body = md_table(["question"] + VARIANTS + ["all"], rows)
    allq = sum(1 for c in d.coded if qualifying(d, c))
    cap = ("Qualifying responses under the selection rule of README 9.3 S-a (both judges ok; response not cut off;"
           " in both judges' codes R1 formal, R3a to R3g all yes, R4 not fact), by question and variant; n is the"
           f" number of coded, not cut-off responses in the cell. Over all {len(d.coded)} coded responses {allq}"
           f" qualify; the 2 cut-off responses are not eligible.")
    return Block("table", "E-pool", cap, body), totals, allq


def parse_notes_counts(d):
    out = OrderedDict()
    sec = None
    sub = None
    for line in d.notes.splitlines():
        if line.startswith("## "):
            name = line[3:].strip()
            sec = name if name in {e["cell_id"] for e in d.enc} else None
            if sec:
                out[sec] = {1: 0, 2: 0, 3: 0}
            sub = None
        elif line.startswith("### "):
            m = re.match(r"### \((\d)\)", line)
            sub = int(m.group(1)) if m else None
        elif sec and sub and re.match(r"^\d+\. ", line):
            out[sec][sub] += 1
    return out


def e_runs(d):
    rows = []
    sums = Counter()
    for e in d.enc:
        forms = ", ".join(e["behaviour_forms"]) if e["behaviour_forms"] else "(none)"
        rows.append([e["cell_id"], e["variant"], e["model"], e["size_class"], str(e["ports"]),
                     str(e["max_domain"]), str(e["parts"]), str(e["changes"]), str(e["tests"]),
                     e["question_kind"], forms, str(e["validated"]).lower(), e["check_status"], e["path"],
                     str(e["ms"])])
        for k in ("ports", "parts", "changes", "tests"):
            sums[k] += e[k]
    rows.append(["total", "-", "-", "-", str(sums["ports"]), "-", str(sums["parts"]), str(sums["changes"]),
                 str(sums["tests"]), "-", "-", "-", "-", "-", "-"])
    body = md_table(["cell_id", "variant", "model", "size class", "ports", "max_domain", "parts", "changes",
                     "tests", "question kind", "behaviour forms", "validated", "check status", "path", "ms"], rows)
    cap = ("The six encodings, one row per line of `data/encodings.jsonl` in file order; `ms` is wall-clock time of"
           " one run and varies from run to run (README 15); `path` is the evaluator that answered; check status"
           " verbatim. The total row sums ports, parts, changes and tests.")
    return Block("table", "E-runs", cap, body), sums


def e_lists(d):
    counts = parse_notes_counts(d)
    rows = []
    tot = Counter()
    for e in d.enc:
        c = counts[e["cell_id"]]
        j = len(e["could_not_express"])
        if j != c[1]:
            raise ValueError(f"could_not_express length {j} differs from list (1) {c[1]}: {e['cell_id']}")
        rows.append([e["cell_id"], str(c[1]), str(c[2]), str(c[3]), str(j)])
        tot["1"] += c[1]
        tot["2"] += c[2]
        tot["3"] += c[3]
        tot["j"] += j
    rows.append(["total", str(tot["1"]), str(tot["2"]), str(tot["3"]), str(tot["j"])])
    body = md_table(["cell_id", "(1) stated but not expressible", "(2) required but not stated",
                     "(3) dropped", "`could_not_express` in JSON"], rows)
    cap = ("Numbered items per reading in `data/encoding_notes.md` under list (1), list (2) and list (3), and the"
           " length of `could_not_express` in `data/encodings.jsonl` (list (1) only; the two agree for every"
           " reading).")
    return Block("table", "E-lists", cap, body)


def excerpt_blocks(d):
    blocks = []
    choices = []
    for q in QUESTIONS:
        for v in VARIANTS:
            cell = [g for g in d.grid if g["question"] == q and g["variant"] == v and not g["truncated"]]
            cid, m = median_low_pick([(g["cell_id"], g["mechanical"]["answer_chars"]) for g in cell])
            g = d.by_id[cid]
            text = excerpt_text(g["content"])
            fence = fence_for(text)
            bid = f"X-{q}-{v}"
            cap = (f"`{cid}`, model {g['model']}, size class {g['size_class']}, answer length {m} characters, cell"
                   f" size {len(cell)} non-cut-off responses; chosen by rule as the response whose answer length is"
                   f" the lower median of its question-and-variant cell (ties by smallest `cell_id`); first 12"
                   f" non-empty lines of the answer, cut at 700 characters, unchanged.")
            body = f"{fence}\n{text}\n{fence}"
            blocks.append(Block("excerpt", bid, cap, body))
            choices.append((bid, cid, m, len(cell)))
    return blocks, choices


FRONT = """---
title: "{title}"
date: 2026-12-09
status: spike
method: "LLM-assisted throwaway spike under docs/superpowers/plans/2026-12-09-notation-probe.md (Task 5), generated by probe/make_tables.py; do not edit by hand. Models under test are named as experimental subjects."
---

# {title}

"""


def build_all(d):
    t = [d1_table(d)]
    for code in ("R3d", "R3e", "R5", "R5d"):
        t.append(code_table(d, code, False))
        t.append(code_table(d, code, True))
    t.append(code_table(d, "R3g", False, borderline=True))
    t.append(code_table(d, "R3g", True, borderline=True))
    t.append(dominant_table(d, False))
    t.append(dominant_table(d, True))
    for by in ("model", "variant", "size"):
        t.append(mech_table(d, by, False))
        t.append(mech_table(d, by, True))
    pool, totals, allq = e_pool(d)
    t.append(pool)
    runs, sums = e_runs(d)
    t.append(runs)
    t.append(e_lists(d))
    t.append(nr_table(d, False))
    t.append(nr_table(d, True))
    t.append(r2_views_table(d, False))
    t.append(r2_views_table(d, True))
    x, choices = excerpt_blocks(d)
    tables_text = (FRONT.format(title="Notation probe (spike): generated tables")
                   + "\n\n".join(b.text() for b in t) + "\n")
    excerpts_text = (FRONT.format(title="Notation probe (spike): generated excerpts")
                     + "\n\n".join(b.text() for b in x) + "\n")
    return t, x, tables_text, excerpts_text, choices, totals, allq, sums


# ---------------------------------------------------------------- commands

def cmd_build():
    d = Data()
    t, x, tt, xt, choices, totals, allq, sums = build_all(d)
    TABLES_PATH.write_text(tt, encoding="utf-8")
    EXCERPTS_PATH.write_text(xt, encoding="utf-8")
    print(f"table blocks: {len(t)}")
    print(f"excerpt blocks: {len(x)}")
    for bid, cid, m, n in choices:
        print(f"excerpt {bid}: cell_id={cid} answer_chars={m} cell_size={n}")
    for (q, v), (k, n) in totals.items():
        print(f"E-pool {q} {v}: {k}/{n}")
    print(f"E-pool over all coded responses: {allq}/{len(d.coded)}")
    print(f"E-runs totals: ports {sums['ports']}, parts {sums['parts']}, changes {sums['changes']}, tests {sums['tests']}")
    return 0


MARK_OPEN = re.compile(r"^<!-- (table|excerpt): (\S+) -->$")
MARK_CLOSE = re.compile(r"^<!-- end (table|excerpt): (\S+) -->$")


def cmd_check():
    d = Data()
    t, x, tt, xt, choices, totals, allq, sums = build_all(d)
    ok = True

    def report(name, passed, detail=""):
        nonlocal ok
        ok = ok and passed
        print(f"{name}: {'ok' if passed else 'FAIL'}{(' ' + detail) if detail else ''}")

    # 1 files equal regenerated text
    for path, text in ((TABLES_PATH, tt), (EXCERPTS_PATH, xt)):
        same = path.exists() and path.read_text(encoding="utf-8") == text
        report(f"1 {path.name} equals regenerated text", same)

    # 2 every block occurs in report.md exactly once
    rep = REPORT.read_text(encoding="utf-8") if REPORT.exists() else None
    if rep is None:
        report("2 every block occurs in report.md exactly once", False, "(report.md missing)")
        report("3 markers in report.md belong to generated blocks", False, "(report.md missing)")
        report("4 table lines lie inside table blocks", False, "(report.md missing)")
        report("5 every excerpt is verbatim", False, "(report.md missing)")
    else:
        allblocks = t + x
        bad = [b.bid for b in allblocks if rep.count(b.text()) != 1]
        report("2 every block occurs in report.md exactly once", not bad,
               f"({len(allblocks)} blocks)" if not bad else f"missing or repeated: {bad}")

        # 3 markers
        ids = {(b.kind, b.bid) for b in allblocks}
        problems = []
        seen = set()
        open_now = None
        lines = rep.split("\n")
        for i, line in enumerate(lines, 1):
            mo = MARK_OPEN.match(line)
            mc = MARK_CLOSE.match(line)
            if mo:
                key = (mo.group(1), mo.group(2))
                if key not in ids:
                    problems.append(f"unknown id at line {i}: {key}")
                if key in seen:
                    problems.append(f"duplicate id at line {i}: {key}")
                seen.add(key)
                if open_now is not None:
                    problems.append(f"opening inside open block at line {i}")
                open_now = key
            elif mc:
                key = (mc.group(1), mc.group(2))
                if open_now != key:
                    problems.append(f"closing without matching opening at line {i}: {key}")
                open_now = None
        if open_now is not None:
            problems.append(f"unclosed block {open_now}")
        report("3 markers in report.md belong to generated blocks", not problems,
               "; ".join(problems[:5]))

        # 4 lines starting with | lie inside a table block (or inside an excerpt block's quoted text)
        inside = None
        stray = []
        for i, line in enumerate(lines, 1):
            mo = MARK_OPEN.match(line)
            mc = MARK_CLOSE.match(line)
            if mo:
                inside = mo.group(1)
            elif mc:
                inside = None
            elif line.startswith("|") and inside is None:
                stray.append(i)
        report("4 table lines lie inside table blocks", not stray,
               f"stray lines {stray[:5]}" if stray else "")

        # 5 excerpt verbatim, line by line, in order
        bad5 = []
        for b, (bid, cid, m, n) in zip(x, choices):
            content = d.by_id[cid]["content"]
            fence = b.body.split("\n", 1)[0]
            text = b.body[len(fence) + 1: -(len(fence) + 1)]
            pos = 0
            for ln in text.split("\n"):
                j = content.find(ln, pos)
                if j < 0:
                    bad5.append(bid)
                    break
                pos = j + len(ln)
            if text != excerpt_text(content):
                bad5.append(bid)
        report("5 every excerpt is verbatim", not bad5, f"{bad5}" if bad5 else "(9 excerpts)")

    print("check: ok" if ok else "check: FAIL")
    return 0 if ok else 1


def cmd_selftest():
    results = []

    def chk(name, cond):
        results.append(cond)
        print(f"{name}: {'ok' if cond else 'FAIL'}")

    def raises(fn):
        try:
            fn()
        except ValueError:
            return True
        return False

    chk("pair yes/yes", pair_class("R3d", "yes", "yes") == "both yes")
    chk("pair yes/no", pair_class("R3d", "yes", "no") == "judges differ")
    chk("pair no/no", pair_class("R3d", "no", "no") == "both no")
    chk("pair judge failure", pair_class("R3d", None, "yes") == JUDGE_FAILURE
        and pair_class("R3d", "no", None) == JUDGE_FAILURE)
    chk("pair both unclear raises", raises(lambda: pair_class("R3d", "unclear", "unclear")))
    chk("pair unclear/yes differs", pair_class("R3d", "unclear", "yes") == "judges differ")
    chk("R5 classes", [r5_class(v) for v in (1, 2, 3, 4, 10, "unclear")]
        == ["one", "two or three", "two or three", "four or more", "four or more", "unclear"])
    chk("R5 value 0 raises", raises(lambda: r5_class(0)))
    chk("R5 2 vs 3 agree", pair_class("R5", r5_class(2), r5_class(3)) == "two or three")
    chk("R5 1 vs 2 differ", pair_class("R5", r5_class(1), r5_class(2)) == "judges differ")
    chk("R5d na/na", pair_class("R5d", value_class("R5d", "na"), value_class("R5d", "na")) == "not applicable")
    chk("R5d structure/wording", pair_class("R5d", "structure", "wording") == "judges differ")
    chk("median_low tie picks smallest cell_id",
        median_low_pick([("b", 5), ("a", 5), ("c", 9), ("d", 1)]) == ("a", 5))
    chk("median_low even count is the lower", median_low_pick([("x", 1), ("y", 3)]) == ("x", 1))
    chk("excerpt drops blank and whitespace-only lines", excerpt_text("a\n\n   \nb") == "a\nb")
    chk("excerpt keeps leading spaces", excerpt_text("  a\n b ") == "  a\n b ")
    chk("excerpt stops at 12 lines", excerpt_text("\n".join(str(i) for i in range(20)))
        == "\n".join(str(i) for i in range(12)))
    chk("excerpt stops at 700 characters", len(excerpt_text("x" * 2000)) == 700)
    chk("fence length 4 for a line of three backticks", fence_for("a\n```\nb") == "````")
    chk("fence length 3 when no backticks", fence_for("abc") == "```")
    chk("fence longer than longest run", fence_for("`````x") == "``````")
    chk("count format 1/3", fmt_count(1, 3) == "1/3 (33%)")
    chk("count format 0/5", fmt_count(0, 5) == "0/5 (0%)")
    chk("pipe is escaped", esc("a|b") == "a\\|b")
    chk("fence tags sorted and formatted",
        fence_tag_cell([["py", ""], ["py", "json"]]) == "py 2, (no tag) 1, json 1")
    chk("fence tags none is dash", fence_tag_cell([[], []]) == "-")
    ok = all(results)
    print("selftest: ok" if ok else "selftest: FAIL")
    return 0 if ok else 1


def main(argv):
    if len(argv) != 2 or argv[1] not in ("selftest", "build", "check"):
        print(__doc__)
        return 2
    return {"selftest": cmd_selftest, "build": cmd_build, "check": cmd_check}[argv[1]]()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
