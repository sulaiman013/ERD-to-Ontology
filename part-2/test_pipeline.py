"""Proves build_context.py, translate.py and run.py without Power BI and without Claude.

    python test_pipeline.py                 all tests, no cost
    python test_pipeline.py --keep FOLDER   also leaves the invented model there, to try run.py by hand

The model here is invented: the cars of a company. It has nothing to do with the real model or the ten questions.
"""
import json
import pathlib
import sys
import tempfile
import threading

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_context as bc  # noqa: E402
import run  # noqa: E402
from translate import ChoiceError, Translator, samples  # noqa: E402

bad, count = [], 0


def check(label, got, want=True):
    global count
    count += 1
    if got != want:
        bad.append(f"{label}\n      wanted {want!r}\n      got    {got!r}")


def column(name, kind, description="", hidden=False):
    return {"name": name, "type": kind, "description": description, "hidden": hidden}


MODEL = {
    "tables": [
        {"name": "Cars", "description": "Every car we own.", "hidden": False, "columns": [column("Car ID", "Int64", hidden=True), column("Plate", "String", "The number plate."), column("Colour", "String", "The colour."), column("Bought On", "DateTime", "The day we\nbought it."), column("Electric", "Boolean", "True for an electric car.")]},
        {"name": "Drivers", "description": "People who may drive.", "hidden": False, "columns": [column("Driver ID", "Int64", hidden=True), column("Driver Name", "String", "First and last name.")]},
        {"name": "Trip Dates", "description": "One row for each day.", "hidden": False, "columns": [column("Date", "DateTime", "The day."), column("Year", "Int64", "The calendar year.")]},
        {"name": "Driver's Trips", "description": "", "hidden": True, "columns": [column("Car ID", "Int64", hidden=True), column("Driver ID", "Int64", hidden=True), column("Trip Date", "DateTime", hidden=True), column("Kilometres", "Double", hidden=True), column("Fuel [EUR]", "Decimal", hidden=True), column("Old Note", "String", hidden=True), column("RowNumber-2662979B", "Int64", hidden=True)]},
        {"name": "LocalDateTable_1f2e", "description": None, "hidden": True, "columns": [column("Date", "DateTime")]},
    ],
    "relationships": [
        {"from table": "Driver's Trips", "from column": "Car ID", "to table": "Cars", "to column": "Car ID", "cardinality": "many-to-one", "cross-filter direction": "single", "active": True},
        {"fromTable": "Driver's Trips", "fromColumn": "Driver ID", "toTable": "Drivers", "toColumn": "Driver ID", "cardinality": "ManyToOne", "crossFilterDirection": "BothDirections", "isActive": True},
        {"from_table": "Driver's Trips", "from_column": "Trip Date", "to_table": "Trip Dates", "to_column": "Date", "cardinality": "*:1", "cross_filter_direction": "OneDirection", "active": False},
        {"from_table": "Cars", "from_column": "Bought On", "to_table": "LocalDateTable_1f2e", "to_column": "Date", "cardinality": "many-to-one", "cross_filter_direction": "single", "active": True},
    ],
    "measures": [
        {"name": "Total Kilometres", "table": "Driver's Trips", "description": "Kilometres of all trips.", "format": "#,0", "hidden": False, "expression": "SUM('Driver''s Trips'[Kilometres])"},
        {"name": "Fuel Cost", "table": "Driver's Trips", "description": "What we paid for fuel.", "format": "#,0.00", "hidden": False, "expression": "SUM('Driver''s Trips'[Fuel [EUR]]])"},
        {"name": "Fuel Cost per Kilometre", "table": "Driver's Trips", "description": "Fuel cost divided by kilometres.", "format": "0.00", "hidden": False, "expression": "DIVIDE([Fuel Cost], [Total Kilometres])"},
        {"name": "Helper", "table": "Cars", "description": "", "format": "", "hidden": True, "expression": "COUNTROWS(Cars) + 0 * 1"},
    ],
}
ENGINE = '''"""A fake engine: it counts empty columns, fails on a word it is told to fail on, and gives two rows for the rest."""
import re, threading
calls, lock, state = [], threading.Lock(), {"closed": False}
EMPTY = ["'Cars'[Colour]", "'Driver''s Trips'[Old Note]"]
def run_dax(dax, timeout=30):
    with lock: calls.append(dax)
    if state["closed"]: raise ConnectionError("no model is open")
    if '"ok", 1' in dax: return {"columns": ["[ok]"], "rows": [[1]]}
    if '"c0"' in dax: return {"columns": [], "rows": [[0 if any(e in part for e in EMPTY) else 7 for part in re.findall(r'"c[0-9]+", (.*?) [+] 0', dax)]]}
    if "BROKEN" in dax: raise RuntimeError("Column 'BROKEN' cannot be found.")
    return {"columns": ["Drivers[Driver Name]", "[Fuel Cost per Kilometre]"], "rows": [["Ann Reed", 0.11], ["Tom Hale", None]]}
'''
QUESTIONS = [{"id": "Q1", "question": "What did fuel cost us per kilometre in 2023, for each driver?"}, {"id": "Q2", "question": "Which car is the oldest?"}]

