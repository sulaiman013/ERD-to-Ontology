"""Asks every question at every level, several times, and saves each answer with its result rows. Never reads the answer key.

    python run.py --freeze                                                    once, before the first real run
    python run.py --models claude-haiku-5-5,claude-sonnet-5-6 --runs 3        the real run
    options: [--questions Q1,Q5] [--contexts model,model_page,model_measures,measures_only] [--budget 4.98]

Part 1's runner with three changes: the query is DAX instead of SQL, 'measures_only' sends a choice that translate.py turns into DAX,
and the result rows are saved with the answer. The way Claude is called, the single retry and the job order are the same.
An answer that is already saved is kept, so the same command also finishes a run that was stopped.
"""
import argparse
import concurrent.futures as cf
import datetime
import hashlib
import json
import pathlib
import random
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from decimal import Decimal

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_context import LEVELS, load_engine, load_model  # noqa: E402
from translate import OPERATORS, ChoiceError, Translator  # noqa: E402

TIME_LIMIT, ROW_LIMIT = 30, 200_000        # as in Part 1
START = """You are the data assistant of an insurance company. People ask you questions in plain words and you answer them from the company's Power BI semantic model.

What you know about the model is below. You cannot look at the data first.

"""
END = """If you cannot answer with what you know, you may instead ask one question back or say so:
{"action": "ask", "message": "<your question>"}
{"action": "cannot", "message": "<why>"}

"""
DAX_PROMPT = START + """Reply with one JSON object and nothing else:
{"action": "dax", "dax": "<one DAX query that starts with EVALUATE or DEFINE>", "message": "<one sentence for the person who asked>"}
""" + END
CHOICE_PROMPT = START + """You do not write code. You choose from the lists below, and a program turns your choice into a query.

Reply with one JSON object and nothing else:
{"action": "query", "measures": ["<measure>"], "group_by": ["<Table[Column]>"], "filters": [{"field": "<Table[Column] or measure>", "operator": "<operator>", "value": <value>}], "order": [{"field": "<Table[Column] or measure>", "direction": "<asc or desc>"}], "limit": <number or null>, "message": "<one sentence for the person who asked>"}
""" + END + f"""How your choice is read:
- Write every name exactly as it is in the lists. Use empty lists for what you do not need.
- The result has one row for each combination of the group_by columns for which at least one of your measures has a value. Without group_by it is one row.
- Without a measure, all columns must come from one table.
- Operators: {', '.join(OPERATORS)}. "in" and "not in" take a list of values. "is blank" and "is not blank" take no value.
- All filters must be true together. Dates are written as "YYYY-MM-DD".
- To filter or sort by a measure, name it in measures too. To sort by a column, name it in group_by too. A limit needs an order.

"""
PROMPT = {"model": DAX_PROMPT, "model_page": DAX_PROMPT, "model_measures": DAX_PROMPT, "measures_only": CHOICE_PROMPT}
ACTION = {"model": "dax", "model_page": "dax", "model_measures": "dax", "measures_only": "query"}


class Stop(Exception):
    """The run cannot go on: the engine is gone or the budget is used. The answer is not saved."""


# ------------------------------------------------------------------ calling Claude, exactly as in Part 1
exe, box, lock, spent = shutil.which("claude"), tempfile.mkdtemp(prefix="assistant-"), threading.Lock(), [0.0, 0]


def call(model, system, prompt):
    f = pathlib.Path(box) / f"{threading.get_ident()}.txt"
    f.write_text(system, encoding="utf-8")
    t = time.time()
    r = subprocess.run([exe, "-p", "--model", model, "--system-prompt-file", str(f), "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"],
                       input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180, cwd=box)
    d = json.loads(r.stdout)
    with lock:
        spent[0] += d.get("total_cost_usd") or 0
        spent[1] += 1
    if d.get("is_error"):
        raise RuntimeError(str(d.get("result"))[:200])
    return d["result"], d.get("total_cost_usd") or 0, int((time.time() - t) * 1000), d.get("usage", {})


def parse(text, action):
    d = json.loads(re.search(r"\{.*\}", text, re.S).group(0), strict=False)
    assert d.get("action") in (action, "ask", "cannot")
    return d


