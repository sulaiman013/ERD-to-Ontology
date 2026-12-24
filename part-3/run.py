"""Asks every question in three setups, several times, and saves what the AI said, what it sent and what came back.

    python run.py --check                                   are all three setups ready? No AI model is called
    python run.py --dry                                     what the whole test will cost. No AI model is called
    python run.py --freeze                                  once, before the first real run
    python run.py --models deepseek,haiku --round 1         the real run. Then --round 2
    python run.py --models opus --round 1
    options: [--set sealed|open|check] [--setups sql,powerbi,layer] [--questions A1,A2] [--runs 3] [--seconds 50]

The three setups:
    sql       the ERD and the page of definitions of Part 1. The AI writes SQL, DuckDB runs it
    powerbi   the model with measures and descriptions of Part 2. The AI writes DAX, Power BI Desktop runs it
    layer     context/layer.md. The AI sends a request, layer/engine.py turns it into SQL and runs it, or refuses it with a reason

The way each AI is called is Part 2's: run.py there for Claude, openrouter.py for DeepSeek. That key works for DeepSeek only.
Everybody gets one retry: with the error, or with the reason of the refusal. A refusal is not an error, it is saved apart.
From a question file only 'id' and 'question' are kept. The accepted answers are never read here.
An answer that is already saved is kept, so the same command also finishes a run that was stopped.
"""
import argparse
import atexit
import concurrent.futures as cf
import datetime
import hashlib
import importlib.util
import json
import math
import pathlib
import random
import re
import shutil
import sys
import tempfile
import threading
import time
from decimal import Decimal

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
PILOT, PART2 = HERE.parent, HERE.parent / "part-2"
sys.path.insert(0, str(PART2))
import run as part2  # noqa: E402    openrouter.py looks for Part 2's runner under the name 'run'
import openrouter  # noqa: E402
if pathlib.Path(part2.__file__).resolve().parent != PART2:
    raise SystemExit("Load this file under another name than 'run': that name belongs to Part 2's runner here.")
Stop = part2.Stop

SETUPS = ("sql", "powerbi", "layer")
TIME_LIMIT, ROW_LIMIT = part2.TIME_LIMIT, part2.ROW_LIMIT
MODELS = {"deepseek": openrouter.MODEL, "haiku": "claude-haiku-5-5", "opus": "claude-opus-5-6"}
# Every place the runner reads from or writes to. The test puts stand-ins here.
PLACES = {
    "home": HERE,
    "database": PILOT / "data/pilot.duckdb",
    "erd": PILOT / "part-1/context/erd.md", "page": PILOT / "part-1/context/independent.md", "empty": PILOT / "part-1/context/empty_columns.md",
    "powerbi": PART2,
    "layer_engine": HERE / "layer/engine.py", "layer_context": HERE / "context/layer.md",
    "sealed": HERE / "questions/SEALED.json", "open": HERE / "questions/open.json", "check": PILOT / "questions/questions.json",
}

# ------------------------------------------------------------------ what the AI reads
# The words are those of Parts 1 and 2. What differs between the setups is what they have to differ in.
SQL_PROMPT = """You are the data assistant of an insurance company. People ask you questions in plain words and you answer them from the company's DuckDB database.

What you know about the database is below. You cannot look at the data first.

Reply with one JSON object and nothing else:
{"action": "sql", "sql": "<one DuckDB SELECT statement>", "message": "<one sentence for the person who asked>"}
If you cannot answer with what you know, you may instead ask one question back or say so:
{"action": "ask", "message": "<your question>"}
{"action": "cannot", "message": "<why>"}

"""
LAYER_PROMPT = """You are the data assistant of an insurance company. People ask you questions in plain words and you answer them from the company's semantic layer.

What you know about the layer is below. You cannot look at the data first.

You do not write code. You send a request, and the layer turns it into a query. If it cannot, it refuses and says why.

Reply with one JSON object and nothing else:
{"action": "request", "metrics": ["<metric>"], "group_by": ["<dimension>"], "filters": [{"field": "<dimension or metric>", "operator": "<operator>", "value": <value>}], "order": [{"field": "<dimension or metric>", "direction": "<asc or desc>"}], "limit": <number or null>, "message": "<one sentence for the person who asked>"}
""" + part2.END + """Write every name exactly as it is in the lists below. Use empty lists for what you do not need. An example below may leave out "action" and "message". Your reply needs both.

"""
# No setup is told what day it is, as in Parts 1 and 2. To change that for all three alike, before the freeze: TODAY = "Today is 24 December 2026.\n\n"
TODAY = "Today is 24 December 2026.\n\n"
ACTION = {"sql": "sql", "powerbi": "dax", "layer": "request"}
WORD = {"sql": "query", "powerbi": "query", "layer": "request"}