home = pathlib.Path(sys.argv[sys.argv.index("--keep") + 1] if "--keep" in sys.argv else tempfile.mkdtemp(prefix="part2-test-"))
(home / "context").mkdir(parents=True, exist_ok=True)
(home / "context/model.json").write_text(json.dumps(MODEL, indent=1), encoding="utf-8")
(home / "engine.py").write_text(ENGINE, encoding="utf-8")
(home / "questions.json").write_text(json.dumps(QUESTIONS), encoding="utf-8")

# ---------------------------------------------------------------- build_context.py
bc.main(["--home", str(home)])
texts = {level: (home / "context" / f"{level}.md").read_text(encoding="utf-8") for level in bc.LEVELS}
bc.main(["--home", str(home), "--keep-empty"])
check("the same result from the saved list of empty columns", {level: (home / "context" / f"{level}.md").read_text(encoding="utf-8") for level in bc.LEVELS}, texts)
check("model, in full", texts["model"], """# Tables and columns

'Cars'
  [Car ID] integer
  [Plate] text
  [Colour] text
  [Bought On] date
  [Electric] boolean

'Drivers'
  [Driver ID] integer
  [Driver Name] text

'Trip Dates'
  [Date] date
  [Year] integer

'Driver''s Trips'
  [Car ID] integer
  [Driver ID] integer
  [Trip Date] date
  [Kilometres] decimal
  [Fuel [EUR]]] decimal
  [Old Note] text

# Relationships

- One 'Cars' has zero, one or many 'Driver''s Trips': 'Driver''s Trips'[Car ID] = 'Cars'[Car ID]. A filter on 'Cars' also filters 'Driver''s Trips'.
- One 'Drivers' has zero, one or many 'Driver''s Trips': 'Driver''s Trips'[Driver ID] = 'Drivers'[Driver ID]. Filters pass both ways.
- One 'Trip Dates' has zero, one or many 'Driver''s Trips': 'Driver''s Trips'[Trip Date] = 'Trip Dates'[Date]. A filter on 'Trip Dates' also filters 'Driver''s Trips'. This relationship is not active: a query must ask for it with USERELATIONSHIP.

# Columns that hold no values

These columns exist, but every row is empty:

- Cars: Colour
- Driver's Trips: Old Note
""")
check("measures_only, in full", texts["measures_only"], """# Measures

- Total Kilometres: Kilometres of all trips.
- Fuel Cost: What we paid for fuel.
- Fuel Cost per Kilometre: Fuel cost divided by kilometres.

# Columns you can group by or filter by

Cars: Every car we own.
  Cars[Plate] text: The number plate.
  Cars[Colour] text: The colour.
  Cars[Bought On] date: The day we bought it.
  Cars[Electric] boolean: True for an electric car.

Drivers: People who may drive.
  Drivers[Driver Name] text: First and last name.

Trip Dates: One row for each day.
  Trip Dates[Date] date: The day.
  Trip Dates[Year] integer: The calendar year.

# Columns that hold no values

These columns exist, but every row is empty:

- Cars: Colour
""")
described = [t["description"] for t in MODEL["tables"]] + [c["description"] for t in MODEL["tables"] for c in t["columns"]] + [m["description"] for m in MODEL["measures"]]
stripped = texts["model_measures"].split("\n# Measures\n")[0]
for d in sorted({bc.line(d) for d in described if d}, key=len, reverse=True):
    stripped = stripped.replace(": " + d, "")
