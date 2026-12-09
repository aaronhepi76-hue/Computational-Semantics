"""Throwaway spike script (LLM-assisted) for the notation probe elicitation grid; standard library only.

Subcommands: selftest, dry-run, run, account, report. The API key is read from the environment
variable OLLAMA_API_KEY by client.py and pilot.get_json; it is never printed or stored here.
The script never prints model content or thinking.
"""

import argparse
import fcntl
import json
import os
import re
import sys
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import client  # noqa: E402
import pilot  # noqa: E402

SPIKE = HERE.parent
DATA = SPIKE / "data"
GRID = DATA / "grid.jsonl"

MAX_TOKENS = 16000
SAMPLES = (1, 2, 3)
QUESTION_IDS = ("Q1", "Q2", "Q3")
VARIANTS = ("F", "S", "G")
CEILING_USD = 12.00
WORST_PROMPT_TOKENS = 450
GLOBAL_LIMIT_START = 6
PER_MODEL_LIMIT = 2
PROGRESS_EVERY = 20
CONSECUTIVE_ERROR_STOP = 5
NOT_MEASURED_CUTOFFS = 9  # more than this many cut-off calls out of 27

EXIT_COST, EXIT_LOCK, EXIT_AUTH, EXIT_ERRORS, EXIT_INCOMPLETE = 3, 4, 5, 6, 7


# ---------------------------------------------------------------- panel, cells, cost

def load_panel():
    panel = json.loads(pilot.PANEL.read_text(encoding="utf-8"))
    return panel


def panel_models(panel):
    """List of (model, size_class) in file order: big list, then small list."""
    return [(m, "big") for m in panel["big"]] + [(m, "small") for m in panel["small"]]


def build_cells(panel):
    """All cells in run order: wave (sample), then question, variant, model (panel order)."""
    models = panel_models(panel)
    cells = []
    for sample in SAMPLES:
        for q in QUESTION_IDS:
            for v in VARIANTS:
                for model, size in models:
                    cells.append(
                        {
                            "cell_id": "%s-%s-%s-%d" % (q, v, model, sample),
                            "question": q,
                            "variant": v,
                            "model": model,
                            "size_class": size,
                            "sample": sample,
                        }
                    )
    return cells


def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def cost_est(prices, model, prompt_tokens, output_tokens):
    if not (_is_int(prompt_tokens) and _is_int(output_tokens)):
        return 0.0
    return pilot.cost_usd(pilot.price_for(prices, model), prompt_tokens, output_tokens)


def worst_case(prices, model):
    p = pilot.price_for(prices, model)
    return (WORST_PROMPT_TOKENS * p["input"] + MAX_TOKENS * p["output"]) / 1e6


# ---------------------------------------------------------------- mechanical measures

_OPEN_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def fences(text):
    """Return (blocks, langs, fenced_lines, unclosed) for the fence rule of the protocol."""
    lines = re.split(r"\r?\n", text)
    if len(lines) > 1 and lines[-1] == "":
        lines.pop()  # a trailing newline does not make an extra line
    blocks, langs, inner, unclosed = 0, [], 0, False
    i = 0
    while i < len(lines):
        m = _OPEN_RE.match(lines[i])
        if not m:
            i += 1
            continue
        fence, info = m.group(1), m.group(2).strip()
        ch, n = fence[0], len(fence)
        close_re = re.compile(r"^ {0,3}" + re.escape(ch) + "{%d,}\\s*$" % n)
        blocks += 1
        langs.append(info.split()[0].lower() if info else "")
        j = i + 1
        while j < len(lines) and not close_re.match(lines[j]):
            j += 1
        if j >= len(lines):
            unclosed = True
            inner += len(lines) - (i + 1)
            i = len(lines)
        else:
            inner += j - (i + 1)
            i = j + 1
    return blocks, langs, inner, unclosed


