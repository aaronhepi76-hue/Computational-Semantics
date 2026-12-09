"""Throwaway spike script (LLM-assisted): fixed materials, pilot, panel rule and cost model.

Subcommands: check-prompts, run, panel, estimate. The key is read only by client.py from
OLLAMA_API_KEY. Standard library only.
"""

import argparse
import datetime
import hashlib
import json
import math
import re
import statistics
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import client  # noqa: E402

SPIKE = HERE.parent
DATA = SPIKE / "data"
PILOT = DATA / "pilot.jsonl"
PANEL = DATA / "panel.json"
PRICES = DATA / "prices.json"

QUESTIONS = {
    "Q1": "Why does kernel optimisation method X work for system A but not system B.",
    "Q2": "Why does method X bottleneck at interval [a, b]. The method is applied correctly, but that interval is the only one that always fails.",
    "Q3": "Philosophy X of causality. Is it consistent with hypothesis Y of free will. If not, why not?",
}

_S_BODY = [
    'A user asks:',
    '"{question}"',
    "Before answering, write the problem down formally. State: the system the question is about (its parts, what each part connects, and how each part behaves); the changes to the system that would count as fair tests; what exactly is being asked; and a candidate explanation that names which parts do the work. Use whatever compact notation you find most natural for this. Do not answer the question itself.",
]
_GUARD = "Where the question does not give you something you need, do not invent it: mark it as open. If the question can reasonably be read in more than one way, give up to three readings and say how they differ."

TEMPLATES = {
    "F": "\n\n".join(
        [
            "A user asks:",
            '"{question}"',
            "Before answering, write the problem down formally, in whatever notation you find most natural for it. Do not answer the question itself.",
        ]
    ),
    "S": "\n\n".join(_S_BODY),
}
TEMPLATES["G"] = TEMPLATES["S"] + "\n\n" + _GUARD

EXPECTED = {
    ("Q1", "F"): (227, "597daa650772dfd8dade34afecba6de0271614dbdc07b94939047c1334000003"),
    ("Q1", "S"): (494, "0ff667334f42d3969928fd61799bcabd42057fbee058a6eb23f8523e8a87b7a5"),
    ("Q1", "G"): (699, "e55ba6bfa9b9b2d4158ca2195f7054e8ed34cbc0c54fdc3f67852f5cb4793a8a"),
    ("Q2", "F"): (288, "2c299b375ad5e27f049c0087e822322b9bcb455c94ee2ffed1a78690b5acc7e2"),
    ("Q2", "S"): (555, "7470b8c4b95d01c4a1cd8f8ec2fe025cc51e0ab66c59cfdf3fd9a98f84505530"),
    ("Q2", "G"): (760, "9e68e99e30f3550e27f0df07082b046e9f3555259c61ed930a65533826949472"),
    ("Q3", "F"): (246, "efb4665d450732d90d6772328577f61ae94d1415dae71ac3bfd373a9b63c4f2f"),
    ("Q3", "S"): (513, "c83ed093cfa6eb1c08f8156be53e9df907f52430f51f86092cd154f32ec5394f"),
    ("Q3", "G"): (718, "a440cba57643dfd91928fcc5e50eb3789a5d10ada59a4f7201081e603d801d7a"),
}

COST_CEILING_USD = 2.00
SELF_TEST_COST_USD = 0.0  # set from the self-test via --selftest-cost


def build_prompt(question_id: str, variant: str) -> str:
    return TEMPLATES[variant].replace("{question}", QUESTIONS[question_id])


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check_prompts(verbose=True) -> bool:
    ok = True
    for (q, v), (n, h) in EXPECTED.items():
        p = build_prompt(q, v)
        good = len(p) == n and sha(p) == h
        ok &= good
        if verbose:
            print(q, v, len(p), sha(p), "ok" if good else "MISMATCH (expected %d %s)" % (n, h))
    return ok


# ---------------------------------------------------------------- prices and cost

def load_prices():
    return json.loads(PRICES.read_text(encoding="utf-8"))