check("model_measures without its descriptions and measures is exactly model", texts["model"].startswith(stripped))
page = "\n# What the business words mean\n\n" + (HERE / "../part-1/context/independent.md").read_text(encoding="utf-8")
check("model_page is exactly model plus the page of Part 1", (texts["model_page"].count(page), texts["model_page"].replace(page, "")), (1, texts["model"]))
part1_order = lambda t: [line for line in t.split("\n") if line.startswith("# ")]
check("the page stands where Part 1 had it, before the empty columns", part1_order(texts["model_page"]), ["# Tables and columns", "# Relationships", "# What the business words mean", "# Columns that hold no values"])
check("the page is at no other level", [level for level in bc.LEVELS if page.strip() in texts[level]], ["model_page"])
check("no measure at model_page", not any(m["name"] in texts["model_page"] for m in MODEL["measures"]))
check("every measure is at model_measures, the hidden one too", all(f"- [{m['name']}]" in texts["model_measures"] for m in MODEL["measures"]))
check("no measure at model", not any(m["name"] in texts["model"] for m in MODEL["measures"]))
check("no description at model", not any(bc.line(d) in texts["model"] for d in described if d))
check("no measure code and no format anywhere", not any(x in t for t in texts.values() for x in ("SUM(", "DIVIDE", "COUNTROWS", "#,0", "0.00")))
check("measure code in a description is found", bool(bc.code_shown(bc.load_model(home / "context/model.json"), {"x": "It is divide( [Fuel Cost],[Total Kilometres] )."})))
broken = json.loads(json.dumps(MODEL))
for label, change in {"a missing key": lambda m: m["tables"][0]["columns"][0].pop("hidden"), "an unknown type": lambda m: m["tables"][0]["columns"][0].update(type="Variant"), "an unknown cardinality": lambda m: m["relationships"][0].update(cardinality="odd"),
                      "a relationship to nothing": lambda m: m["relationships"][0].update({"to column": "Gone"})}.items():
    copy = json.loads(json.dumps(MODEL))
    change(copy)
    (home / "bad.json").write_text(json.dumps(copy), encoding="utf-8")
    try:
        bc.load_model(home / "bad.json")
        check(f"model.json with {label} must stop", False)
    except bc.ModelError:
        check(label, True)
(home / "bad.json").unlink()

# ---------------------------------------------------------------- translate.py
T = Translator(bc.load_model(home / "context/model.json"))
squeeze = lambda s: " ".join(s.split()).replace("( ", "(").replace(" )", ")")


def good(label, choice, dax):
    try:
        got = squeeze(T.translate(choice)["dax"])
    except ChoiceError as e:
        got = f"refused: {e}"
    check(label, got, squeeze(dax))


def refused(label, choice, words):
    try:
        got = T.translate(choice)["dax"]
    except ChoiceError as e:
        got = str(e)
    check(f"{label}: {got}", words in got)


PER, NAME, YEAR = "Fuel Cost per Kilometre", "Drivers[Driver Name]", "Trip Dates[Year]"
F = lambda field, operator, *value: {"field": field, "operator": operator, **({"value": value[0]} if value else {})}
good("one number", {"action": "query", "measures": [PER], "group_by": [], "filters": [], "order": [], "limit": None, "message": "x"}, 'EVALUATE SUMMARIZECOLUMNS("@Fuel Cost per Kilometre", [Fuel Cost per Kilometre])')
good("group and filter", {"measures": [PER, "Fuel Cost"], "group_by": [NAME], "filters": [F(YEAR, "=", 2023)]},
     """EVALUATE SUMMARIZECOLUMNS('Drivers'[Driver Name], FILTER(VALUES('Trip Dates'[Year]), 'Trip Dates'[Year] = 2023), "@Fuel Cost per Kilometre", [Fuel Cost per Kilometre], "@Fuel Cost", [Fuel Cost])""")
good("two filters on one column become one", {"measures": ["Fuel Cost"], "filters": [F(YEAR, ">=", 2020), F(NAME, "starts with", "A"), F(YEAR, "<", 2023)]},
     """EVALUATE SUMMARIZECOLUMNS(FILTER(VALUES('Trip Dates'[Year]), 'Trip Dates'[Year] >= 2020 && 'Trip Dates'[Year] < 2023), FILTER(VALUES('Drivers'[Driver Name]), LEFT('Drivers'[Driver Name], LEN("A")) = "A"), "@Fuel Cost", [Fuel Cost])""")