def mechanical(rec):
    content = rec.get("content") or ""
    thinking = rec.get("thinking") or ""
    hit_cap = bool(rec.get("truncated"))
    empty = content.strip() == ""
    a, t = len(content), len(thinking)
    blocks, langs, inner, unclosed = fences(content)
    return {
        "output_tokens": rec.get("output_tokens"),
        "thinking_chars": t,
        "answer_chars": a,
        "answer_share": (a / (a + t)) if (a + t) else None,
        "latency_s": rec.get("latency_s"),
        "hit_cap": hit_cap,
        "empty_answer": empty,
        "no_answer_within_cap": hit_cap and empty,
        "fenced_blocks": blocks,
        "fence_langs": langs,
        "fenced_lines": inner,
        "unclosed_fence": unclosed,
    }


# ---------------------------------------------------------------- grid file

def read_grid(path=GRID):
    """Parse the grid file; returns list of dicts. Raises ValueError('INTEGRITY ...')."""
    out, seen = [], set()
    if not path.exists():
        return out
    with path.open("r", encoding="utf-8") as fh:
        for n, raw in enumerate(fh, 1):
            if raw.strip() == "":
                raise ValueError("INTEGRITY blank line %d" % n)
            try:
                rec = json.loads(raw)
                cid = rec["cell_id"]
            except Exception:
                raise ValueError("INTEGRITY unparsable line %d" % n)
            if cid in seen:
                raise ValueError("INTEGRITY duplicate cell_id %s" % cid)
            seen.add(cid)
            out.append(rec)
    return out


def estimate_from_file(path=GRID):
    return sum(float(r.get("cost_usd_est") or 0.0) for r in read_grid(path))


# ---------------------------------------------------------------- selftest

def cmd_selftest(args):
    results = []

    def check(name, cond):
        results.append(bool(cond))
        print(("ok   " if cond else "FAIL ") + name)

    check("prompts match hashes", pilot.check_prompts(verbose=False))
    panel = load_panel()
    cells = build_cells(panel)
    ids = [c["cell_id"] for c in cells]
    check("324 cells", len(cells) == 324)
    check("324 unique cell_ids", len(set(ids)) == 324)
    check("108 per sample", all(sum(1 for c in cells if c["sample"] == s) == 108 for s in SAMPLES))
    models = [m for m, _ in panel_models(panel)]
    check("12 models, 27 per model", len(models) == 12 and all(sum(1 for c in cells if c["model"] == m) == 27 for m in models))
    check(
        "36 per (question, variant)",
        all(sum(1 for c in cells if c["question"] == q and c["variant"] == v) == 36 for q in QUESTION_IDS for v in VARIANTS),
    )
    check(
        "first three wave-1 ids",
        ids[:3] == ["Q1-F-ergo-1", "Q1-F-kimi-k3.1-pro-1", "Q1-F-mistral-large-4-1"],
    )
    prices = pilot.load_prices()
    ok_prices = True
    for m in models:
        try:
            pilot.price_for(prices, m)
        except Exception:
            ok_prices = False
    check("every model has a price", ok_prices)
    check("prices.json has no unknown flag", not prices.get("unknown"))

    b, l, n, u = fences("x")
    check("fences (a): no fences", (b, l, n, u) == (0, [], 0, False))
    text_b = "intro\n```python\na\nb\n```\nmid\n```\nc\n```\nend"
    b, l, n, u = fences(text_b)
    check("fences (b): two closed blocks", (b, l, n, u) == (2, ["python", ""], 3, False))
    text_c = "~~~yaml\n1\n2\n3\n4"
    b, l, n, u = fences(text_c)
    check("fences (c): unclosed block", (b, l, n, u) == (1, ["yaml"], 4, True))
    m = mechanical({"content": "", "thinking": None, "truncated": True, "output_tokens": 16000, "latency_s": 1.0})
    check(
        "mechanical (d): empty cut-off",
        m["empty_answer"] and m["no_answer_within_cap"] and m["answer_share"] is None and m["hit_cap"],
    )
    m2 = mechanical({"content": "abc", "thinking": "x" * 9, "truncated": False})
    check("mechanical: answer share", abs(m2["answer_share"] - 0.25) < 1e-12 and not m2["no_answer_within_cap"])
    c = cost_est(prices, "kimi-k3", 200, 1000)
    check("cost kimi-k3 200/1000 = 0.0156", abs(c - 0.0156) < 1e-12)
    check("cost with non-int tokens is 0.0", cost_est(prices, "kimi-k3", None, 5) == 0.0)
    w = worst_case(prices, "kimi-k3")
    check("worst case kimi-k3 = 0.24135", abs(w - 0.24135) < 1e-12)
    ok = all(results)
    print("selftest:", "ok" if ok else "FAIL")
    return 0 if ok else 1