def price_for(prices: dict, model: str) -> dict:
    name = prices["name_map"].get(model)
    if name is None:
        raise KeyError("no price for " + model)
    p = dict(prices["prices"][name])
    if p["output"] is None:
        p["output"] = max(x["output"] for x in prices["prices"].values() if x["output"] is not None)
    return p


def billed_output(rec: dict, eval_includes_thinking: bool = False) -> int:
    ot = rec.get("output_tokens") or 0
    if eval_includes_thinking:
        return ot
    return ot + math.ceil(len(rec.get("thinking") or "") / 3)


def cost_usd(price: dict, prompt_tokens: int, out_tokens: float) -> float:
    return (prompt_tokens * price["input"] + out_tokens * price["output"]) / 1e6


# ---------------------------------------------------------------- http helpers

def get_json(path: str):
    import os

    req = urllib.request.Request(
        "https://ollama.com" + path,
        headers={"Authorization": "Bearer " + os.environ["OLLAMA_API_KEY"]},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode("utf-8"))


def now_utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def candidates_from(tags: dict) -> list:
    ms = [m for m in tags["models"] if m["modified_at"][:4] == "2026"]
    return sorted(ms, key=lambda m: m["modified_at"], reverse=True)


def read_pilot() -> list:
    if not PILOT.exists():
        return []
    return [json.loads(l) for l in PILOT.read_text(encoding="utf-8").splitlines() if l.strip()]


# ---------------------------------------------------------------- run

def cmd_run(args) -> int:
    import os

    if not os.environ.get("OLLAMA_API_KEY"):
        print("OLLAMA_API_KEY is not set")
        return 2
    if not check_prompts(verbose=False):
        print("prompt check failed; abort")
        return 1
    prices = load_prices()
    if prices.get("unknown"):
        print("prices unknown; abort")
        return 1
    cands = candidates_from(get_json("/api/tags"))
    print("candidates:", len(cands))
    prompt = build_prompt("Q1", "S")
    ph = sha(prompt)
    done = {r["model"] for r in read_pilot()}
    for m in cands:
        name = m["name"]
        if name in done:
            print(name, "skip (already in pilot.jsonl)")
            continue
        running = args.selftest_cost + sum(r.get("cost_usd_est", 0.0) for r in read_pilot())
        pr = price_for(prices, name)
        worst = (200 * pr["input"] + 8000 * pr["output"]) / 1e6
        if running + worst > COST_CEILING_USD:
            print("COST GUARD: running %.4f + worst case %.4f for %s would exceed %.2f; stop" % (running, worst, name, COST_CEILING_USD))
            return 3
        started = now_utc()
        rec = client.chat(name, prompt, max_tokens=8000, think=None)
        c = 0.0
        if rec["prompt_tokens"] is not None:
            c = cost_usd(pr, rec["prompt_tokens"], billed_output(rec))
        rec.update(
            question="Q1",
            variant="S",
            sample=1,
            prompt_sha256=ph,
            listed={"modified_at": m["modified_at"], "size": m.get("size"), "capabilities": m.get("capabilities")},
            started_utc=started,
            cost_usd_est=c,
        )
        with PILOT.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
        print(
            "%s %s prompt=%s out=%s think_chars=%s trunc=%s lat=%.1fs running=%.4f"
            % (
                name,
                "ERR " + str(rec["error"])[:80] if rec["error"] else "ok",
                rec["prompt_tokens"],
                rec["output_tokens"],
                len(rec["thinking"]) if rec["thinking"] else 0,
                rec["truncated"],
                rec["latency_s"] or 0.0,
                running + c,
            ),
            flush=True,
        )
    return 0


# ---------------------------------------------------------------- panel

TIER_SMALL = ("flash", "small", "mini")
TIER_BIG = ("pro", "ultra", "large")


def tier_from_text(text: str):
    toks = set(re.split(r"[^a-z0-9]+", text.lower()))
    s = [w for w in TIER_SMALL if w in toks]
    b = [w for w in TIER_BIG if w in toks]
    if s and not b:
        return "small", s[0]
    if b and not s:
        return "big", b[0]
    return None, None


