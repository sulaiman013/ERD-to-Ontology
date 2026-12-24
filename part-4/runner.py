"""Asks every question in four setups, several times, and saves what the AI said, what it sent and what came back.

    python runner.py --check
    python runner.py --freeze
    python runner.py --models haiku --round 1 --runs 2 [--set sealed|open] [--setups page,ontology] [--questions N1] [--seconds 50]

The four setups: page (own SQL and the pages of meaning), powerbi, ontology, plain (the same graph without the meaning).
The machinery is that of Part 3 (../part-3/run.py). New for all four alike: a reply in words for questions that need no data,
and one more try after an empty result, with the first and last date in the data (the check that Part 3 ended with).
"""
import argparse
import concurrent.futures as cf
import hashlib
import importlib.util
import json
import pathlib
import random
import re
import sys
import threading
import time

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
PILOT = HERE.parent


def load(name, path):
    path = pathlib.Path(path)
    if str(path.parent) not in sys.path:
        sys.path.append(str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


r = load("part3_runner", PILOT / "part-3/run.py")
t3 = load("part3_tally", PILOT / "part-3/tally.py")
part2, Stop, read = r.part2, r.Stop, r.read
SETUPS = ("page", "powerbi", "ontology", "plain")
ACTION = {"page": "sql", "powerbi": "dax", "ontology": "sparql", "plain": "sparql"}
r.PLACES["home"] = HERE
for m, w in r.WROTE.items():        # for the estimate before a call only
    w.update(page=w["sql"], ontology=w["sql"], plain=w["sql"])

END = """If the question needs no data, because it only asks what something means here or whether something is possible, answer it in words:
{"action": "answer", "message": "<your answer>"}
If you cannot answer with what you know, you may instead ask one question back or say so:
{"action": "ask", "message": "<your question>"}
{"action": "cannot", "message": "<why>"}

"""
START = "You are the data assistant of an insurance company. People ask you questions in plain words and you answer them from the company's {source}.\n\nWhat you know about {it} is below. You cannot look at the data first.\n\nReply with one JSON object and nothing else:\n"
QUERY = '{"action": "%s", "%s": "<%s>", "message": "<one sentence for the person who asked>"}\n'
HEAD = {
    "page": START.format(source="DuckDB database", it="the database") + QUERY % ("sql", "sql", "one DuckDB SELECT statement") + END,
    "powerbi": START.format(source="Power BI semantic model", it="the model") + QUERY % ("dax", "dax", "one DAX query that starts with EVALUATE or DEFINE") + END,
    "ontology": START.format(source="knowledge graph", it="the graph") + QUERY % ("sparql", "sparql", "one SPARQL SELECT or ASK query") + END,
}
HEAD["plain"] = HEAD["ontology"]


def system_prompt(setup):
    c1 = PILOT / "part-1/context"
    body = {"page": lambda: read(c1 / "erd.md") + "\n# What the business words mean\n\n" + read(c1 / "independent.md") + "\n" + read(HERE / "context/extra.md") + "\n" + read(c1 / "empty_columns.md"),
            "powerbi": lambda: read(HERE / "context/powerbi.md"), "ontology": lambda: read(HERE / "context/ontology.md"), "plain": lambda: read(HERE / "context/plain.md")}[setup]()
    return r.TODAY + HEAD[setup] + body


# ------------------------------------------------------------------ engines, and how far the data reaches in each
class Page(r.Sql):
    def reach(self):
        out = []
        for table, column in self.run("SELECT table_name, column_name FROM information_schema.columns WHERE data_type LIKE 'DATE%' OR data_type LIKE 'TIMESTAMP%' ORDER BY table_name, ordinal_position")["rows"]:
            low, high = self.run(f'SELECT MIN("{column}"), MAX("{column}") FROM "{table}"')["rows"][0]
            if low is not None:
                out.append((f"{table}.{column}", low, high))
        return out


class PowerBI:
    def __init__(self):
        self.engine = load("part4_powerbi_engine", HERE / "model/engine.py")

    def ready(self):
        self.engine.run('EVALUATE ROW("ok", 1)')

    def run(self, dax):
        if not isinstance(dax, str) or not dax.strip():
            raise ValueError("The reply holds no DAX query.")
        return self.engine.run(dax)

    def reach(self):
        out = []
        for table, column in self.engine.date_columns():        # visible dates and years
            name = f"'{table}'[{column}]"
            low, high = self.run(f'EVALUATE ROW("a", MIN({name}), "b", MAX({name}))')["rows"][0]
            if low is not None:
                out.append((name, low, high))
        return out


class Graph:
    plain = False

    def __init__(self):
        self.engine = load("part4_graph_engine", HERE / "ontology/engine.py").Graph(plain=self.plain)

    def ready(self):
        if not self.run("SELECT (COUNT(*) AS ?n) WHERE { ?s ?p ?o }")["rows"][0][0]:
            raise RuntimeError("the graph is empty")

    def run(self, sparql):
        if not isinstance(sparql, str) or not sparql.strip():
            raise ValueError("The reply holds no SPARQL query.")
        return self.engine.run(sparql)

    def reach(self):
        return [tuple(x) for x in self.run("PREFIX xsd: <http://www.w3.org/2001/XMLSchema#> SELECT ?p (MIN(?v) AS ?a) (MAX(?v) AS ?b) WHERE { ?s ?p ?v FILTER(DATATYPE(?v) = xsd:date) } GROUP BY ?p ORDER BY ?p")["rows"]]


class Plain(Graph):
    plain = True


ENGINE = {"page": Page, "powerbi": PowerBI, "ontology": Graph, "plain": Plain}


def parse(text, action):
    if "{" not in text and text.strip():        # plain words, without the wrapper: a person would read them, so they count
        return {"action": "answer", "message": text.strip()}
    d = json.loads(re.search(r"\{.*\}", text, re.S).group(0), strict=False)
    assert d.get("action") in (action, "answer", "ask", "cannot")
    return d


class Runner(r.Runner):
    def __init__(self, questions, out, budget, setups):
        self.questions, self.out, self.halted, self.until = dict(questions), pathlib.Path(out), "", None
        self.system = {s: system_prompt(s) for s in setups}
        self.engine = {s: ENGINE[s]() for s in setups}
        self.ledger = r.Ledger(HERE, budget)
        for s in setups:
            self.engine_ok(s)
        self.reach = {s: "\n".join(f"- {n}: {str(a)[:10]} to {str(b)[:10]}" for n, a, b in self.engine[s].reach()) for s in setups}

    def execute(self, setup, d):
        got = {"sent": d.get(ACTION[setup]), "columns": None, "rows": None, "row_count": None, "query_ms": None, "error": None}
        t = time.perf_counter()
        try:
            a = self.engine[setup].run(got["sent"])
        except Exception as e:
            ms = round((time.perf_counter() - t) * 1000, 1)
            self.engine_ok(setup)
            return {**got, "error": str(e)[:600], "query_ms": ms}
        ms = round((time.perf_counter() - t) * 1000, 1)
        rows = [[r.plain(v) for v in row] for row in a["rows"]]
        return {**got, "columns": [str(c) for c in a["columns"]], "rows": rows if len(rows) <= r.ROW_LIMIT else rows[:5], "row_count": len(rows), "query_ms": ms}

    def turn(self, rec, model, setup, prompt):
        """One call, and the query in it. Adds up what it cost."""
        for attempt in range(3):
            try:
                text, cost, ms, _ = self.ask(model, setup, prompt)
                break
            except Stop:
                raise
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(4 * (attempt + 1))
        rec["cost_usd"], rec["ms"], rec["raw"] = rec["cost_usd"] + cost, rec["ms"] + ms, [*rec["raw"], text]
        try:
            d = parse(text, ACTION[setup])
        except Exception:
            return {"action": "error", "message": "not the JSON that was asked for"}
        return {"action": d["action"], "message": d.get("message"), **(self.execute(setup, d) if d["action"] == ACTION[setup] else {})}

    def answer(self, model, setup, qid, n):
        q = self.questions[qid]
        rec = {"model": model, "setup": setup, "question_id": qid, "question": q, "run": n, "cost_usd": 0.0, "ms": 0, "raw": [], "tries": []}
        now = self.turn(rec, model, setup, q)
        for why in ("error", "empty"):
            if why == "error" and now.get("error"):
                again = f"{q}\n\nYour first query was:\n{now['sent']}\n\nIt failed with this error:\n{now['error']}\n\nReply again in the same JSON form."
            elif why == "empty" and not now.get("error") and t3.blank(now.get("rows")):
                again = (f"{q}\n\nYour query was:\n{now['sent']}\n\nIt came back empty, or with an empty column. That can be the right answer. It can also mean that the data does not reach that far, or that the query misses something. First and last date in the data:\n{self.reach[setup]}\n\n"
                         "Reply again in the same JSON form. You may send another query, the same query if you are sure, answer in words, ask one question back, or say that you cannot and pass the reason on.")
            else:
                continue
            rec["tries"].append({"why": why, **now})
            now = self.turn(rec, model, setup, again)
        return {**rec, **now}


# ------------------------------------------------------------------ freezing, and the command line
def frozen_files():
    inside = lambda f: sorted(p.relative_to(HERE).as_posix() for p in (HERE / f).rglob("*") if p.is_file() and not {"__pycache__", ".pbi"} & set(p.parts) and p.suffix not in (".pyc", ".abf", ".log"))
    return ["TEST-DESIGN.md", "BRIEF-ONTOLOGY.md", "BRIEF-POWER-BI.md", "BRIEF-QUESTIONS.md", "JUDGE-BRIEF.md", "PREDICTIONS.md", "runner.py", "packets.py", "tally.py", *inside("context"), *inside("ontology"), *inside("model"), *inside("questions")]


def fingerprint():
    return "".join(f"{hashlib.sha256((HERE / n).read_bytes()).hexdigest()}  {n}\n" for n in frozen_files())


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--check", action="store_true")
    a.add_argument("--freeze", action="store_true")
    for name, kind, default in (("models", str, ""), ("round", int, 1), ("runs", int, 2), ("set", str, "sealed"), ("setups", str, ",".join(SETUPS)), ("questions", str, ""), ("workers", int, 12), ("seconds", int, 0), ("budget-claude", float, 9.0), ("budget-openrouter", float, 0.4)):
        a.add_argument("--" + name, type=kind, default=default)
    a = a.parse_args()
    setups, lines = a.setups.split(","), HERE / "FROZEN.txt"
    if a.freeze:
        if lines.exists():
            raise SystemExit("FROZEN.txt is already there.")
        lines.write_text(fingerprint(), encoding="utf-8", newline="\n")
        return print(len(frozen_files()), "files frozen")
    if a.check:
        for s in setups:
            e = ENGINE[s]()
            e.ready()
            print(f"{s}: answers. The AI reads {len(system_prompt(s)):,} characters. Dates it can name after an empty result: {len(e.reach())}")
        return
    if a.set == "sealed" and (not lines.exists() or lines.read_text(encoding="utf-8") != fingerprint()):
        raise SystemExit("Not frozen, or a frozen file has changed.")
    r.PLACES.update(sealed=HERE / "questions/SEALED.json", open=HERE / "questions/open.json")
    questions = r.load_questions(a.set)
    runner = Runner(questions, HERE / (f"runs-{a.round}" if a.set == "sealed" else "tryout"), {"claude": a.budget_claude, "openrouter": a.budget_openrouter}, setups)
    asked = a.questions.split(",") if a.questions else list(questions)
    jobs = [(r.MODELS[m], s, q, n) for m in a.models.split(",") for s in setups for q in asked for n in range(1, a.runs + 1)]
    random.Random(7).shuffle(jobs)
    t, count = time.time(), {}
    runner.until = t + a.seconds if a.seconds else None
    with cf.ThreadPoolExecutor(a.workers) as pool:
        for x in pool.map(runner.one, jobs):
            word = x.split()[0].lower()
            count[word] = count.get(word, 0) + 1
            if word == "failed" or (word == "stopped" and count[word] == 1):
                print(x)
    print(count, f"OpenRouter ${runner.ledger.used['openrouter']:.3f}, Claude at list price ${runner.ledger.used['claude']:.2f}, {time.time() - t:.0f} s")


if __name__ == "__main__":
    main()
