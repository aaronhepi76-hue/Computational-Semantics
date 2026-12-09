"""Throwaway spike script (LLM-assisted): minimal chat client for the notation probe.

Calls POST https://ollama.com/api/chat without streaming. The API key is read from the
environment variable OLLAMA_API_KEY at call time and is never printed, logged or stored.
Standard library only. Failures are returned in the result dict, never raised.
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request

URL = "https://ollama.com/api/chat"
BACKOFF_S = (5, 15, 45)  # three retries -> four attempts at most
TIMEOUT_S = 800
TRANSPORT_STATUS = {429, 500, 502, 503, 504}
ERR_MAX = 500


def _short(text: str) -> str:
    return text[:ERR_MAX]


def _result(model: str) -> dict:
    return {
        "model": model,
        "content": None,
        "thinking": None,
        "prompt_tokens": None,
        "output_tokens": None,
        "latency_s": None,
        "truncated": False,
        "error": None,
        "done_reason": None,
        "cached_prompt_tokens": None,
        "attempts": 0,
        "http_status": None,
        "think_sent": None,
        "attempt_statuses": [],
    }


def _attempt(model: str, prompt: str, key: str, max_tokens: int, think):
    """One HTTP attempt. Returns (kind, status, payload) with kind in ok/transport/fatal."""
    body = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "options": {"num_predict": max_tokens},
    }
    if think is not None:
        body["think"] = think
    req = urllib.request.Request(
        URL,
        data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
            raw = resp.read().decode("utf-8")
            return "ok", resp.status, raw
    except urllib.error.HTTPError as e:
        try:
            raw = e.read().decode("utf-8", "replace")
            msg = json.loads(raw).get("error", raw)
        except Exception:
            msg = "unparsable error body"
        kind = "transport" if e.code in TRANSPORT_STATUS else "fatal"
        return kind, e.code, _short("HTTP %d: %s" % (e.code, msg))
    except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
        # never include the request object or headers in the message
        return "transport", None, _short("%s: %s" % (type(e).__name__, getattr(e, "reason", e)))


def chat(model: str, prompt: str, *, max_tokens: int = 8000, think: bool | None = None) -> dict:
    out = _result(model)
    out["think_sent"] = think
    key = os.environ.get("OLLAMA_API_KEY")
    if not key:
        out["error"] = "OLLAMA_API_KEY is not set"
        return out
    for attempt in range(len(BACKOFF_S) + 1):
        out["attempts"] = attempt + 1
        t0 = time.monotonic()
        kind, status, payload = _attempt(model, prompt, key, max_tokens, think)
        dt = time.monotonic() - t0
        out["http_status"] = status
        out["attempt_statuses"].append(status)
        if kind == "ok":
            try:
                data = json.loads(payload)
                msg = data["message"]
                out["content"] = msg.get("content")
                out["thinking"] = msg.get("thinking")
            except Exception as e:
                out["error"] = _short("bad response body: %s" % type(e).__name__)
                return out
            out["latency_s"] = dt
            out["done_reason"] = data.get("done_reason")
            out["truncated"] = data.get("done_reason") == "length"
            pt, ot = data.get("prompt_eval_count"), data.get("eval_count")
            out["cached_prompt_tokens"] = data.get("prompt_eval_cached_count")
            if isinstance(pt, int) and isinstance(ot, int) and not isinstance(pt, bool) and not isinstance(ot, bool):
                out["prompt_tokens"], out["output_tokens"] = pt, ot
            else:
                out["error"] = "usage fields missing"
            return out
        if kind == "fatal" or attempt == len(BACKOFF_S):
            out["error"] = payload
            out["content"] = out["thinking"] = None
            return out
        time.sleep(BACKOFF_S[attempt])
    return out  # unreachable


def _self_test() -> int:
    prompt = "Reply with the single word: ready"
    r = chat("gemma4:31b", prompt, max_tokens=8000, think=None)
    used = "gemma4:31b"
    if r["error"]:
        print("first model failed (%s); falling back to mimo-v2.6-flash" % r["error"])
        r = chat("mimo-v2.6-flash", prompt, max_tokens=8000, think=None)
        used = "mimo-v2.6-flash"
    shown = dict(r)
    shown["thinking"] = None if r["thinking"] is None else len(r["thinking"])
    print("model used:", used)
    print(json.dumps(shown, ensure_ascii=False, indent=1))
    ok = (
        r["error"] is None
        and isinstance(r["content"], str)
        and "ready" in r["content"].lower()
        and isinstance(r["prompt_tokens"], int)
        and isinstance(r["output_tokens"], int)
    )
    print("self-test:", "ok" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(_self_test())
    print("usage: client.py --self-test")
    sys.exit(2)