good("filter on a measure, sort and limit", {"measures": [PER], "group_by": [NAME], "filters": [F(PER, ">", 0.1)], "order": [{"field": PER, "direction": "desc"}, {"field": NAME, "direction": "asc"}], "limit": 5},
     """EVALUATE TOPN(5, FILTER(SUMMARIZECOLUMNS('Drivers'[Driver Name], "@Fuel Cost per Kilometre", [Fuel Cost per Kilometre]), [@Fuel Cost per Kilometre] > 0.1), [@Fuel Cost per Kilometre], DESC, 'Drivers'[Driver Name], ASC) ORDER BY [@Fuel Cost per Kilometre] DESC, 'Drivers'[Driver Name] ASC""")
good("a list of one table without a measure", {"group_by": ["Cars[Plate]"], "filters": [F("Cars[Electric]", "=", True), F("Cars[Bought On]", "<", "2020-02-29")]},
     """EVALUATE SUMMARIZECOLUMNS('Cars'[Plate], FILTER(VALUES('Cars'[Electric]), 'Cars'[Electric] = TRUE()), FILTER(VALUES('Cars'[Bought On]), 'Cars'[Bought On] < DATE(2020, 2, 29)))""")
good("text is quoted, wildcards are taken literally", {"group_by": ["Cars[Plate]"], "filters": [F("Cars[Plate]", "does not contain", 'a"*?~')]}, """EVALUATE SUMMARIZECOLUMNS('Cars'[Plate], FILTER(VALUES('Cars'[Plate]), NOT (CONTAINSSTRING('Cars'[Plate], "a""~*~?~~"))))""")
good("in, not in, blank", {"measures": ["Fuel Cost"], "filters": [F(YEAR, "in", [2022, 2023]), F(NAME, "not in", ["Ann", "O'Hara"]), F("Cars[Plate]", "is not blank"), F("Cars[Colour]", "is blank", None)]},
     """EVALUATE SUMMARIZECOLUMNS(FILTER(VALUES('Trip Dates'[Year]), 'Trip Dates'[Year] IN {2022, 2023}), FILTER(VALUES('Drivers'[Driver Name]), NOT ('Drivers'[Driver Name] IN {"Ann", "O'Hara"})), FILTER(VALUES('Cars'[Plate]), NOT (ISBLANK('Cars'[Plate]))), FILTER(VALUES('Cars'[Colour]), ISBLANK('Cars'[Colour])), "@Fuel Cost", [Fuel Cost])""")
