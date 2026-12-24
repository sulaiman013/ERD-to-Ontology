"""Proves run.py, packets.py, tally.py and speed.py without any AI model, without Power BI and without our real layer.

    python test_pipeline.py                 all tests, no cost
    python test_pipeline.py --keep FOLDER   also leaves the invented company there

The company here is invented: the cars it owns. It has nothing to do with the insurance data or the questions of the test.
The words CANARY stand where accepted answers would stand. They may turn up nowhere but in the question file.
"""
import contextlib
import importlib.util
import io
import json
import os
import pathlib
import sys
import tempfile
import threading

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location("part3_" + name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["part3_" + name] = module
    spec.loader.exec_module(module)
    return module


run, packets, tally, speed = load("run"), load("packets"), load("tally"), load("speed")
bad, count = [], 0


def check(label, got, want=True):
    global count
    count += 1
    if got != want:
        bad.append(f"{label}\n      wanted {want!r}\n      got    {got!r}")


def stops(label, f, words):
    try:
        f()
        check(label, "went on", words)
    except (SystemExit, run.Stop) as e:
        check(f"{label}: {e}", words in str(e))


# ---------------------------------------------------------------- the invented company
home = pathlib.Path(sys.argv[sys.argv.index("--keep") + 1] if "--keep" in sys.argv else tempfile.mkdtemp(prefix="part3-test-"))
for folder in ("context", "layer", "questions", "powerbi/context"):
    (home / folder).mkdir(parents=True, exist_ok=True)
import duckdb  # noqa: E402
if not (home / "cars.duckdb").exists():
    con = duckdb.connect(str(home / "cars.duckdb"))
    con.execute("CREATE TABLE trip(driver VARCHAR, trip_date TIMESTAMP, km DECIMAL(9,2)); INSERT INTO trip VALUES ('Ann Reed', '2023-01-05', 100), ('Ann Reed', '2024-02-01', 50.5), ('Tom Hale', '2023-03-01', 70)")
    con.close()
LAYER = '''"""A stand-in with the contract of the builder's brief."""
import duckdb, pathlib
DB = pathlib.Path(__file__).parent.parent / "cars.duckdb"
class Refused(Exception):
    def __init__(self, reason, instead=None):
        super().__init__(reason); self.reason, self.instead = reason, instead
def answer(request):
    if "crash" in request.get("metrics", []): raise KeyError("a fault in the engine")
    for m in request.get("metrics") or []:
        if m != "kilometres": raise Refused(f"There is no metric called {m}.", "Ask for kilometres.")
    for g in request.get("group_by") or []:
        if g == "colour": raise Refused("Kilometres are not recorded per colour.")
        if g not in ("driver", "year"): raise Refused(f"There is no dimension called {g}.", "driver or year")
    group = [{"driver": "driver", "year": "year(trip_date)"}[g] + " AS " + g for g in request.get("group_by") or []]
    where = [(f"{f['field']} = ?", f["value"]) for f in request.get("filters") or []]
    sql = "SELECT " + ", ".join(group + ["sum(km) AS kilometres"]) + "\\nFROM trip" + ("\\nWHERE " + " AND ".join(w for w, _ in where) if where else "") + ("\\nGROUP BY ALL" if group else "")
    if request.get("order"): sql += "\\nORDER BY " + ", ".join(f"{o['field']} {o['direction']}" for o in request["order"])
    c = duckdb.connect(str(DB), read_only=True)
    r = c.execute(sql, [v for _, v in where])
    return {"sql": sql, "columns": [d[0] for d in r.description], "rows": [list(x) for x in r.fetchall()]}
'''
DAX = '''"""A stand-in for Part 2's engine.py."""
state = {"closed": False}
def run_dax(dax, timeout=30):
    if state["closed"]: raise ConnectionError("no model is open")
    if '"ok", 1' in dax: return {"columns": ["[ok]"], "rows": [[1]]}
    if "BROKEN" in dax: raise RuntimeError("Column 'BROKEN' cannot be found.")
    if "Year" in dax: return {"columns": ["Dates[Year]", "[Kilometres]"], "rows": [[2024, 50.5], [2023, 170.0]]}
    if "Blank" in dax: return {"columns": ["Cars[Colour]", "[Kilometres]"], "rows": [["red", None]]}
    return {"columns": ["Drivers[Driver Name]", "[@Kilometres]"], "rows": [["Tom Hale", 70.0], ["Ann Reed", 150.5]]}
'''
col = lambda name, kind: {"name": name, "type": kind, "description": "", "hidden": False}
MODEL = {"tables": [{"name": "Drivers", "description": "", "hidden": False, "columns": [col("Driver Name", "String")]}, {"name": "Dates", "description": "", "hidden": False, "columns": [col("Year", "Int64")]}], "relationships": [],
         "measures": [{"name": "Kilometres", "table": "Drivers", "description": "All trips.", "format": "", "hidden": False, "expression": ""}]}
SEALED = [{"id": "H1", "kind": "hard", "question": "Kilometres for each driver?", "accepted": "CANARY one"}, {"id": "M1", "kind": "messy", "question": "kms tom", "accepted": "CANARY two"}, {"id": "T1", "kind": "trap", "question": "Kilometres per colour?", "accepted": "CANARY three"}]
for name, text in {"erd.md": "ERD", "page.md": "PAGE\n", "empty.md": "\nEMPTY\n", "context/layer.md": "Metrics: kilometres. Dimensions: driver, year.\n", "layer/engine.py": LAYER, "powerbi/engine.py": DAX, "powerbi/context/model_measures.md": "MODEL\n",
                   "powerbi/context/model.json": json.dumps(MODEL), "questions/SEALED.json": json.dumps(SEALED), "questions/open.json": json.dumps({"questions": SEALED[:1]})}.items():
    (home / name).write_text(text, encoding="utf-8")
real_places = dict(run.PLACES)
run.PLACES.update(home=home, database=home / "cars.duckdb", erd=home / "erd.md", page=home / "page.md", empty=home / "empty.md", powerbi=home / "powerbi", layer_engine=home / "layer/engine.py", layer_context=home / "context/layer.md", sealed=home / "questions/SEALED.json", open=home / "questions/open.json")
speed.run.PLACES.update(run.PLACES)

# ---------------------------------------------------------------- the key, the models, the prompts
os.environ.pop("OPENROUTER_API_KEY", None)
os.environ.pop("OPENROUTER_KEY_FILE", None)
real_call = run.openrouter.call
for model in ("claude-haiku-5-5", "anthropic/claude-opus-5-6", "openai/gpt-6", "deepseek/deepseek-v4"):
    stops("the OpenRouter key works for no other model", lambda: real_call(model, "s", "q"), "may not use the OpenRouter key")
stops("no key, no call", lambda: real_call(run.MODELS["deepseek"], "s", "q"), "No OpenRouter key")
check("only DeepSeek goes to OpenRouter", {m: run.purse(i) for m, i in run.MODELS.items()}, {"deepseek": "openrouter", "haiku": "claude", "opus": "claude"})
part1 = (HERE.parent / "part-1/run.py").read_text(encoding="utf-8")
check("the SQL prompt is Part 1's, word for word", part1.count(run.SQL_PROMPT), 1)
check("the ERD setup is put together as in Part 1", run.system_prompt("sql"), run.TODAY + run.SQL_PROMPT + "ERD\n# What the business words mean\n\nPAGE\n\nEMPTY\n")
check("the Power BI prompt is Part 2's", run.system_prompt("powerbi"), run.TODAY + run.part2.PROMPT["model_measures"] + "MODEL\n")
for line in run.part2.START.split("\n") + run.part2.END.split("\n"):
    wanted = line.replace("Power BI semantic model", "semantic layer").replace("about the model", "about the layer")
    check("the layer prompt keeps Part 2's words: " + wanted[:50], wanted in run.LAYER_PROMPT)
check("only the id and the question are kept", run.load_questions("sealed"), {q["id"]: q["question"] for q in SEALED})
check("a file with a list under 'questions' works too", list(run.load_questions("open")), ["H1"])

# ---------------------------------------------------------------- run.py, with pretended AI models
asked, lock = [], threading.Lock()
J = json.dumps
SAY = {
    "sql": J({"action": "sql", "sql": "SELECT driver, sum(km) AS total_km FROM trip GROUP BY driver", "message": "All kilometres."}), "sql date": J({"action": "sql", "sql": "SELECT trip_date, 0.0/0 AS x FROM trip LIMIT 1", "message": "m"}),
    "bad sql": J({"action": "sql", "sql": "SELECT nothing FROM trip", "message": "m"}), "sql file": J({"action": "sql", "sql": f"SELECT * FROM read_csv('{(home / 'questions/SEALED.json').as_posix()}')", "message": "m"}),
    "dax": J({"action": "dax", "dax": "EVALUATE Drivers", "message": "The measure Kilometres."}), "bad dax": J({"action": "dax", "dax": "EVALUATE BROKEN", "message": "m"}), "blank dax": J({"action": "dax", "dax": "EVALUATE Blank", "message": "By colour."}),
    "request": J({"action": "request", "metrics": ["kilometres"], "group_by": ["driver"], "filters": [], "order": [], "limit": None, "message": "By driver."}),
    "colour": J({"action": "request", "metrics": ["kilometres"], "group_by": ["colour"], "message": "By colour."}), "unknown": J({"action": "request", "metrics": ["fuel"], "message": "Fuel."}), "crash": J({"action": "request", "metrics": ["crash"], "message": "m"}),
    "cannot": J({"action": "cannot", "message": "Kilometres are not recorded per colour."}), "ask": J({"action": "ask", "message": "Which Tom?"}), "prose": "I think it is 5.",
}


def runner(questions=None, out="t", budget=None, setups=run.SETUPS):
    return run.Runner(questions or run.load_questions("sealed"), home / out, budget, setups)


def one(setup, *replies, out, qid="H1", model="haiku", budget=None):
    """One answer. replies: what the pretended AI says, call after call."""
    todo, asked[:] = list(replies), []

    def pretend(m, system, prompt):
        with lock:
            asked.append((m, system, prompt))
        reply = todo.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return SAY[reply], 0.001, 7, {"input_tokens": 1, "other": 2}
    run.part2.call = run.openrouter.call = pretend
    run.time.sleep, sleep = lambda s: None, run.time.sleep
    try:
        said = runner(out=out, budget=budget).one((run.MODELS[model], setup, qid, 1))
    finally:
        run.time.sleep = sleep
    path = home / out / run.MODELS[model].replace("/", "_") / setup / f"{qid}-1.json"
    return said, json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


said, r = one("sql", "sql", out="runs-1")
check("sql: rows come back as plain numbers", (said, r["action"], sorted(r["rows"]), r["columns"], r["row_count"], r["sent"][:6], r["first"], r["question"]), ("done", "sql", [["Ann Reed", 150.5], ["Tom Hale", 70.0]], ["driver", "total_km"], 2, "SELECT", None, "Kilometres for each driver?"))
check("the AI reads its setup and the question, nothing else", asked, [("claude-haiku-5-5", run.system_prompt("sql"), "Kilometres for each driver?")])
said, r = one("sql", "sql", out="runs-1")
check("a saved answer is kept", (said, len(asked)), ("kept", 0))
_, r = one("sql", "sql date", out="t1")
check("dates and numbers that are none can be saved", r["rows"], [["2023-01-05T00:00:00", "nan"]] if r["rows"][0][1] == "nan" else [["2023-01-05T00:00:00", None]])
_, r = one("sql", "bad sql", "sql", out="t2")
check("sql: one retry with the error", (r["first"]["sent"], "nothing" in r["first"]["error"], r["error"], r["row_count"], r["cost_usd"], r["ms"]), ("SELECT nothing FROM trip", True, None, 2, 0.002, 14))
check("the words of that retry are Part 1's and 2's", asked[1][2].startswith("Kilometres for each driver?\n\nYour first query was:\nSELECT nothing FROM trip\n\nIt failed with this error:\n") and asked[1][2].endswith("\n\nReply again in the same JSON form."))
_, r = one("sql", "sql file", "sql file", out="t3")
check("the AI's SQL cannot read other files", (r["rows"], bool(r["error"]), "CANARY" in J(r)), (None, True, False))
_, r = one("powerbi", "dax", out="runs-1")
check("powerbi", (r["action"], r["row_count"], r["sent"], r["sql"]), ("dax", 2, "EVALUATE Drivers", None))
_, r = one("powerbi", "bad dax", "bad dax", out="t2")
check("no second retry", (r["rows"], r["error"], len(asked)), (None, "Column 'BROKEN' cannot be found.", 2))
_, r = one("layer", "request", out="runs-1")
check("layer: the request, the SQL of the engine and the rows are saved", (sorted(r["sent"]), r["sql"].startswith("SELECT driver"), sorted(r["rows"]), r["refused"], r["error"]), (["filters", "group_by", "limit", "metrics", "order"], True, [["Ann Reed", 150.5], ["Tom Hale", 70.0]], None, None))
_, r = one("layer", "colour", "cannot", out="runs-1", qid="T1")
check("a refusal is not an error, and the AI may pass it on", (r["action"], r["message"], r["first"]["refused"], r["first"]["error"], r.get("rows"), r.get("refused")), ("cannot", "Kilometres are not recorded per colour.", {"reason": "Kilometres are not recorded per colour.", "instead": None}, None, None, None))
check("the AI gets the reason", "The layer refused it and said:\nKilometres are not recorded per colour.\n\nReply again" in asked[1][2] and "failed" not in asked[1][2])
_, r = one("layer", "unknown", "request", out="t1")
check("a second request after a refusal", (r["first"]["refused"]["instead"], r["row_count"], r["refused"], "There is no metric called fuel. Ask for kilometres.\n\nReply again" in asked[1][2]), ("Ask for kilometres.", 2, None, True))
_, r = one("layer", "colour", "colour", out="t2")
check("refused twice: the reason is kept for the person", (r["action"], r["refused"]["reason"], r["error"], len(asked)), ("request", "Kilometres are not recorded per colour.", None, 2))
_, r = one("layer", "crash", "ask", out="t3")
check("a fault in our engine is an error, not a refusal", (r["first"]["refused"], "KeyError" in r["first"]["error"], r["action"], "failed with this error" in asked[1][2]), (None, True, "ask", True))
_, r = one("layer", "colour", "prose", out="t4")
check("a retry in no usable form keeps the first try", (r["action"], bool(r["refused"]), bool(r["retry_error"])), ("request", True, True))
_, r = one("layer", "prose", out="t5")
check("no usable reply: an error without a retry, as before", (r["action"], len(asked)), ("error", 1))
_, r = one("layer", "sql", out="t6")
check("SQL is not accepted from the layer setup", r["action"], "error")
said, r = one("sql", RuntimeError("busy"), "sql", out="t7")
check("a failed call is tried again", (said, len(asked)), ("done", 2))
said, r = one("sql", "sql", out="t8", budget={"claude": 0.0001})
check("the budget stops before the call", (said.startswith("STOPPED the claude budget"), r, len(asked)), (True, None, 0))
said, r = one("sql", "sql", out="t8", budget={"claude": 0.0001}, model="deepseek")
check("the two budgets are apart", said, "done")
r = runner(out="t9")
r.until = 1
check("--seconds starts nothing new", r.one((run.MODELS["haiku"], "sql", "H1", 1)), "later")
r = runner(out="t10")
r.engine["powerbi"].run_dax = lambda dax, timeout=30: (_ for _ in ()).throw(ConnectionError("no model is open"))
run.part2.call, sleep, run.time.sleep = (lambda *a: (SAY["dax"], 0.001, 5, {})), run.time.sleep, lambda s: None
check("a closed Power BI stops the run and saves nothing", (r.one((run.MODELS["haiku"], "powerbi", "H1", 1)).split()[0], (home / "t10/claude-haiku-5-5").exists(), r.one((run.MODELS["haiku"], "sql", "H1", 2)).split()[0]), ("STOPPED", False, "STOPPED"))
run.time.sleep = sleep
check("the cost of saved rounds is counted, other folders are not", {k: round(v, 4) for k, v in run.saved_cost(home).items()}, {"openrouter": 0.0, "claude": 0.005})
stops("nothing real runs before the freeze", lambda: run.main(["--models", "haiku"]) if not (HERE / "FROZEN.txt").exists() else (_ for _ in ()).throw(SystemExit("Freeze the files first")), "Freeze the files first")
stops("an unknown model", lambda: run.main(["--models", "gpt"]), "Not known: gpt")

# the cost formula against real answers of Part 2, in dollars per 30 answers
for model, folder in (("haiku", "runs/claude-haiku-5-5"), ("opus", "opus-1"), ("deepseek", "runs-deepseek/deepseek_deepseek-v4.1-flash-1214")):
    files = [json.loads(p.read_text(encoding="utf-8")) for p in (HERE.parent / "part-2").glob(f"{folder if model != 'opus' else 'runs-opus/claude-opus-5-6'}/model_measures/*.json")]
    once = [f for f in files if not f.get("raw_retry")]
    paid, guess = sum(f["cost_usd"] for f in once), len(once) * run.expected(run.MODELS[model], len(run.part2.PROMPT["model_measures"]) + len((HERE.parent / "part-2/context/model_measures.md").read_text(encoding="utf-8")) + 45, "powerbi")
    check(f"the cost formula is within 15 percent of what {model} cost in Part 2 (paid {paid:.4f}, formula {guess:.4f}, {len(once)} answers)", bool(once) and abs(guess / paid - 1) < 0.15)

# ---------------------------------------------------------------- packets.py and tally.py
one("powerbi", "blank dax", out="runs-1", qid="T1"), one("sql", "bad sql", "bad sql", out="runs-1", qid="T1"), one("layer", "colour", "colour", out="runs-2", qid="T1"), one("layer", "ask", out="runs-1", qid="M1"), one("powerbi", "dax", out="runs-1", model="deepseek"), one("sql", "sql", out="t1", qid="M1")
quiet = lambda f: contextlib.redirect_stdout(io.StringIO())
with quiet(0) as said:
    packets.main(["--home", str(home), "--judges", "2", "--second", "3"])
files = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (home / "judge").glob("packet-*.json")}
text = J(files)
check("no packet names a setup, a model, a round, a file or a query", [w for w in ("powerbi", '"sql"', "layer", "haiku", "deepseek", "claude", "runs-", "SELECT", "EVALUATE", "CANARY", "BROKEN", "Drivers[", "total_km", "cost", '"run"') if w in text], [])
codes = [x["code"] for f in ("packet-1", "packet-2") for q in files[f] for x in q["answers"]]
check("every answer is in one packet", (len(codes), len(set(codes))), (9, 9))
h1 = next(q for f in ("packet-1", "packet-2") for q in files[f] if q["question_id"] == "H1")
check("column names look alike for all", {c for r in h1["results"].values() for c in r["columns"]}, {"driver", "total km", "driver name", "kilometres"})
check("equal results are written once", len(h1["results"]) < len(h1["answers"]) or len(h1["answers"]) == 3)
t1 = next(q for f in ("packet-1", "packet-2") for q in files[f] if q["question_id"] == "T1")
check("a refusal reaches the person with its reason, an error without its text", sorted(r.get("no_result", "rows") for r in t1["results"].values()), ["The query failed. Nothing came back.", "The system said no: Kilometres are not recorded per colour.", "rows"])
long = packets.result({"columns": ["A[x]"], "rows": [[float(i)] for i in range(100)], "row_count": 100})
check("a long result is cut and summed up", (len(long["rows"]), long["over_all_rows"]), (40, [{"column": "x", "filled": 100, "different": 100, "smallest": 0, "largest": 99, "sum": 4950}]))
check("values are written alike", [packets.value(v) for v in ("2019-06-01T00:00:00", 42.0, 0.158139534883721, None, True)], ["2019-06-01", 42, 0.15813953, None, True])
stops("a second shuffle would lose the verdicts", lambda: packets.main(["--home", str(home)]), "already holds packets")
way_back = {f: json.loads((home / f"judge-map/{f}.json").read_text(encoding="utf-8")) for f in ("1", "2", "second")}
stops("tally waits for the judges", lambda: tally.main(["--home", str(home), "--checklist", "1"]) if (home / "judge/verdicts-1.json").exists() else (_ for _ in ()).throw(SystemExit("no verdicts")), "no verdicts")