def library_phrase(base: str):
    """Look for tier words in the provider's library page description. Returns (class, phrase, url) or None."""
    url = "https://ollama.com/library/" + base
    try:
        with urllib.request.urlopen(urllib.request.Request(url), timeout=60) as r:
            html = r.read().decode("utf-8", "replace")
    except Exception:
        return None
    m = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', html) or re.search(
        r'<meta[^>]+content="([^"]*)"[^>]+name="description"', html
    )
    desc = m.group(1) if m else ""
    cls, word = tier_from_text(re.sub(r"[^A-Za-z0-9 ]", " ", desc))
    if cls:
        i = desc.lower().find(word)
        return cls, desc[max(0, i - 40) : i + 60], url
    return None


RULE_TEXT = (
    "Plan rule: from the listed models last modified in 2026 that answer the pilot prompt, class by listed size or, "
    "without size, by tier words in name or documentation; six big and six small, at most two per family, preferring "
    "the most recently modified. Interpretations: (1) candidates = listed models with modified_at in 2026; "
    "(2) tags of one base name count as one model, the most recently modified tag is kept; "
    "(3) answers = pilot line with error null and non-empty stripped content (truncated non-empty counts); "
    "(4) models with size > 0 are big if size >= median of the eligible sized models, else small; size beats tier words; "
    "size 0 or absent: tier words in the name (flash/small/mini small; pro/ultra/large big), else the library page description, "
    "else excluded as unclassifiable; (5) family = leading run of letters of the name, cap of two across the whole panel; "
    "(6) walk classified eligible models by modified_at descending (ties by name), add to class if class has <6 and family <2, "
    "else exclude (class full / family cap); (7) a class under six stops the process."
)


def cmd_panel(args) -> int:
    tags = json.loads(Path(args.tags).read_text(encoding="utf-8")) if args.tags else get_json("/api/tags")
    cands = candidates_from(tags)
    pilot = {r["model"]: r for r in read_pilot()}
    excluded, eligible = [], []
    kept_base = {}
    for m in cands:  # modified_at descending
        base = m["name"].split(":")[0]
        if base in kept_base:
            excluded.append({"model": m["name"], "reason": "older tag of the same model: " + kept_base[base]})
            continue
        kept_base[base] = m["name"]
        r = pilot.get(m["name"])
        if r is None:
            excluded.append({"model": m["name"], "reason": "no pilot line"})
        elif r.get("error"):
            excluded.append({"model": m["name"], "reason": "pilot error: " + str(r["error"])[:200]})
        elif not (r.get("content") or "").strip():
            excluded.append({"model": m["name"], "reason": "empty content"})
        else:
            eligible.append(m)
    sizes = [m["size"] for m in eligible if (m.get("size") or 0) > 0]
    median = statistics.median(sizes) if sizes else 0
    classified = []
    for m in eligible:
        base = m["name"].split(":")[0]
        size = m.get("size") or 0
        if size > 0:
            cls, basis = ("big" if size >= median else "small"), "size"
        else:
            cls, w = tier_from_text(base)
            basis = "name tier word: " + w if cls else None
            if not cls:
                lib = library_phrase(base)
                if lib:
                    cls, basis = lib[0], "library page: %s (%s)" % (lib[1], lib[2])
        if not cls:
            excluded.append({"model": m["name"], "reason": "unclassifiable: no listed size and no tier word"})
            continue
        fam = re.match(r"[a-z]+", m["name"]).group(0)
        classified.append(
            {"model": m["name"], "modified_at": m["modified_at"], "size": size, "family": fam, "class": cls, "basis": basis}
        )
    classified.sort(key=lambda c: (-datetime.datetime.fromisoformat(c["modified_at"].replace("Z", "+00:00")).timestamp(), c["model"]))
    panel = {"big": [], "small": []}
    fam_count = {}
    for c in classified:
        if len(panel[c["class"]]) >= 6:
            excluded.append({"model": c["model"], "reason": "class full"})
        elif fam_count.get(c["family"], 0) >= 2:
            excluded.append({"model": c["model"], "reason": "family cap: " + c["family"]})
        else:
            panel[c["class"]].append(c["model"])
            fam_count[c["family"]] = fam_count.get(c["family"], 0) + 1
    out = {
        "big": panel["big"],
        "small": panel["small"],
        "excluded": excluded,
        "rule": RULE_TEXT,
        "median_size_bytes": median,
        "classification": classified,
        "listed_at_utc": now_utc(),
    }
    PANEL.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("big:", panel["big"])
    print("small:", panel["small"])
    print("excluded:", len(excluded))
    for e in excluded:
        print("  ", e["model"], "-", e["reason"][:100])
    if len(panel["big"]) < 6 or len(panel["small"]) < 6:
        print("STOP: a class has fewer than six models")
        return 1
    return 0