def plain(v):
    return float(v) if isinstance(v, Decimal) else v.isoformat() if isinstance(v, (datetime.date, datetime.datetime)) else str(v)


# ------------------------------------------------------------------ one answer
class Runner:
    def __init__(self, home, questions, out, budget):
        self.home, self.out, self.budget = pathlib.Path(home), pathlib.Path(out), budget
        self.questions = {q["id"]: q["question"] for q in json.loads(pathlib.Path(questions).read_text(encoding="utf-8"))}
        self.context = {level: (self.home / "context" / f"{level}.md").read_text(encoding="utf-8") for level in LEVELS}
        self.translator = Translator(load_model(self.home / "context/model.json"))
        self.run_dax, self.halted = load_engine(self.home), ""
        self.before = sum(json.loads(p.read_text(encoding="utf-8")).get("cost_usd") or 0 for p in self.home.glob("runs*/*/*/Q*.json"))
        self.engine_ok()

    def engine_ok(self):
        for attempt in range(3):
            try:
                return self.run_dax('EVALUATE ROW("ok", 1)', timeout=TIME_LIMIT)
            except Exception as e:
                if attempt == 2:
                    self.halted = f"the engine does not answer: {str(e)[:200]}"
                    raise Stop(self.halted) from None
                time.sleep(2)

    def ask_claude(self, *question):
        if self.halted:
            raise Stop(self.halted)
        if self.before + spent[0] >= self.budget:
            self.halted = f"the budget of ${self.budget:.2f} is used"
            raise Stop(self.halted)
        return call(*question)

    def execute(self, level, d):
        """Runs what the chatbot sent. Returns what to save: the DAX, and either the rows or the error."""
        got = {"dax": d.get("dax"), "columns": None, "rows": None, "row_count": None, "query_ms": None, "error": None, "error_from": None}
        if level == "measures_only":
            got["choice"] = {k: v for k, v in d.items() if k not in ("action", "message")}
            try:
                got["dax"] = self.translator.translate(d)["dax"]
            except ChoiceError as e:
                return {**got, "error": str(e)[:600], "error_from": "translator"}
        t = time.time()
        try:
            if not isinstance(got["dax"], str) or not got["dax"].strip():
                raise ValueError("The reply holds no DAX query.")
            r = self.run_dax(got["dax"], timeout=TIME_LIMIT)
        except Exception as e:
            self.engine_ok()        # a query that fails is an answer, an engine that is closed is not
            return {**got, "error": str(e)[:600], "error_from": "engine", "query_ms": int((time.time() - t) * 1000)}
        rows = [list(row) for row in r["rows"]]
        return {**got, "columns": list(r["columns"]), "rows": rows if len(rows) <= ROW_LIMIT else rows[:5], "row_count": len(rows), "query_ms": int((time.time() - t) * 1000)}

    def one(self, job):
        model, level, qid, n = job
        out = self.out / model.replace("/", "_") / level / f"{qid}-{n}.json"
        if out.exists():
            return "kept"
        try:
            rec = self.answer(model, level, qid, n)
        except Stop as e:
            return f"STOPPED {e}"
        except Exception as e:
            return f"FAILED {job}: {str(e)[:300]}"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(rec, indent=None, ensure_ascii=False, default=plain), encoding="utf-8")
        return "done"

    def answer(self, model, level, qid, n):
        system, question = PROMPT[level] + self.context[level], self.questions[qid]
        rec = {"model": model, "context": level, "question_id": qid, "run": n, "first_error": None}
        for attempt in range(3):
            try:
                text, cost, ms, usage = self.ask_claude(model, system, question)
                break
            except Stop:
                raise
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(5 * (attempt + 1))
        rec.update(raw=text, cost_usd=cost, ms=ms, usage={k: v for k, v in usage.items() if k.endswith("tokens")})
        try:
            d = parse(text, ACTION[level])
        except Exception:
            d = {"action": "error", "message": "not the JSON that was asked for"}
        result = self.execute(level, d) if d["action"] == ACTION[level] else {}
        if result.get("error"):
            first = result
            rec.update(first_error=first["error"], first_error_from=first["error_from"], first_dax=first["dax"], first_choice=first.get("choice"))
            sent = ("query", first["dax"]) if level != "measures_only" else ("choice", json.dumps(first["choice"], ensure_ascii=False))
            try:
                text, cost, ms, _ = self.ask_claude(model, system, f"{question}\n\nYour first {sent[0]} was:\n{sent[1]}\n\nIt failed with this error:\n{first['error']}\n\nReply again in the same JSON form.")
                rec["cost_usd"] += cost
                rec["ms"] += ms
                rec["raw_retry"] = text
                d = parse(text, ACTION[level])
                result = self.execute(level, d) if d["action"] == ACTION[level] else {}
            except Stop:
                raise
            except Exception as e:
                rec["retry_error"] = str(e)[:200]
        return {**rec, "action": d["action"], "message": d.get("message"), **result}