good("the spellings DAX itself accepts", {"measures": ["[fuel cost]"], "group_by": ["'Trip Dates'[year]"]}, """EVALUATE SUMMARIZECOLUMNS('Trip Dates'[Year], "@Fuel Cost", [Fuel Cost])""")
refused("a measure that does not exist", {"measures": ["Fuel Costs"]}, 'There is no measure called "Fuel Costs" in the list.')
refused("a hidden measure", {"measures": ["Helper"]}, 'There is no measure called "Helper"')
refused("a column that does not exist", {"measures": ["Fuel Cost"], "group_by": ["Drivers[Name]"]}, 'There is no column called "Drivers[Name]"')
refused("a hidden column", {"measures": ["Fuel Cost"], "group_by": ["Drivers[Driver ID]"]}, "There is no column called")
refused("a column without its table", {"measures": ["Fuel Cost"], "group_by": ["Year"]}, 'There is no column called "Year"')
refused("a filter on a name that does not exist", {"measures": ["Fuel Cost"], "filters": [F("Cars[Year]", "=", 1)]}, "There is no measure or column called")
refused("code instead of a name", {"measures": ["SUM(Cars[Plate])"]}, "There is no measure called")
refused("a number in quotes", {"measures": ["Fuel Cost"], "filters": [F(YEAR, "=", "2023")]}, "is not a number")
refused("text without quotes", {"measures": ["Fuel Cost"], "filters": [F(NAME, "=", 5)]}, "is not in quotes")
refused("a date in another form", {"measures": ["Fuel Cost"], "filters": [F("Cars[Bought On]", ">", "31/12/2020")]}, "YYYY-MM-DD")
refused("a date that does not exist", {"measures": ["Fuel Cost"], "filters": [F("Cars[Bought On]", ">", "2023-02-30")]}, "YYYY-MM-DD")
refused("an unknown operator", {"measures": ["Fuel Cost"], "filters": [F(YEAR, "!=", 2023)]}, "is not known. Use one of")
refused("an unknown key", {"measures": ["Fuel Cost"], "having": []}, "These keys are not known: having")
refused("an unknown key in a filter", {"measures": ["Fuel Cost"], "filters": [{**F(YEAR, "=", 2023), "or": 1}]}, "has a key that is not known: or")
refused("a filter without an operator", {"measures": ["Fuel Cost"], "filters": [{"field": YEAR}]}, "needs the key operator")
refused("a filter on a measure that was not chosen", {"measures": ["Fuel Cost"], "filters": [F(PER, ">", 1)]}, "Add it to 'measures' first")
refused("a sort on a column that was not chosen", {"measures": ["Fuel Cost"], "order": [{"field": YEAR, "direction": "asc"}]}, "Add it to 'group_by' first")
refused("a limit without an order", {"measures": ["Fuel Cost"], "group_by": [NAME], "limit": 3}, "'limit' needs 'order'")
refused("two tables without a measure", {"group_by": [NAME], "filters": [F(YEAR, "=", 2023)]}, "all columns must come from one table")
refused("nothing chosen", {"measures": [], "group_by": []}, "Choose at least one")
refused("a name twice", {"measures": ["Fuel Cost", "fuel cost"]}, "is named twice")
refused("a list for one value", {"measures": ["Fuel Cost"], "filters": [F(YEAR, "=", [2022, 2023])]}, "needs one value")
refused("text search in a number", {"measures": ["Fuel Cost"], "filters": [F(YEAR, "contains", "20")]}, "works on text only")
made = [T.translate(c)["dax"] for _, choices in samples(T) for c in choices]
check("the engine check has queries of every kind", len(made) > 50)
check("brackets are closed in every query", all(d.count("(") == d.count(")") for d in made))

# ---------------------------------------------------------------- run.py, with a pretended Claude
asked, lock = [], threading.Lock()
SAY = {"dax": '{"action": "dax", "dax": "EVALUATE Drivers", "message": "m"}', "broken": 'Here: {"action": "dax", "dax": "EVALUATE BROKEN", "message": "m"}', "ask": '{"action": "ask", "message": "Which year?"}',
       "choice": json.dumps({"action": "query", "measures": [PER], "group_by": [NAME], "filters": [F(YEAR, "=", 2023)], "message": "m"}), "wrong name": json.dumps({"action": "query", "measures": ["Fuel price"], "message": "m"}), "prose": "I think it is 5."}


def answers(level, *replies, out):
    """Runs question 1 once at one level. replies: what the pretended Claude says, call after call."""
    todo, asked[:] = list(replies), []

    def pretend(model, system, prompt):
        with lock:
            asked.append((system, prompt))
        reply = todo.pop(0)
        if isinstance(reply, Exception):
            raise reply
        run.spent[0] += 0.01
        return SAY[reply], 0.01, 5, {"input_tokens": 1, "other": 2}
    real, run.call, run.time.sleep = run.call, pretend, lambda s: None
    try:
        r = run.Runner(home, home / "questions.json", home / out, 5)
        said = r.one(("m", level, "Q1", 1))
        path = home / out / "m" / level / "Q1-1.json"
        return said, json.loads(path.read_text(encoding="utf-8")) if path.exists() else None, r
    finally:
        run.call = real