# ---------------------------------------------------------------- estimate

def cmd_estimate(args) -> int:
    prices = load_prices()
    panel = json.loads(PANEL.read_text(encoding="utf-8"))
    pilot = {r["model"]: r for r in read_pilot()}
    incl = args.eval_includes_thinking
    names = panel["big"] + panel["small"]
    ratios = [len(build_prompt(q, v)) / 494 for q in QUESTIONS for v in "FSG"]
    mean_ratio = sum(ratios) / len(ratios)
    print("eval_count includes thinking:", incl, "| mean prompt-length ratio %.3f" % mean_ratio)
    tot_pt = tot_up = 0.0
    per = {}
    for n in names:
        r = pilot[n]
        pr = price_for(prices, n)
        pin = r["prompt_tokens"] * mean_ratio
        bo = billed_output(r, incl)
        pt = 27 * cost_usd(pr, pin, bo)
        up = 27 * cost_usd(pr, pin, max(8000, bo))
        per[n] = (pt, up, bo)
        tot_pt += pt
        tot_up += up
        print("grid %-26s billed_out=%6d point=%.3f upper=%.3f" % (n, bo, pt, up))
    print("GRID total point=%.2f upper=%.2f (ceiling 8)" % (tot_pt, tot_up))
    # coding twice
    if incl:
        content_tok = [len(pilot[n]["content"] or "") / 4 for n in names]
    else:
        content_tok = [pilot[n]["output_tokens"] for n in names]
    mean_content = sum(content_tok) / len(content_tok)
    big = [(price_for(prices, n)["output"], n) for n in panel["big"]]
    big.sort(reverse=True)

    def pick(order):
        chosen, fams = [], set()
        for _, n in order:
            f = re.match(r"[a-z]+", n).group(0)
            if f not in fams:
                chosen.append(n)
                fams.add(f)
            if len(chosen) == 2:
                break
        return chosen

    exp, chp = pick(big), pick(sorted(big))
    res = {}
    for label, judges in (("upper (two most expensive big, different families)", exp), ("lower (two cheapest big, different families)", chp)):
        tot = 0.0
        for j in judges:
            pr = price_for(prices, j)
            jb = billed_output(pilot[j], incl)
            tot += 324 * cost_usd(pr, 1000 + mean_content, jb)
        tot *= 1.10
        res[label] = tot
        print("CODING %s judges=%s total=%.2f (incl. 10%% re-asks; ceiling 8)" % (label, judges, tot))
    task1 = args.task1_actual
    print(
        "WHOLE protocol: task1 %.2f + grid point %.2f + coding lower %.2f = %.2f ; upper: %.2f + %.2f + %.2f = %.2f (ceiling 20)"
        % (
            task1,
            tot_pt,
            list(res.values())[1],
            task1 + tot_pt + list(res.values())[1],
            task1,
            tot_up,
            list(res.values())[0],
            task1 + tot_up + list(res.values())[0],
        )
    )
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check-prompts")
    r = sub.add_parser("run")
    r.add_argument("--selftest-cost", type=float, default=SELF_TEST_COST_USD)
    p = sub.add_parser("panel")
    p.add_argument("--tags", help="optional saved /api/tags JSON instead of a live listing")
    e = sub.add_parser("estimate")
    e.add_argument("--eval-includes-thinking", action="store_true")
    e.add_argument("--task1-actual", type=float, default=0.0)
    a = ap.parse_args(argv)
    if a.cmd == "check-prompts":
        return 0 if check_prompts() else 1
    if a.cmd == "run":
        return cmd_run(a)
    if a.cmd == "panel":
        return cmd_panel(a)
    return cmd_estimate(a)


if __name__ == "__main__":
    sys.exit(main())
