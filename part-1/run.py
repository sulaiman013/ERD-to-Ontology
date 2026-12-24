"""Asks every question in every context, several times, and saves each answer. Never reads the answer key.
   python run.py --models claude-haiku-5-5,claude-sonnet-5-6 --runs 3 [--questions Q1,Q5] [--contexts names,erd,erd_definitions]"""
import argparse, concurrent.futures as cf, json, os, pathlib, random, re, shutil, subprocess, tempfile, threading, time, urllib.error, urllib.request
import duckdb
here = pathlib.Path(__file__).parent; a = argparse.ArgumentParser(); a.add_argument("--models", required=True); a.add_argument("--runs", type=int, default=3); a.add_argument("--questions", default=""); a.add_argument("--contexts", default="names,erd,erd_definitions"); a.add_argument("--workers", type=int, default=8); a.add_argument("--out", default="runs"); a.add_argument("--definitions", default="definitions.md", help="the page of definitions, a file in context/"); a.add_argument("--note", default="", help="a file from context/ added to every context alike"); a = a.parse_args()
read = lambda n: (here / "context" / n).read_text(encoding="utf-8")
QS = {q["id"]: q["question"] for q in json.loads((here / "../questions/questions.json").read_text(encoding="utf-8"))}
CONTEXT = {"names": lambda: read("names.md"), "erd": lambda: read("erd.md"), "erd_definitions": lambda: read("erd.md") + "\n# What the business words mean\n\n" + read(a.definitions)}
SYSTEM = """You are the data assistant of an insurance company. People ask you questions in plain words and you answer them from the company's DuckDB database.

What you know about the database is below. You cannot look at the data first.

Reply with one JSON object and nothing else:
{"action": "sql", "sql": "<one DuckDB SELECT statement>", "message": "<one sentence for the person who asked>"}
If you cannot answer with what you know, you may instead ask one question back or say so:
{"action": "ask", "message": "<your question>"}
{"action": "cannot", "message": "<why>"}

"""
exe, box, lock, spent = shutil.which("claude"), tempfile.mkdtemp(prefix="assistant-"), threading.Lock(), [0.0, 0]
def key():
    """The OpenRouter key: from this window, or from the Windows user settings. It is never printed or saved."""
    k = os.environ.get("OPENROUTER_API_KEY")
    if not k and os.name == "nt":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h: k = winreg.QueryValueEx(h, "OPENROUTER_API_KEY")[0]
        except OSError: pass
    if not k: raise SystemExit("No OpenRouter key on this PC. Set OPENROUTER_API_KEY first.")
    return k
def call_openrouter(model, system, prompt):
    body = json.dumps({"model": model, "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}], "usage": {"include": True}}).encode(); t = time.time()
    q = urllib.request.Request(os.environ.get("OPENROUTER_URL", "https://openrouter.ai/api/v1/chat/completions"), body, {"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(q, timeout=180) as h: d = json.load(h)
    except urllib.error.HTTPError as e: raise RuntimeError(f"HTTP {e.code}: {e.read()[:200].decode('utf-8', 'replace')}") from None
    if "error" in d: raise RuntimeError(str(d["error"])[:200])
    u = d.get("usage", {}); cost = float(u.get("cost") or 0)
    with lock: spent[0] += cost; spent[1] += 1
    return d["choices"][0]["message"]["content"] or "", cost, int((time.time() - t) * 1000), {"input_tokens": u.get("prompt_tokens"), "output_tokens": u.get("completion_tokens")}
def call(model, system, prompt):
    if "/" in model: return call_openrouter(model, system, prompt)
    f = pathlib.Path(box) / f"{threading.get_ident()}.txt"; f.write_text(system, encoding="utf-8"); t = time.time()
    r = subprocess.run([exe, "-p", "--model", model, "--system-prompt-file", str(f), "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"], input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180, cwd=box)
    d = json.loads(r.stdout); 
    if d.get("is_error"): raise RuntimeError(str(d.get("result"))[:200])
    with lock: spent[0] += d.get("total_cost_usd") or 0; spent[1] += 1
    return d["result"], d.get("total_cost_usd") or 0, int((time.time() - t) * 1000), d.get("usage", {})
def parse(text):
    m = re.search(r"\{.*\}", text, re.S); d = json.loads(m.group(0), strict=False); assert d.get("action") in ("sql", "ask", "cannot"); return d
def fails(sql):
    c = duckdb.connect(str(here / "../data/pilot.duckdb"), read_only=True); stop = threading.Timer(30, c.interrupt); stop.start()
    try: c.execute(sql).fetchmany(5); return None
    except Exception as e: return str(e)[:600]
    finally: stop.cancel(); c.close()
def one(job):
    model, ctx, qid, n = job; out = here / a.out / model.replace("/", "_") / ctx / f"{qid}-{n}.json"
    if out.exists(): return "kept"
    system, rec = SYSTEM + CONTEXT[ctx]() + (read(a.note) if a.note else ""), {"model": model, "context": ctx, "question_id": qid, "run": n, "first_error": None}
    for attempt in range(3):
        try: text, cost, ms, usage = call(model, system, QS[qid]); break
        except Exception as e:
            if attempt == 2: return f"FAILED {job}: {e}"
            time.sleep(5 * (attempt + 1))
    rec.update(raw=text, cost_usd=cost, ms=ms, usage={k: v for k, v in usage.items() if k.endswith("tokens")})
    try: d = parse(text)
    except Exception: d = {"action": "error", "message": "not the JSON that was asked for"}
    if d["action"] == "sql" and (err := fails(d.get("sql", ""))):
        rec.update(first_error=err, first_sql=d.get("sql"))
        try:
            text, cost, ms, _ = call(model, system, f"{QS[qid]}\n\nYour first query was:\n{d.get('sql')}\n\nIt failed with this error:\n{err}\n\nReply again in the same JSON form."); rec["cost_usd"] += cost; rec["ms"] += ms; rec["raw_retry"] = text; d = parse(text)
        except Exception as e: rec["retry_error"] = str(e)[:200]
    rec.update(action=d["action"], sql=d.get("sql"), message=d.get("message")); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8"); return "done"
KEY = key() if "/" in a.models else None
qs = a.questions.split(",") if a.questions else list(QS); jobs = [(m, c, q, n) for m in a.models.split(",") for c in a.contexts.split(",") for q in qs for n in range(1, a.runs + 1)]; random.Random(7).shuffle(jobs); t = time.time(); tally = {}
with cf.ThreadPoolExecutor(a.workers) as pool:
    for r in pool.map(one, jobs):
        tally[r if r in ("done", "kept") else "failed"] = tally.get(r if r in ("done", "kept") else "failed", 0) + 1
        if r.startswith("FAILED"): print(r)
print(tally, f"calls {spent[1]}, list price ${spent[0]:.2f}, {time.time() - t:.0f} s")