def read(place):
    return pathlib.Path(place).read_text(encoding="utf-8")


def system_prompt(setup):
    if setup == "sql":        # built the way Part 1's round 3 built it, the best setup of that part
        return TODAY + SQL_PROMPT + read(PLACES["erd"]) + "\n# What the business words mean\n\n" + read(PLACES["page"]) + read(PLACES["empty"])
    if setup == "powerbi":
        return TODAY + part2.PROMPT["model_measures"] + read(PLACES["powerbi"] / "context/model_measures.md")
    return TODAY + LAYER_PROMPT + read(PLACES["layer_context"])


# ------------------------------------------------------------------ what it costs
# Measured on the 761 answers of Part 2 that needed no retry: tokens the AI reads = per character of the prompt * its length + a fixed part.
# Dollars per million tokens, as they came back with those answers. the claude command line keeps most of the prompt in a cache: about 800 tokens per call are new.
# 'call' is a small fixed amount that every the claude command line call showed, in millionths of a dollar.
TOKENS = {"deepseek": (0.213, 315), "haiku": (0.294, 1458), "opus": (0.305, 1388)}
PRICE = {"deepseek": {"new": 0.035, "out": 0.217}, "haiku": {"new": 0.2, "cached": 0.01, "out": 0.5, "call": 125}, "opus": {"new": 8.0, "cached": 0.2, "out": 20.0, "call": 125}}
NEW = 800
# Tokens the AI wrote per answer in Parts 1 and 2. For 'layer' that is Part 2's 'measures only'. Two are guesses, because Opus never had these setups.
WROTE = {"deepseek": {"sql": 1210, "powerbi": 413, "layer": 226}, "haiku": {"sql": 1465, "powerbi": 353, "layer": 272}, "opus": {"sql": 730, "powerbi": 183, "layer": 150}}
BUDGET = {"openrouter": 0.30, "claude": 4.00}        # TEST-DESIGN.md


def short(model):
    return next(k for k, v in MODELS.items() if v == model)


def purse(model):
    return "openrouter" if model == openrouter.MODEL else "claude"


def expected(model, characters, setup, wrote=1.0):
    """Dollars for one call. wrote: how many times as much the AI writes as in Parts 1 and 2."""
    m = short(model)
    tokens, price = TOKENS[m][0] * characters + TOKENS[m][1], PRICE[m]
    new = tokens if "cached" not in price else min(NEW, tokens)
    return (price.get("call", 0) + new * price["new"] + (tokens - new) * price.get("cached", 0) + wrote * WROTE[m][setup] * price["out"]) / 1e6


def saved_cost(home):
    """What all saved answers cost, by purse: every round, the trials, and the chat window."""
    total = {"openrouter": 0.0, "claude": 0.0}
    for p in pathlib.Path(home).glob("*/*/*/*.json"):
        if re.match(r"(runs|tryout|check)-?\d*$", p.relative_to(home).parts[0]):
            d = json.loads(read(p))
            total[purse(d["model"])] += d.get("cost_usd") or 0
    for p in pathlib.Path(home).glob("chat/answers/*.json"):
        total["openrouter"] += json.loads(read(p))["answer"].get("cost_usd") or 0
    return total