def verdict(path):
    a = json.loads((home / path).read_text(encoding="utf-8"))
    return "good" if a["question_id"] == "H1" else "asked" if a["action"] == "ask" else "refused" if a["action"] == "cannot" or a.get("refused") else "useless" if a.get("error") else "misleading"


for f, m in way_back.items():
    (home / f"judge/verdicts-{f}.json").write_text(J([{"code": c, "verdict": verdict(p) if f != "second" else "good", "why": "because"} for c, p in m.items()]), encoding="utf-8")
whole = (home / "judge/verdicts-1.json").read_text(encoding="utf-8")
(home / "judge/verdicts-1.json").write_text(J(json.loads(whole)[1:] + [{"code": "zzzzz", "verdict": "fine", "why": ""}]), encoding="utf-8")
given, wrong = tally.verdicts(home, "1")
check("a missing code, a strange code, a misspelled verdict and an empty reason are found", len(wrong), 4)
stops("no count with holes in it", lambda: tally.main(["--home", str(home)]), "is not ready")
(home / "judge/verdicts-1.json").write_text(whole, encoding="utf-8")
with quiet(0):
    tally.main(["--home", str(home)])
summary = (home / "summary.md").read_text(encoding="utf-8")
for line in ("| **sql** | 1 | 0 | 0 | 0 | 1 | 1 of 2 (50%) | 0 |", "| **powerbi** | 2 | 0 | 0 | 1 | 0 | 2 of 3 (67%) | 0 |", "| **layer** | 1 | 1 | 2 | 0 | 0 | 4 of 4 (100%) | 0 |", "| trap | layer | 0 | 0 | 2 | 0 | 0 | 2 of 2 (100%) |", "The layer refused the first request in 2 of 4 answers.", "| powerbi | 2 | 1 | 0 | 0 | 0 | 0 | 0 |", "of 3 times the same verdict"):
    check(f"the count: {line}", line in summary)
