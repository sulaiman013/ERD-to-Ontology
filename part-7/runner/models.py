"""The two models. Both get the same system text and the same prompt, and give back one text.

DeepSeek goes through OpenRouter, and nothing else may use that key.
Claude goes through 'claude -p' and the signed-in plan only: no key, no tools, no settings, no project files, from an empty folder.
What the claude command line still adds by itself: see isolation.py.
"""
import atexit
import json
import os
import pathlib
import re
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.error
import urllib.request

from common import DEEPSEEK, OPUS, Stop

ALLOWED = {DEEPSEEK}
EFFORT = "medium"        # what the claude command line uses by default, as in Parts 1 to 4. Written down so that it cannot change by itself
PLAN_LIMIT = re.compile(r"limit|quota|credit|log ?in|billing|subscription", re.I)
EMPTY = pathlib.Path("C:/tmp/assistant") if os.name == "nt" else pathlib.Path("/tmp/assistant")        # a folder whose name says nothing
texts = None
lock = threading.Lock()


def reply(text, tokens_in, tokens_out, cached, cost, start, **more):
    return {"text": text or "", "tokens_in": tokens_in or 0, "tokens_out": tokens_out or 0, "tokens_cached": cached or 0, "cost_usd": float(cost or 0), "seconds": round(time.time() - start, 2), **more}


def openrouter_key():
    import keyring
    key = keyring.get_password("openrouter-blog", "key")
    if not key:
        raise Stop("The OpenRouter key is not in the Windows Credential Manager.")
    return key


def deepseek(system, prompt, model=DEEPSEEK):
    if model not in ALLOWED:
        raise Stop(f"{model} may not use the OpenRouter key. Only {DEEPSEEK} may.")
    body = json.dumps({"model": model, "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}], "usage": {"include": True}}).encode()
    start = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", body, {"Authorization": "Bearer " + openrouter_key(), "Content-Type": "application/json"}), timeout=240) as h:
            d = json.load(h)
    except urllib.error.HTTPError as e:
        if e.code in (401, 402, 403):
            raise Stop(f"OpenRouter refused: HTTP {e.code}") from None
        raise RuntimeError(f"OpenRouter HTTP {e.code}: {e.read()[:200].decode('utf-8', 'replace')}") from None
    if "error" in d or not d.get("choices"):
        raise RuntimeError(f"OpenRouter: {str(d.get('error'))[:200]}")
    u, choice = d.get("usage") or {}, d["choices"][0]
    return reply(choice["message"].get("content"), u.get("prompt_tokens"), u.get("completion_tokens"), (u.get("prompt_tokens_details") or {}).get("cached_tokens"), u.get("cost"), start,
                 model=d.get("model"), provider=d.get("provider"), finish=choice.get("finish_reason"))


def claude_command(system_file):
    return [shutil.which("claude"), "-p", "--model", OPUS, "--effort", EFFORT, "--system-prompt-file", str(system_file), "--tools", "", "--setting-sources", "", "--strict-mcp-config",
            "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]


def claude_environment():
    """Nothing that a surrounding the claude command line left behind, and no key: only the signed-in plan is left."""
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(("CLAUDE", "ANTHROPIC", "AI_AGENT"))}
    return {**env, "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_NO_MODEL_FALLBACK": "1"}


def empty_folder():
    EMPTY.mkdir(parents=True, exist_ok=True)
    if any(EMPTY.iterdir()):
        raise Stop(f"{EMPTY} has to be empty.")
    return EMPTY


def system_file(system):
    """Outside the empty folder, one file per thread."""
    global texts
    with lock:
        if texts is None:
            texts = pathlib.Path(tempfile.mkdtemp(prefix="assistant-text-"))
            atexit.register(shutil.rmtree, texts, ignore_errors=True)
    path = texts / f"{threading.get_ident()}.txt"
    path.write_text(system, encoding="utf-8", newline="\n")
    return path


def opus(system, prompt):
    start = time.time()
    r = subprocess.run(claude_command(system_file(system)), input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=400, cwd=empty_folder(), env=claude_environment())
    try:
        d = json.loads(r.stdout)
    except ValueError:
        raise RuntimeError(f"claude gave no answer: {(r.stdout or r.stderr)[:200]}") from None
    if d.get("is_error"):
        said = str(d.get("result"))[:200]
        if PLAN_LIMIT.search(said):
            raise Stop(f"the Claude plan does not go on: {said}")
        raise RuntimeError(f"claude: {said}")
    used = list(d.get("modelUsage") or {})
    if not any(m.startswith(OPUS) for m in used):
        raise Stop(f"Another model answered: {used}")
    u = d.get("usage") or {}
    cached = u.get("cache_read_input_tokens") or 0
    return reply(d.get("result"), (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + cached, u.get("output_tokens"), cached, d.get("total_cost_usd"), start, model=" ".join(used))


CALL = {DEEPSEEK: deepseek, OPUS: opus}
AT_ONCE = {DEEPSEEK: 8, OPUS: 4}