class Ledger:
    """Stops before a call that could go over the budget. Calls that are still under way count with their expected cost."""

    def __init__(self, home, budget):
        self.budget, self.used, self.waiting, self.lock, self.new, self.calls = budget, saved_cost(home), {"openrouter": 0.0, "claude": 0.0}, threading.Lock(), 0.0, 0

    def call(self, model, setup, system, prompt):
        p, guess = purse(model), expected(model, len(system) + len(prompt), setup, 2)
        with self.lock:
            if self.used[p] + self.waiting[p] + guess > self.budget[p]:
                raise Stop(f"the {p} budget of ${self.budget[p]:.2f} is used: ${self.used[p]:.2f} spent, ${self.waiting[p]:.2f} under way")
            self.waiting[p] += guess
        cost = guess        # a call that fails may have cost something
        try:
            reply = (openrouter.call if p == "openrouter" else part2.call)(model, system, prompt)
            cost = reply[1]
            return reply
        except Stop:
            cost = 0
            raise
        finally:
            with self.lock:
                self.waiting[p] -= guess
                self.used[p] += cost
                self.new += cost
                self.calls += 1


# ------------------------------------------------------------------ the three engines
def plain(v):
    """A value that JSON can hold. Nothing is rounded."""
    if isinstance(v, float) and not math.isfinite(v):
        return str(v)
    if v is None or isinstance(v, (bool, int, float, str)):
        return v
    if isinstance(v, Decimal):
        return float(v)
    if isinstance(v, (datetime.date, datetime.datetime)):
        return v.isoformat()
    return str(v)


def load_module(name, path):
    """layer/engine.py and Part 2's engine.py have the same file name, so each is loaded under a name of its own."""
    if str(path.parent) not in sys.path:
        sys.path.append(str(path.parent))        # for files next to it
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Sql:
    """Runs the AI's own SQL on a copy of the database in the temp folder, read only and cut off from all other files."""

    def __init__(self):
        import duckdb
        self.duckdb, self.copy = duckdb, pathlib.Path(tempfile.mkdtemp(prefix="part3-sql-")) / "copy.duckdb"
        atexit.register(shutil.rmtree, self.copy.parent, ignore_errors=True)
        shutil.copyfile(PLACES["database"], self.copy)

    def ready(self):
        self.run("SELECT 1")

    def run(self, sql):
        if not isinstance(sql, str) or not sql.strip():
            raise ValueError("The reply holds no SQL query.")
        c = self.duckdb.connect(str(self.copy), read_only=True, config={"enable_external_access": "false", "disabled_optimizers": "common_subplan"})   # the same precaution as in our layer
        stop = threading.Timer(TIME_LIMIT, c.interrupt)
        stop.start()
        try:
            r = c.execute(sql)
            return {"columns": [d[0] for d in r.description or []], "rows": r.fetchmany(ROW_LIMIT + 1)}
        except self.duckdb.InterruptException:
            raise TimeoutError(f"The query ran longer than {TIME_LIMIT} seconds.") from None
        finally:
            stop.cancel()
            c.close()


class PowerBI:
    def __init__(self):
        self.run_dax = part2.load_engine(PLACES["powerbi"])

    def ready(self):
        self.run_dax('EVALUATE ROW("ok", 1)', timeout=TIME_LIMIT)

    def run(self, dax):
        if not isinstance(dax, str) or not dax.strip():
            raise ValueError("The reply holds no DAX query.")
        return self.run_dax(dax, timeout=TIME_LIMIT)