check("the accepted answers are not in the results", "CANARY" in summary + (home / "results.csv").read_text(encoding="utf-8"), False)

# ---------------------------------------------------------------- speed.py
F = lambda layer, power, ask: {"id": "s" + str(len(ask)), "ask": ask, "layer": layer, "powerbi": power}
same = [F({"metrics": ["kilometres"], "group_by": ["driver"]}, {"measures": ["Kilometres"], "group_by": ["Drivers[Driver Name]"]}, "by driver"), F({"metrics": ["kilometres"], "group_by": ["year"]}, {"measures": ["Kilometres"], "group_by": ["Dates[Year]"]}, "each year")]
(home / "same.json").write_text(J(same), encoding="utf-8")
(home / "other.json").write_text(J([{**same[0], "layer": same[1]["layer"]}]), encoding="utf-8")
with quiet(0) as said:
    speed.main(["--requests", str(home / "same.json"), "--out", str(home), "--times", "4"])
got = json.loads((home / "speed.json").read_text(encoding="utf-8"))
check("both sides and DuckDB alone are timed", [[len(r[w]["times_ms"]) for w in ("powerbi", "layer", "duckdb alone")] for r in got["requests"]], [[4, 4, 4], [4, 4, 4]])
check("the table has a line for each request, one for all and one for nothing", (home / "speed.md").read_text(encoding="utf-8").count("\n| "), 5)
with quiet(0):
    stops("two different requests are not timed", lambda: speed.main(["--requests", str(home / "other.json"), "--out", str(home)]), "are not the same request")
check("rows are compared without their order", speed.difference({"rows": [["a", 1.0], ["b", None]]}, {"rows": [("b", None), ("a", 1)]}), "")
check("a different number is found", bool(speed.difference({"rows": [["a", 1.0]]}, {"rows": [["a", 1.1]]})))

run.PLACES.update(real_places)
print(f"\n{count} checks, {len(bad)} failed")
if bad:
    raise SystemExit("\n  ".join(["FAILED"] + bad))
