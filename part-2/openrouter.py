"""Asks a model on OpenRouter with exactly the prompts of the test. run.py stays frozen: this only takes the place of its call().

    set OPENROUTER_KEY_FILE (a file outside this folder) or OPENROUTER_API_KEY, then
    python openrouter.py --models deepseek/deepseek-v4.1-flash-1214 --runs 3 --out runs-deepseek --budget 0.1

The key is read when it is needed. It is never printed or saved.
"""
import json, os, pathlib, time, urllib.error, urllib.request
import run

MODEL = "deepseek/deepseek-v4.1-flash-1214"
ALLOWED = {MODEL}     # the OpenRouter key is for this one model only


def _key():
    f = os.environ.get("OPENROUTER_KEY_FILE")
    k = pathlib.Path(f).read_text(encoding="utf-8").strip() if f else os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not k:
        raise run.Stop("No OpenRouter key: set OPENROUTER_KEY_FILE or OPENROUTER_API_KEY.")
    return k


def call(model, system, prompt):
    if model not in ALLOWED:
        raise run.Stop(f"{model} may not use the OpenRouter key. Only {MODEL} may.")
    body = json.dumps({"model": model, "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}], "usage": {"include": True}}).encode()
    t = time.time()
    ask = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", body, {"Authorization": "Bearer " + _key(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(ask, timeout=180) as h:
            d = json.load(h)
    except urllib.error.HTTPError as e:
        text = e.read()[:200].decode("utf-8", "replace")
        if e.code in (401, 402, 403):
            raise run.Stop(f"OpenRouter refused: HTTP {e.code}") from None
        raise RuntimeError(f"HTTP {e.code}: {text}") from None
    if "error" in d:
        raise RuntimeError(str(d["error"])[:200])
    u = d.get("usage") or {}
    cost = float(u.get("cost") or 0)
    with run.lock:
        run.spent[0] += cost
        run.spent[1] += 1
    return d["choices"][0]["message"]["content"] or "", cost, int((time.time() - t) * 1000), {"input_tokens": u.get("prompt_tokens"), "output_tokens": u.get("completion_tokens")}


if __name__ == "__main__":
    run.call = call
    run.main()