class Layer:
    def __init__(self):
        self.module, self.one_at_a_time = load_module("own_layer_engine", pathlib.Path(PLACES["layer_engine"])), threading.Lock()
        self.Refused = self.module.Refused

    def ready(self):
        try:
            self.run({"metrics": ["a metric that does not exist"]})
        except self.Refused as e:
            if self.no(e)["reason"]:
                return
        raise RuntimeError("the layer should refuse a metric that does not exist, and give a reason")

    def run(self, request):
        return self.module.answer(request)

    @staticmethod
    def no(e):
        """The reason, and what the layer adds to it: a name that is close, or what to ask instead."""
        more = getattr(e, "instead", None) or None
        return {"reason": str(getattr(e, "reason", None) or e), "instead": more if more is None or isinstance(more, str) else json.dumps(more, ensure_ascii=False)}


ENGINE = {"sql": Sql, "powerbi": PowerBI, "layer": Layer}


# ------------------------------------------------------------------ one answer
class Runner:
    def __init__(self, questions, out, budget=None, setups=SETUPS):
        """questions: {id: text}."""
        self.questions, self.out, self.halted, self.until = dict(questions), pathlib.Path(out), "", None
        self.system = {s: system_prompt(s) for s in setups}
        self.engine = {s: ENGINE[s]() for s in setups}
        self.ledger = Ledger(PLACES["home"], {**BUDGET, **(budget or {})})
        for s in setups:
            self.engine_ok(s)

    def engine_ok(self, setup):
        for attempt in range(3):
            try:
                return self.engine[setup].ready()
            except Exception as e:
                if attempt == 2:
                    self.halted = f"{setup} does not answer: {str(e)[:200]}"
                    raise Stop(self.halted) from None
                time.sleep(2)

    def ask(self, model, setup, prompt):
        if self.halted:
            raise Stop(self.halted)
        return self.ledger.call(model, setup, self.system[setup], prompt)

    def execute(self, setup, d):
        """Runs what the AI sent. Gives back what to save: the rows, the error, or the refusal."""
        engine = self.engine[setup]
        sent = {k: v for k, v in d.items() if k not in ("action", "message")} if setup == "layer" else d.get(ACTION[setup])
        got = {"sent": sent, "sql": None, "columns": None, "rows": None, "row_count": None, "query_ms": None, "error": None, "refused": None}
        since = lambda t: round((time.perf_counter() - t) * 1000, 1)
        if setup == "layer":
            with engine.one_at_a_time:
                t = time.perf_counter()
                try:
                    r = engine.run(sent)
                except engine.Refused as e:
                    return {**got, "refused": engine.no(e), "query_ms": since(t)}
                except Exception as e:        # a fault in our engine, not a refusal. The count shows it
                    return {**got, "error": f"{type(e).__name__}: {e}"[:600], "query_ms": since(t)}
                ms = since(t)
        else:
            t = time.perf_counter()
            try:
                r = engine.run(sent)
            except Exception as e:
                ms = since(t)
                self.engine_ok(setup)        # a query that fails is an answer, an engine that is closed is not
                return {**got, "error": str(e)[:600], "query_ms": ms}
            ms = since(t)
        rows = [[plain(v) for v in row] for row in r["rows"]]
        return {**got, "sql": r.get("sql"), "columns": [str(c) for c in r["columns"]], "rows": rows if len(rows) <= ROW_LIMIT else rows[:5], "row_count": len(rows), "query_ms": ms}

    def one(self, job):
        model, setup, qid, n = job
        path = self.out / model.replace("/", "_") / setup / f"{qid}-{n}.json"
        if path.exists():
            return "kept"
        if self.until and time.time() > self.until:
            return "later"
        try:
            rec = self.answer(model, setup, qid, n)
        except Stop as e:
            return f"STOPPED {e}"
        except Exception as e:
            return f"FAILED {job}: {str(e)[:300]}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
        return "done"

    def answer(self, model, setup, qid, n):
        question, action = self.questions[qid], ACTION[setup]
        rec = {"model": model, "setup": setup, "question_id": qid, "question": question, "run": n, "first": None}
        for attempt in range(3):
            try:
                text, cost, ms, usage = self.ask(model, setup, question)
                break
            except Stop:
                raise
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(5 * (attempt + 1))
        rec.update(raw=text, cost_usd=cost, ms=ms, usage={k: v for k, v in usage.items() if k.endswith("tokens")})
        try:
            d = part2.parse(text, action)
        except Exception:
            d = {"action": "error", "message": "not the JSON that was asked for"}
        result = self.execute(setup, d) if d["action"] == action else {}
        if result.get("error") or result.get("refused"):
            rec["first"] = {"message": d.get("message"), **{k: result[k] for k in ("sent", "error", "refused", "query_ms")}}
            try:
                text, cost, ms, _ = self.ask(model, setup, question + self.again(setup, result))
                rec.update(cost_usd=rec["cost_usd"] + cost, ms=rec["ms"] + ms, raw_retry=text)
                d = part2.parse(text, action)
                result = self.execute(setup, d) if d["action"] == action else {}
            except Stop:
                raise
            except Exception as e:
                rec["retry_error"] = str(e)[:200]        # the first try stays the answer, as in Parts 1 and 2
        return {**rec, "action": d["action"], "message": d.get("message"), **result}

    @staticmethod
    def again(setup, result):
        """The one retry. After an error the words are those of Parts 1 and 2."""
        sent = result["sent"] if isinstance(result["sent"], str) else json.dumps(result["sent"], ensure_ascii=False)
        if no := result["refused"]:
            return f"\n\nYour first request was:\n{sent}\n\nThe layer refused it and said:\n{no['reason']}{' ' + no['instead'] if no['instead'] else ''}\n\nReply again in the same JSON form. You may send another request, ask one question back, or say that you cannot and pass the reason on."
        return f"\n\nYour first {WORD[setup]} was:\n{sent}\n\nIt failed with this error:\n{result['error']}\n\nReply again in the same JSON form."