said, rec, _ = answers("model", "dax", out="t1")
check("a query that works", (said, rec["action"], rec["rows"], rec["row_count"], rec["first_error"], len(asked)), ("done", "dax", [["Ann Reed", 0.11], ["Tom Hale", None]], 2, None, 1))
check("the chatbot sees its level and only that", asked[0][0] == run.PROMPT["model"] + texts["model"] and asked[0][1] == QUESTIONS[0]["question"])
said, rec, _ = answers("model", "dax", out="t1")
check("a saved answer is kept", (said, len(asked)), ("kept", 0))
said, rec, _ = answers("model_page", "dax", out="t1")
check("model_page answers in DAX and sees the page", (said, rec["action"], rec["context"], asked[0][0]), ("done", "dax", "model_page", run.PROMPT["model"] + texts["model_page"]))
said, rec, _ = answers("model_measures", "broken", "dax", out="t1")
check("one retry with the engine's message", (rec["first_error"], rec["first_error_from"], rec["first_dax"], rec["row_count"], rec["error"], round(rec["cost_usd"], 2)), ("Column 'BROKEN' cannot be found.", "engine", "EVALUATE BROKEN", 2, None, 0.02))
check("the words of the retry are Part 1's", asked[1][1], QUESTIONS[0]["question"] + "\n\nYour first query was:\nEVALUATE BROKEN\n\nIt failed with this error:\nColumn 'BROKEN' cannot be found.\n\nReply again in the same JSON form.")
said, rec, _ = answers("model", "broken", "broken", out="t2")
check("no second retry", (rec["action"], rec["rows"], rec["error"], len(asked)), ("dax", None, "Column 'BROKEN' cannot be found.", 2))
said, rec, _ = answers("model", "broken", "ask", out="t3")
check("a question back after a failed query", (rec["action"], rec["message"], "rows" in rec, bool(rec["first_error"])), ("ask", "Which year?", False, True))
said, rec, _ = answers("model", "broken", "prose", out="t4")
check("a retry that is not JSON keeps the first failure", (rec["action"], rec["rows"], bool(rec["retry_error"])), ("dax", None, True))
said, rec, _ = answers("model", "prose", out="t5")
check("not JSON: an error without a retry, as in Part 1", (rec["action"], len(asked)), ("error", 1))
said, rec, _ = answers("measures_only", "choice", out="t1")
check("a choice becomes DAX", (rec["action"], rec["choice"]["measures"], "SUMMARIZECOLUMNS" in rec["dax"], rec["row_count"]), ("query", [PER], True, 2))
said, rec, _ = answers("measures_only", "wrong name", "choice", out="t2")
check("a name that does not exist gets one retry", (rec["first_error"], rec["first_error_from"], rec["row_count"], "Your first choice was:" in asked[1][1]), ('There is no measure called "Fuel price" in the list.', "translator", 2, True))
said, rec, _ = answers("measures_only", "dax", out="t3")
check("code at measures_only is not accepted", rec["action"], "error")
said, rec, _ = answers("model", RuntimeError("busy"), "dax", out="t6")
check("a failed call is tried again", (said, len(asked)), ("done", 2))
closed = bc.load_engine(home)
r = answers("model", "dax", out="t7")[2]
r.run_dax = lambda dax, timeout=30: (_ for _ in ()).throw(ConnectionError("no model is open"))
run_call, run.call = run.call, lambda *a: (SAY["dax"], 0.01, 5, {})
said = r.one(("m", "model", "Q2", 1))
check("a closed engine stops the run and saves nothing", (said.split()[0], (home / "t7/m/model/Q2-1.json").exists(), r.one(("m", "model", "Q2", 2)).split()[0]), ("STOPPED", False, "STOPPED"))
r = run.Runner(home, home / "questions.json", home / "t8", 0.001)
run.spent[0] = 1
check("the budget stops the run before a call", r.one(("m", "model", "Q1", 1)), "STOPPED the budget of $0.00 is used")
run.call = run_call
# Never through run.main here: once the real files are frozen, that would start the real run.
lines = home / "FROZEN-test.txt"
for label, text, words in (("the run stops when nothing is frozen", None, "Freeze the files first"), ("the run stops when a file changed", "old", "A file changed"), ("the run goes on when nothing changed", "same", "")):
    if text:
        lines.write_text(text, encoding="utf-8")
    try:
        run.must_be_frozen(lines, "same")
        check(label, "", words)
    except SystemExit as e:
        check(label, words != "" and words in str(e))
part1_prompt = (HERE / "../part-1/run.py").read_text(encoding="utf-8")
for sentence in run.START.split("\n") + run.END.split("\n"):
    old = sentence.replace("Power BI semantic model", "DuckDB database").replace("about the model", "about the database")
    if old:
        check("the prompt keeps Part 1's words: " + old[:50], old in part1_prompt)

print(f"\n{count} checks, {len(bad)} failed")
if bad:
    raise SystemExit("\n  ".join(["FAILED"] + bad))