# ------------------------------------------------------------------ freezing: nothing may change after the first real run
def frozen_files():
    names = ["TEST-DESIGN.md", "BUILDER-BRIEF.md", "PREDICTIONS.md", "MODEL-NOTES.md", "build_context.py", "translate.py", "run.py", "score.py", "test_score.py", "test_pipeline.py", "engine.py", "describe_model.py",
             "context/model.json", "context/empty_columns.json", "context/model.md", "context/model_page.md", "context/model_measures.md", "context/measures_only.md",
             "../part-1/score.py", "../part-1/DECISIONS.md", "../part-1/context/independent.md", "../part-1/round-3/results.csv", "../questions/questions.json", "../answer_key/answer_key.json"]
    names += sorted(p.relative_to(HERE).as_posix() for p in (HERE / "model").rglob("*.tmdl"))
    return names + sorted("../answer_key/results/" + p.name for p in (HERE / "../answer_key/results").glob("*.csv"))


def fingerprint():
    return "".join(f"{hashlib.sha256((HERE / n).read_bytes()).hexdigest()} *{n}\n" for n in frozen_files())


def must_be_frozen(saved, now):
    if not saved.exists():
        raise SystemExit("Freeze the files first: python run.py --freeze")
    if saved.read_text(encoding="utf-8") != now:
        raise SystemExit("A file changed after it was frozen. Compare with: sha256sum -c FROZEN.txt")


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--freeze", action="store_true")
    a.add_argument("--models", default="")
    a.add_argument("--runs", type=int, default=3)
    a.add_argument("--questions", default="")
    a.add_argument("--contexts", default=",".join(LEVELS))
    a.add_argument("--workers", type=int, default=8)
    a.add_argument("--budget", type=float, default=4.98, help="stop before the saved answers cost more than this, in dollars at list price. 5 minus the two trial calls")
    a.add_argument("--home", default=str(HERE), help="another folder with context/ and engine.py, for trying things out")
    a.add_argument("--ask", default=str(HERE / "../questions/questions.json"))
    a.add_argument("--out", default="runs")
    a = a.parse_args(argv)
    lines = HERE / "FROZEN.txt"
    if a.freeze:
        if lines.exists():
            raise SystemExit("FROZEN.txt is already there. If something had to change, rename it and write down why.")
        lines.write_text(fingerprint(), encoding="utf-8", newline="\n")
        return print(f"{len(frozen_files())} files frozen in {lines.name}")
    if not a.models:
        raise SystemExit("Name the models with --models")
    if pathlib.Path(a.home).resolve() == HERE:
        must_be_frozen(lines, fingerprint() if lines.exists() else "")
    try:
        runner = Runner(a.home, a.ask, pathlib.Path(a.home) / a.out, a.budget)
    except Stop as e:
        raise SystemExit(str(e))
    asked = a.questions.split(",") if a.questions else list(runner.questions)
    jobs = [(m, c, q, n) for m in a.models.split(",") for c in a.contexts.split(",") for q in asked for n in range(1, a.runs + 1)]
    random.Random(7).shuffle(jobs)
    t, tally = time.time(), {}
    with cf.ThreadPoolExecutor(a.workers) as pool:
        for r in pool.map(runner.one, jobs):
            word = r.split()[0].lower()
            tally[word] = tally.get(word, 0) + 1
            if word == "failed" or (word == "stopped" and tally[word] == 1):
                print(r)
    print(tally, f"calls {spent[1]}, list price ${spent[0]:.2f}, saved before ${runner.before:.2f}, {time.time() - t:.0f} s")


if __name__ == "__main__":
    main()