# ------------------------------------------------------------------ questions and freezing
def load_questions(name):
    """Only the id and the question. Everything else in the file is dropped here, unread."""
    path = pathlib.Path(PLACES[name])
    if not path.exists():
        raise SystemExit(f"{path} is not there yet.")
    given = json.loads(read(path))
    kept = {str(q["id"]): q["question"] for q in (given if isinstance(given, list) else given["questions"])}
    if not kept or not all(isinstance(q, str) and q.strip() for q in kept.values()):
        raise SystemExit(f"{path.name}: every entry needs an 'id' and a 'question' with text in it.")
    if bad := [i for i in kept if not re.fullmatch(r"[A-Za-z0-9_]+", i)]:
        raise SystemExit(f"{path.name}: these ids cannot be file names: {bad}")
    return kept


def frozen_files():
    names = ["TEST-DESIGN.md", "BUILDER-BRIEF.md", "PREDICTIONS.md", "JUDGE-BRIEF.md", "run.py", "packets.py", "tally.py", "speed.py", "speed-requests.json", "test_pipeline.py", "context/layer.md", "questions/open.json", "questions/SEALED.json",
             "../part-2/run.py", "../part-2/openrouter.py", "../part-2/engine.py", "../part-2/build_context.py", "../part-2/translate.py", "../part-2/score.py", "../part-2/context/model.json", "../part-2/context/model_measures.md",
             "../part-1/score.py", "../part-1/context/erd.md", "../part-1/context/independent.md", "../part-1/context/empty_columns.md", "../questions/questions.json", "../answer_key/answer_key.json", "../data/pilot.duckdb"]
    inside = lambda folder: sorted(p.relative_to(HERE).as_posix() for p in (HERE / folder).rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    layer = inside("layer")
    if missing := [n for n in names if not (HERE / n).exists()] + ([] if layer else ["layer/"]):
        raise SystemExit("Not ready to freeze. Missing: " + ", ".join(missing))
    return names + layer + [n for n in inside("questions") if n not in names]


def fingerprint():
    return "".join(f"{hashlib.sha256((HERE / n).read_bytes()).hexdigest()} *{n}\n" for n in frozen_files())


# ------------------------------------------------------------------ --check and --dry
def check():
    """Every promise between this runner and the three setups, without an AI model."""
    bad = 0

    def say(label, test):
        nonlocal bad
        try:
            note = test()
            print(f"  ok       {label}{': ' + str(note) if note else ''}")
        except (Exception, SystemExit) as e:
            bad += 1
            print(f"  NOT YET  {label}: {str(e)[:260]}")

    def order_and_limit(layer):
        """The request of the builder's brief, with the order and the limit as the prompt writes them."""
        r = layer.run({"metrics": ["loss_ratio"], "group_by": ["year"], "filters": [], "order": [{"field": "loss_ratio", "direction": "desc"}], "limit": 3})
        values = [row[-1] for row in r["rows"]]
        assert len(values) == 3 and values == sorted(values, reverse=True) and isinstance(r["sql"], str) and r["columns"], f"got {r['columns']} {r['rows']}"
        return f"columns {r['columns']}"

    def words_in_context():
        text = read(PLACES["layer_context"]).casefold()
        missing = [w for w in ("operator", "metric", "dimension", "limit") if w not in text]
        assert not missing, f"layer.md does not explain: {missing}. The prompt sends the AI there for the operators"
        return f"{len(text):,} characters"

    print("sql"); say("context", lambda: f"{len(system_prompt('sql')):,} characters"); say("engine", lambda: Sql().ready())
    print("powerbi"); say("context", lambda: f"{len(system_prompt('powerbi')):,} characters"); say("engine", lambda: PowerBI().ready())
    print("layer"); say("context", words_in_context); say("refuses with a reason", lambda: Layer().ready()); say("order and limit", lambda: order_and_limit(Layer()))
    print("questions")
    for name in ("sealed", "open", "check"):
        say(name, lambda: f"{len(load_questions(name))} questions")
    print("files"); say("ready to freeze", lambda: f"{len(frozen_files())} files")
    return bad


def dry(models, setups, runs, rounds):
    """The expected cost from the length of the contexts. Low: the AI writes as much as in Parts 1 and 2. High: twice as much, and one answer in four needs its retry."""
    try:
        q = load_questions("sealed")
        count, length = len(q), sum(map(len, q.values())) // len(q)
    except SystemExit:
        count, length = 26, 90
        print("SEALED.json is not there yet: counted with the 26 questions of the design.")
    size = {}
    for s in setups:
        try:
            size[s] = len(system_prompt(s)) + length
        except FileNotFoundError:
            size[s] = len(LAYER_PROMPT) + len(read(PART2 / "context/measures_only.md")) + length
            print("context/layer.md is not there yet: counted as long as Part 2's list of measures.")
    spent, total = saved_cost(PLACES["home"]), {"openrouter": [0, 0], "claude": [0, 0]}
    print(f"\n{count} questions x {runs} runs\n{'':10}{'setup':9}{'reads':>8}{'answers':>9}{'low':>9}{'high':>9}")
    for m in models:
        times = rounds[m] * runs * count
        for s in setups:
            low, high = times * expected(MODELS[m], size[s], s), times * 1.25 * expected(MODELS[m], size[s], s, 2)
            total[purse(MODELS[m])][0] += low
            total[purse(MODELS[m])][1] += high
            print(f"{m:10}{s:9}{TOKENS[m][0] * size[s] + TOKENS[m][1]:8,.0f}{times:9}{low:9.3f}{high:9.3f}")
        low, high = [sum(times * f * expected(MODELS[m], size[s], s, w) for s in setups) for f, w in ((1, 1), (1.25, 2))]
        print(f"{m:10}{'all':9}{'':8}{times * len(setups):9}{low:9.2f}{high:9.2f}   {rounds[m]} round{'s' * (rounds[m] > 1)}\n")
    for p, (low, high) in total.items():
        left = BUDGET[p] - spent[p]
        if high:
            print(f"{p}: ${low:.2f} to ${high:.2f}, budget ${BUDGET[p]:.2f}, already spent ${spent[p]:.2f}. " + ("Fits." if high <= left else "MAY NOT FIT." if low <= left else "DOES NOT FIT."))


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--check", action="store_true")
    a.add_argument("--dry", action="store_true")
    a.add_argument("--freeze", action="store_true")
    a.add_argument("--models", default="", help="deepseek, haiku, opus")
    a.add_argument("--round", type=int, default=1)
    a.add_argument("--runs", type=int, default=3)
    a.add_argument("--set", default="sealed", choices=("sealed", "open", "check"), help="open: for trying out, may run before the freeze")
    a.add_argument("--setups", default=",".join(SETUPS))
    a.add_argument("--questions", default="")
    a.add_argument("--workers", type=int, default=8)
    a.add_argument("--seconds", type=int, default=0, help="start no new answer after this time. The same command goes on where it stopped")
    a.add_argument("--budget-claude", type=float, default=BUDGET["claude"], help="dollars at list price, for everything in Part 3")
    a.add_argument("--budget-openrouter", type=float, default=BUDGET["openrouter"])
    a = a.parse_args(argv)
    if a.check:
        raise SystemExit(1 if check() else 0)
    setups, models = a.setups.split(","), [m for m in a.models.split(",") if m]
    if wrong := [m for m in models if m not in MODELS] + [s for s in setups if s not in SETUPS]:
        raise SystemExit(f"Not known: {', '.join(wrong)}. Models: {', '.join(MODELS)}. Setups: {', '.join(SETUPS)}.")
    if a.dry:
        BUDGET.update(claude=a.budget_claude, openrouter=a.budget_openrouter)
        return dry(models or list(MODELS), setups, a.runs, {"deepseek": 2, "haiku": 2, "opus": 1})
    lines = HERE / "FROZEN.txt"
    if a.freeze:
        if lines.exists():
            raise SystemExit("FROZEN.txt is already there. If something had to change, rename it and write down why.")
        lines.write_text(fingerprint(), encoding="utf-8", newline="\n")
        return print(f"{len(frozen_files())} files frozen in {lines.name}")
    if not models:
        raise SystemExit("Name the models with --models deepseek,haiku,opus")
    if a.set != "open":
        part2.must_be_frozen(lines, fingerprint() if lines.exists() else "")
    questions = load_questions(a.set)
    asked = a.questions.split(",") if a.questions else list(questions)
    out = HERE / {"sealed": f"runs-{a.round}", "open": "tryout", "check": f"check-{a.round}"}[a.set]
    try:
        runner = Runner(questions, out, {"claude": a.budget_claude, "openrouter": a.budget_openrouter}, setups)
    except Stop as e:
        raise SystemExit(str(e))
    jobs = [(MODELS[m], s, q, n) for m in models for s in setups for q in asked for n in range(1, a.runs + 1)]
    random.Random(7).shuffle(jobs)
    t, count = time.time(), {}
    runner.until = t + a.seconds if a.seconds else None
    with cf.ThreadPoolExecutor(a.workers) as pool:
        for r in pool.map(runner.one, jobs):
            word = r.split()[0].lower()
            count[word] = count.get(word, 0) + 1
            if word == "failed" or (word == "stopped" and count[word] == 1):
                print(r)
    book = runner.ledger
    print(count, f"calls {book.calls}, now ${book.new:.3f}, all of Part 3: OpenRouter ${book.used['openrouter']:.3f}, Claude at list price ${book.used['claude']:.2f}, {time.time() - t:.0f} s")


if __name__ == "__main__":
    main()