# ---------------------------------------------------------------- dry run

def cmd_dry_run(args):
    panel = load_panel()
    prices = pilot.load_prices()
    cells = build_cells(panel)
    try:
        present = {r["cell_id"] for r in read_grid()}
    except ValueError as e:
        print(e)
        return 1
    pending = [c for c in cells if c["cell_id"] not in present]
    print("cells to run: %d of %d" % (len(pending), len(cells)))
    for s in SAMPLES:
        print("  wave %d: %d" % (s, sum(1 for c in pending if c["sample"] == s)))
    print("running estimate from file: %.5f USD" % estimate_from_file())
    print("sum of worst cases of pending cells: %.4f USD" % sum(worst_case(prices, c["model"]) for c in pending))
    print(
        "guard: ceiling %.2f USD; reserve worst case (%d prompt + %d output tokens, peak prices) for every call in flight and for the call to dispatch; global limit %d, per-model limit %d"
        % (CEILING_USD, WORST_PROMPT_TOKENS, MAX_TOKENS, GLOBAL_LIMIT_START, PER_MODEL_LIMIT)
    )
    return 0


# ---------------------------------------------------------------- run

class Runner:
    def __init__(self, panel, prices, fh, existing):
        self.prices = prices
        self.fh = fh
        self.cond = threading.Condition()
        self.limit = GLOBAL_LIMIT_START
        self.inflight = {}  # cell_id -> worst case
        self.inflight_model = {}
        self.estimate = sum(float(r.get("cost_usd_est") or 0.0) for r in existing)
        self.lines = len(existing)
        self.completed = 0
        self.errors = 0
        self.truncated = 0
        self.consec_errors = 0
        self.stop = None  # None, "cost", "auth", "errors"
        self.stop_detail = ""
        self.events429 = 0

    def say(self, msg):
        print(msg, flush=True)

    def set_stop(self, reason, detail=""):
        # priority: auth over errors over cost is not needed; the first one stands
        if self.stop is None:
            self.stop, self.stop_detail = reason, detail

    # called by worker threads, under self.cond
    def finish(self, cell, prompt_sha, started, rec, finished):
        auth_fail = bool(rec.get("error")) and rec.get("http_status") in (401, 403)
        had429 = 429 in (rec.get("attempt_statuses") or [])
        if auth_fail:
            self.say("AUTH %s http_status=%s: not written, stopping" % (cell["cell_id"], rec.get("http_status")))
            self.set_stop("auth")
            return
        line = {
            "cell_id": cell["cell_id"],
            "question": cell["question"],
            "variant": cell["variant"],
            "model": cell["model"],
            "size_class": cell["size_class"],
            "sample": cell["sample"],
            "prompt_sha256": prompt_sha,
            "max_tokens": MAX_TOKENS,
            "started_utc": started,
            "finished_utc": finished,
        }
        for k, v in rec.items():
            if k == "model":
                continue  # the cell's model name is already in the line; the client echoes the same value
            line[k] = v
        line["cost_usd_est"] = cost_est(self.prices, cell["model"], rec.get("prompt_tokens"), rec.get("output_tokens"))
        line["mechanical"] = mechanical(rec)
        self.fh.write(json.dumps(line, ensure_ascii=False) + "\n")
        self.fh.flush()
        try:
            os.fsync(self.fh.fileno())
        except OSError:
            pass
        self.lines += 1
        self.completed += 1
        self.estimate += line["cost_usd_est"]
        if rec.get("error"):
            self.errors += 1
            self.consec_errors += 1
            if self.consec_errors >= CONSECUTIVE_ERROR_STOP:
                self.set_stop("errors")
        else:
            self.consec_errors = 0
        if rec.get("truncated"):
            self.truncated += 1
        if had429:
            self.events429 += 1
            new = max(1, self.limit // 2)
            if new != self.limit:
                self.say("CONCURRENCY global limit %d -> %d (429 on %s)" % (self.limit, new, cell["cell_id"]))
                self.limit = new
        m = line["mechanical"]
        err = rec.get("error")
        self.say(
            "%s %s pt=%s ot=%s think=%d ans=%d trunc=%s lat=%s est=%.4f"
            % (
                cell["cell_id"],
                "ERR " + str(err)[:80] if err else "ok",
                rec.get("prompt_tokens"),
                rec.get("output_tokens"),
                m["thinking_chars"],
                m["answer_chars"],
                bool(rec.get("truncated")),
                None if rec.get("latency_s") is None else round(rec["latency_s"], 1),
                self.estimate,
            )
        )
        if self.completed % PROGRESS_EVERY == 0:
            try:
                recomputed = estimate_from_file()
            except ValueError as e:
                recomputed = float("nan")
                self.say(str(e))
            self.say(
                "PROGRESS completed=%d lines=%d estimate=%.4f errors=%d truncated=%d limit=%d"
                % (self.completed, self.lines, recomputed, self.errors, self.truncated, self.limit)
            )

    def worker(self, cell, prompt):
        started = pilot.now_utc()
        try:
            rec = client.chat(cell["model"], prompt, max_tokens=MAX_TOKENS, think=None)
        except Exception as e:  # the client should never raise; record it as an error if it does
            rec = client._result(cell["model"])
            rec["error"] = "internal: " + type(e).__name__
        finished = pilot.now_utc()
        with self.cond:
            try:
                self.finish(cell, pilot.sha(prompt), started, rec, finished)
            finally:
                self.inflight.pop(cell["cell_id"], None)
                self.inflight_model[cell["model"]] -= 1
                self.cond.notify_all()

    def run_wave(self, pending):
        threads = []
        with self.cond:
            while True:
                if self.stop is None:
                    picked = None
                    if len(self.inflight) < self.limit:
                        per_model = min(PER_MODEL_LIMIT, self.limit)
                        for cell in pending:
                            if self.inflight_model.get(cell["model"], 0) < per_model:
                                picked = cell
                                break
                    if picked is not None:
                        w = worst_case(self.prices, picked["model"])
                        if self.estimate + sum(self.inflight.values()) + w > CEILING_USD:
                            self.say(
                                "COST GUARD: estimate %.4f + in flight %.4f + worst case %.4f > %.2f; dispatching nothing more"
                                % (self.estimate, sum(self.inflight.values()), w, CEILING_USD)
                            )
                            self.set_stop("cost")
                            continue
                        pending.remove(picked)
                        self.inflight[picked["cell_id"]] = w
                        self.inflight_model[picked["model"]] = self.inflight_model.get(picked["model"], 0) + 1
                        prompt = pilot.build_prompt(picked["question"], picked["variant"])
                        t = threading.Thread(target=self.worker, args=(picked, prompt), daemon=False)
                        threads.append(t)
                        t.start()
                        continue
                if not self.inflight and (self.stop is not None or not pending):
                    break
                self.cond.wait()
        for t in threads:
            t.join()


def cmd_run(args):
    if not os.environ.get("OLLAMA_API_KEY"):
        print("OLLAMA_API_KEY is not set")
        return 2
    if not pilot.check_prompts(verbose=False):
        print("prompt check failed")
        return 1
    prices = pilot.load_prices()
    if prices.get("unknown"):
        print("prices.json has unknown")
        return 1
    panel = load_panel()
    if len(panel["big"]) != 6 or len(panel["small"]) != 6:
        print("panel.json must hold 6 big and 6 small models")
        return 1
    cells = build_cells(panel)
    DATA.mkdir(parents=True, exist_ok=True)
    fh = open(GRID, "a", encoding="utf-8", newline="")
    try:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("LOCKED")
        fh.close()
        return EXIT_LOCK
    try:
        existing = read_grid()
    except ValueError as e:
        print(e)
        return 1
    present = {r["cell_id"] for r in existing}
    runner = Runner(panel, prices, fh, existing)
    print(
        "START %s present=%d to_run=%d estimate=%.4f"
        % (pilot.now_utc(), len(present), sum(1 for c in cells if c["cell_id"] not in present), runner.estimate),
        flush=True,
    )
    for sample in SAMPLES:
        pending = [c for c in cells if c["sample"] == sample and c["cell_id"] not in present]
        if not pending:
            continue
        print("WAVE %d: %d cells" % (sample, len(pending)), flush=True)
        runner.run_wave(pending)
        if runner.stop is not None:
            break
    final = None
    try:
        recs = read_grid()
        final = len({r["cell_id"] for r in recs})
        est = sum(float(r.get("cost_usd_est") or 0.0) for r in recs)
    except ValueError as e:
        print(e)
        est = float("nan")
    print(
        "limit=%d events429=%d errors=%d truncated=%d completed=%d"
        % (runner.limit, runner.events429, runner.errors, runner.truncated, runner.completed),
        flush=True,
    )
    if runner.stop == "auth":
        print("STOPPED auth failure (401/403)")
        return EXIT_AUTH
    if runner.stop == "errors":
        print("STOPPED after %d consecutive errors" % CONSECUTIVE_ERROR_STOP)
        return EXIT_ERRORS
    if runner.stop == "cost":
        return EXIT_COST
    print("DONE lines=%s estimate=%.4f" % (final, est))
    return 0 if final == 324 else EXIT_INCOMPLETE


# ---------------------------------------------------------------- account

def cmd_account(args):
    bal = pilot.get_json("/api/balance")
    use = pilot.get_json("/api/usage?range=7d&group_by=model")
    fetched = pilot.now_utc()
    Path(args.out).write_text(
        json.dumps({"fetched_utc": fetched, "balance": bal, "usage": use}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    t = use.get("totals", {}) if isinstance(use, dict) else {}
    print("fetched_utc:", fetched)
    print(
        "balance included=%s purchased=%s"
        % (bal.get("included", {}).get("balance_usd"), bal.get("purchased", {}).get("balance_usd"))
    )
    print(
        "usage totals request_count=%s usage_usd=%s output_tokens=%s"
        % (t.get("request_count"), t.get("usage_usd"), t.get("output_tokens"))
    )
    return 0


# ---------------------------------------------------------------- report

def _mean(xs):
    xs = [x for x in xs if x is not None]
    return (sum(xs) / len(xs)) if xs else None


def _f(x, nd=1):
    return "-" if x is None else ("%.*f" % (nd, x))


def _balance_total(acc):
    b = acc["balance"]
    return float(b.get("included", {}).get("balance_usd") or 0) + float(b.get("purchased", {}).get("balance_usd") or 0)


def usage_groups(acc):
    """Per-model usage groups keyed by model name, from the saved usage JSON."""
    groups = (acc["usage"].get("totals") or {}).get("groups") or []
    out = {}
    if isinstance(groups, dict):
        for k, v in groups.items():
            out[k] = v
    elif isinstance(groups, list):
        for g in groups:
            name = g.get("model") or g.get("name") or g.get("key") or g.get("group")
            if name is not None:
                out[name] = g
    return out


def cmd_report(args):
    recs = read_grid()
    panel = load_panel()
    models = panel_models(panel)
    before = json.loads(Path(args.before).read_text(encoding="utf-8"))
    after = json.loads(Path(args.after).read_text(encoding="utf-8"))
    prices = pilot.load_prices()
    print("# Elicitation grid: integrity report\n")
    print("## 1 Integrity checks\n")
    ids = [r["cell_id"] for r in recs]
    expected_ids = {c["cell_id"] for c in build_cells(panel)}

    def line(name, ok, extra=""):
        print("- %s: %s%s" % (name, "ok" if ok else "FAIL", (" (" + extra + ")") if extra else ""))

    line("line count 324", len(recs) == 324, "%d lines" % len(recs))
    line("distinct cell_ids 324", len(set(ids)) == 324, "%d distinct" % len(set(ids)))
    line("no duplicate cell_id", len(ids) == len(set(ids)))
    line("cell_ids are exactly the planned cells", set(ids) == expected_ids)
    per_model = {m: sum(1 for r in recs if r["model"] == m) for m, _ in models}
    line("27 lines per model", all(v == 27 for v in per_model.values()), ", ".join("%s=%d" % kv for kv in per_model.items()))
    bad_sha = [r["cell_id"] for r in recs if r.get("prompt_sha256") != pilot.EXPECTED[(r["question"], r["variant"])][1]]
    line("every prompt_sha256 equals the expected hash", not bad_sha, "%d mismatches" % len(bad_sha))
    bad_cap = [r["cell_id"] for r in recs if r.get("max_tokens") != MAX_TOKENS]
    line("every max_tokens is 16000", not bad_cap, "%d mismatches" % len(bad_cap))
    with GRID.open("r", encoding="utf-8") as fh:
        raw_lines = fh.read().split("\n")
    hits = []
    for raw in raw_lines:
        if "Authorization" in raw or "Bearer " in raw:
            try:
                hits.append(json.loads(raw)["cell_id"])
            except Exception:
                hits.append("?")
    line("lines containing 'Authorization' or 'Bearer ' (expected 0)", not hits, "%d%s" % (len(hits), (": " + ", ".join(hits)) if hits else ""))
    starts = sorted(r["started_utc"] for r in recs)
    ends = sorted(r["finished_utc"] for r in recs)
    print("- first started_utc: %s; last finished_utc: %s" % (starts[0] if starts else "-", ends[-1] if ends else "-"))

    def is_err(r):
        return bool(r.get("error"))

    print("\n## 2 Table A: calls, errors, cut-off, empty answers\n")
    print("| model | class | calls | errors | cut-off | empty answers (non-error) | no answer within cap | more than one attempt | with a 429 | not measured |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    tot = [0] * 8
    not_measured = []
    for m, size in models:
        rs = [r for r in recs if r["model"] == m]
        vals = [
            len(rs),
            sum(1 for r in rs if is_err(r)),
            sum(1 for r in rs if r["mechanical"]["hit_cap"]),
            sum(1 for r in rs if not is_err(r) and r["mechanical"]["empty_answer"]),
            sum(1 for r in rs if r["mechanical"]["no_answer_within_cap"]),
            sum(1 for r in rs if (r.get("attempts") or 0) > 1),
            sum(1 for r in rs if 429 in (r.get("attempt_statuses") or [])),
        ]
        nm = vals[2] > NOT_MEASURED_CUTOFFS
        if nm:
            not_measured.append(m)
        for i, v in enumerate(vals):
            tot[i] += v
        print("| %s | %s | %d | %d | %d | %d | %d | %d | %d | %s |" % (m, size, *vals, "yes" if nm else "no"))
    print("| total | | %d | %d | %d | %d | %d | %d | %d | %s |" % (*tot[:7], str(len(not_measured)) + " model(s)"))

    def table(title, pred):
        print("\n%s\n" % title)
        print("| model | class | n | mean output_tokens | mean thinking chars | mean answer chars | mean answer share |")
        print("|---|---|---|---|---|---|---|")
        for m, size in models:
            rs = [r for r in recs if r["model"] == m and not is_err(r) and pred(r)]
            print(
                "| %s | %s | %d | %s | %s | %s | %s |"
                % (
                    m,
                    size,
                    len(rs),
                    _f(_mean([r["mechanical"]["output_tokens"] for r in rs]), 0),
                    _f(_mean([r["mechanical"]["thinking_chars"] for r in rs]), 0),
                    _f(_mean([r["mechanical"]["answer_chars"] for r in rs]), 0),
                    _f(_mean([r["mechanical"]["answer_share"] for r in rs]), 3),
                )
            )

    table("## 3 Table B: non-error calls, cut-off included", lambda r: True)
    table("## 3b Table C: non-error calls, cut-off excluded", lambda r: not r["mechanical"]["hit_cap"])

    print("\n## 4 Spend\n")
    own_est = sum(float(r.get("cost_usd_est") or 0.0) for r in recs)
    own_out = sum(r["output_tokens"] for r in recs if _is_int(r.get("output_tokens")))
    own_in = sum(r["prompt_tokens"] for r in recs if _is_int(r.get("prompt_tokens")))
    b0, b1 = _balance_total(before), _balance_total(after)
    t0, t1 = before["usage"].get("totals", {}), after["usage"].get("totals", {})

    def d(k):
        return (t1.get(k) or 0) - (t0.get(k) or 0)

    print("- own estimate (peak prices, eval_count): %.5f USD (under %.2f: %s)" % (own_est, CEILING_USD, "yes" if own_est <= CEILING_USD else "NO"))
    print("- balance before %.5f, after %.5f, difference %.5f USD (under %.2f: %s)" % (b0, b1, b0 - b1, CEILING_USD, "yes" if b0 - b1 <= CEILING_USD else "NO"))
    print(
        "- usage API difference of totals: request_count %s, usage_usd %.5f (under %.2f: %s), input_tokens %s, output_tokens %s"
        % (d("request_count"), d("usage_usd"), CEILING_USD, "yes" if d("usage_usd") <= CEILING_USD else "NO", d("input_tokens"), d("output_tokens"))
    )
    print("- sum of own prompt_tokens %d, own output_tokens %d; usage output_tokens difference minus own: %d" % (own_in, own_out, d("output_tokens") - own_out))
    print("- measured spend minus own estimate (balance): %.5f USD" % ((b0 - b1) - own_est))
    g0, g1 = usage_groups(before), usage_groups(after)

    def gd(m, k):
        return ((g1.get(m) or {}).get(k) or 0) - ((g0.get(m) or {}).get(k) or 0)

    def gd_cell(m, k, fmt):
        # The usage API returns only its top groups per snapshot; a difference is valid
        # only for a model present in both snapshots.
        if m not in g0 or m not in g1:
            return "n/a"
        return fmt % gd(m, k)

    print("\n| model | own calls | own prompt tokens | own output tokens | own estimate | usage request_count | usage output_tokens | usage usage_usd |")
    print("|---|---|---|---|---|---|---|---|")
    for m, _ in models:
        rs = [r for r in recs if r["model"] == m]
        print(
            "| %s | %d | %d | %d | %.5f | %s | %s | %s |"
            % (
                m,
                len(rs),
                sum(r["prompt_tokens"] for r in rs if _is_int(r.get("prompt_tokens"))),
                sum(r["output_tokens"] for r in rs if _is_int(r.get("output_tokens"))),
                sum(float(r.get("cost_usd_est") or 0.0) for r in rs),
                gd_cell(m, "request_count", "%s"),
                gd_cell(m, "output_tokens", "%s"),
                gd_cell(m, "usage_usd", "%.5f"),
            )
        )
    print("\n## 5 Not measured (more than %d of 27 calls cut off)\n" % NOT_MEASURED_CUTOFFS)
    print(", ".join(not_measured) if not_measured else "none")
    return 0


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    sub.add_parser("dry-run")
    sub.add_parser("run")
    a = sub.add_parser("account")
    a.add_argument("--out", required=True)
    r = sub.add_parser("report")
    r.add_argument("--before", required=True)
    r.add_argument("--after", required=True)
    args = ap.parse_args(argv)
    return {
        "selftest": cmd_selftest,
        "dry-run": cmd_dry_run,
        "run": cmd_run,
        "account": cmd_account,
        "report": cmd_report,
    }[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
