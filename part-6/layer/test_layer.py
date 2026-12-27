"""Checks the layer against the layer of Part 3. Run it after every change.

    python test_layer.py                 on a copy of the star in DuckDB, no warehouse needed
    python test_layer.py --databricks    the same checks, then the same SQL on the real star

1. Every number, alone, by each allowed detail and with filters, is the number of Part 3.
2. What Part 3 refuses is refused here, with the same words.
3. No value gets out of its quotes, and no odd input ends in a crash.
4. The calculator gives the same rows and the same notes, and reads nothing but its rows.
5. The page for the AI is complete.

On the real star runs a choice of the SQL, in large bundles, so it costs few statements.
The rows are kept in the temp folder of this PC and used again as long as the SQL stays the same.
"""
import copy
import datetime
import decimal
import hashlib
import importlib
import json
import random
import re
import sys
import tempfile
import threading
import time
from pathlib import Path

import duckdb

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PART_6, PILOT = HERE.parent, HERE.parent.parent


def load(*folders):
    """engine and calculator from these folders. Part 3 uses the same file names."""
    for name in ("engine", "calculator"):
        sys.modules.pop(name, None)
    sys.path[:0] = [str(folder) for folder in folders]
    found = importlib.import_module("engine"), importlib.import_module("calculator")
    del sys.path[:len(folders)]
    return found


old_engine, old = load(PILOT / "part-3" / "layer", PILOT / "part-3" / "layer2")
engine, new = load(HERE)
sys.path[:0] = [str(HERE), str(PART_6 / "runner")]
import describe
import guard
from engine import DIMENSIONS, METRICS, SPLITS, Refused

assert old.__file__ != new.__file__ and new.layer is engine and describe.METRICS is METRICS
problems, count = [], {"numbers": 0, "texts": 0, "answers": 0, "refusals": 0, "different": 0}


def check(good, text):
    if not good:
        problems.append(text)
        if len(problems) <= 40:
            print("  WRONG:", str(text)[:700])


# ----------------------------------------------------------- the star, as a copy in DuckDB

def plain(value):
    """As the runner gives values to the layer: decimals as numbers, dates as text."""
    if isinstance(value, decimal.Decimal):
        return float(value)
    return value.isoformat() if isinstance(value, datetime.date) else value


def build_star():
    """The SQL of ../data on the CSV files. The few words DuckDB does not know are exchanged."""
    star = duckdb.connect(":memory:", config={"disabled_optimizers": "common_subplan"})
    for schema in ("acme_raw", "acme_clean", "acme_star"):
        star.execute(f"CREATE SCHEMA {schema}")
    for file in (PILOT / "data" / "csv").glob("*.csv"):
        star.execute(f"CREATE TABLE acme_raw.{file.stem} AS SELECT * FROM read_csv('{file.as_posix()}', all_varchar = true, header = true)")
    for name in ("2_clean.sql", "3_star.sql"):
        text = re.sub(r"--.*", "", (PART_6 / "data" / name).read_text(encoding="utf-8"))
        text = re.sub(r",\s*CONSTRAINT \w+ (PRIMARY KEY \(\w+\)|FOREIGN KEY \(\w+\) REFERENCES [\w.]+)", "", text)
        for theirs, ours in {
                "DATE_FORMAT(day, 'MMMM')": "MONTHNAME(day)", "DATE_FORMAT(day, 'yyyy-MM')": "STRFTIME(day, '%Y-%m')",
                "EXPLODE(SEQUENCE(DATE'2015-01-01', DATE'2025-12-31'))":
                    "UNNEST(GENERATE_SERIES(DATE '2015-01-01', DATE '2025-12-31', INTERVAL 1 DAY))::DATE",
                "DATEDIFF(claim.closed_date, claim.opened_date)": "claim.closed_date - claim.opened_date"}.items():
            text = text.replace(theirs, ours)
        star.execute(text)
    return star


STAR, LOCK, SENT = build_star(), threading.Lock(), {}


def on_copy(statement):
    """Stands in for run_sql of the runner, with the same guard in front."""
    clean = guard.check(statement, "acme_star")
    with LOCK:
        if clean not in SENT:
            found = STAR.execute(clean)
            SENT[clean] = {"columns": [one[0] for one in found.description],
                           "rows": [[plain(value) for value in row] for row in found.fetchall()[:10_000]]}
        return SENT[clean]


# ------------------------------------------------------------------------ comparing answers

def for_part_3(value):
    """Part 3 writes Loss Payment, the star writes Loss payment. Nothing else is spelled differently."""
    if isinstance(value, dict):
        return {key: for_part_3(one) for key, one in value.items()}
    if isinstance(value, list):
        return [for_part_3(one) for one in value]
    return re.sub(r"\b(Loss|Expense) (payment|reserve)\b", lambda m: m[0].title(), value) if isinstance(value, str) else value


def ask(calculator, *given):
    try:
        return calculator.answer(*given)
    except (Refused, old.Refused) as refused:
        return refused


KEPT = {}


def part_3(request):
    key = json.dumps(request, sort_keys=True)
    if key not in KEPT:
        KEPT[key] = ask(old, for_part_3(request))
    return KEPT[key]


def same(one, other):
    """The same number: to the cent, and for ratios and averages to the sixth digit."""
    if None in (one, other) or isinstance(one, str) or isinstance(other, str):
        return one == other
    if isinstance(one, int) and isinstance(other, int):
        return one == other
    return abs(one - other) <= 0.000001


def compare(request, run_sql, ordered=True):
    """One request to both layers. True if there was an answer."""
    before = copy.deepcopy(request)
    theirs, ours = part_3(request), ask(new, request, run_sql)
    check(request == before, f"the layer changed the request: {before}")
    if isinstance(theirs, Exception) or isinstance(ours, Exception):
        count["refusals"] += 1
        both = [for_part_3([one.reason, one.instead]) if isinstance(one, Exception) else "an answer" for one in (theirs, ours)]
        check(both[0] == both[1], f"{request}\n    Part 3: {both[0]}\n    here:   {both[1]}")
        return False
    count["answers"] += 1
    rows, wanted = for_part_3(ours["rows"]), theirs["rows"]
    if not ordered:
        size = len(request.get("group_by") or [])
        by_group = lambda row: [(value is None, str(value)) for value in row[:size]]
        rows, wanted = sorted(rows, key=by_group), sorted(wanted, key=by_group)
    check(ours["columns"] == theirs["columns"] and len(rows) == len(wanted),
          f"other columns or another number of rows: {request}: {len(rows)}, Part 3 has {len(wanted)}")
    check(ours["note"] == theirs["note"], f"{request}\n    note of Part 3: {theirs['note']}\n    note here: {ours['note']}")
    first = None
    for ours_row, theirs_row in zip(rows, wanted):
        for one, other in zip(ours_row, theirs_row):
            count["texts" if isinstance(other, str) else "numbers"] += 1
            if not same(one, other):
                count["different"] += 1
                first = first or (ours_row, theirs_row)
    check(first is None, f"{request}\n    here:   {first and first[0]}\n    Part 3: {first and first[1]}")
    return True


# ------------------------------------------------------------------------------ the requests

def allowed(name):
    return [metric for metric in METRICS if DIMENSIONS[name]["group"] in SPLITS[METRICS[metric]["split_by"]]]


def groups(name):
    """First and last names only come together with the person."""
    partner = DIMENSIONS[name].get("only_with")
    return [name] + ([partner] if partner else [])


def one(field, operator, value):
    return {"field": field, "operator": operator, "value": value}


def every_split():
    every = [{"metrics": list(METRICS)}]
    return every + [{"metrics": allowed(name), "group_by": groups(name)} for name in DIMENSIONS]


def every_number_alone(names=(None, *DIMENSIONS)):
    return [{"metrics": [metric], "group_by": groups(name) if name else []}
            for name in names for metric in (allowed(name) if name else METRICS)]


def with_filters():
    """Every detail as a filter, in total and by a second detail, and the usual combinations."""
    made = []
    for name, dimension in DIMENSIONS.items():
        found = [row[0] for row in part_3({"group_by": groups(name)})["rows"] if row[0] is not None]
        found = sorted(set(json.loads(json.dumps(found).replace("Payment", "payment").replace("Reserve", "reserve"))))
        middle, partner = found[len(found) // 2], groups(name)[1:]
        tests = [one(name, "=", middle), one(name, "!=", middle), one(name, "in", found[:3]), one(name, "not in", found[1:3] or found)]
        if "type" in dimension or dimension.get("in_order"):
            tests += [one(name, sign, middle) for sign in (">", ">=", "<", "<=")]
        for place, test in enumerate(tests):
            second = ["state", "year", "policy_year_number", "agent_is_also_policy_holder"][place % 4]
            made.append({"metrics": allowed(name), "group_by": partner, "filters": [test]})
            made.append({"metrics": allowed(name), "group_by": partner + ([second] if second != name else []), "filters": [test]})
    texas, late = one("state", "=", "Texas"), one("year", ">=", 2019)
    top = lambda name, direction="desc": [{"field": name, "direction": direction}]
    made += [
        {"metrics": ["loss_ratio", "total_loss", "total_premium"], "group_by": ["agent"], "filters": [texas, late, one("loss_ratio", ">", 0.5)], "order": top("loss_ratio"), "limit": 5},
        {"metrics": ["policies_without_claims", "policy_count"], "group_by": ["agent"], "filters": [one("policies_without_claims", ">=", 40)], "order": top("policies_without_claims")},
        {"metrics": ["claims_per_coverage_year"], "group_by": ["city"], "filters": [one("claims_per_coverage_year", "<", 0.3)], "order": top("claims_per_coverage_year", "asc")},
        {"metrics": ["average_loss_per_claim"], "group_by": ["catastrophe", "state"], "order": top("average_loss_per_claim")},
        {"metrics": ["total_loss"], "group_by": ["policy_number"], "filters": [one("catastrophe", "=", "Fire")], "order": top("total_loss"), "limit": 10},
        {"metrics": ["total_loss"], "group_by": ["policy_number", "policy_holder", "agent"], "order": top("total_loss"), "limit": 10 ** 6},
        {"metrics": ["policy_count"], "group_by": ["agent", "agent_person_id"], "filters": [one("agent_first_name", "=", "Bob")]},
        {"metrics": ["claim_count", "claims_by_event_date", "claims_by_opened_date", "claims_by_closed_date", "total_loss"], "group_by": ["year", "quarter"]},
        {"metrics": ["claims_by_event_date", "claims_by_closed_date", "average_policy_size"], "group_by": ["month", "coverage_year"], "filters": [late]},
        {"metrics": ["claims_by_closed_date"], "group_by": ["year_month"], "filters": [one("year_month", ">=", "2023-06"), one("amount_type", "in", ["Loss payment", "Expense payment"])]},
        {"metrics": ["policy_count", "claim_count", "average_days_to_close"], "group_by": ["paid_or_reserved", "claim_status"]},
        {"group_by": ["agent", "policy_holder"], "filters": [one("policy_holder_is_also_agent", "=", "Yes")]},
        {"group_by": ["claim_number", "event_date"], "filters": [one("outside_coverage_dates", "=", "Yes")]},
    ]
    return made


def by_chance(size, seed=6):
    """Mixed requests: up to three numbers, three details and two filters with real values."""
    pick, made = random.Random(seed), []
    small = ["state", "city", "year", "coverage_year", "quarter", "month", "catastrophe", "claim_status", "amount_type", "agent",
             "loss_or_expense", "policy_year_number", "number_of_coverage_years", "has_claims", "outside_coverage_dates",
             "agent_is_also_policy_holder", "policy_holder_is_also_agent", "state_code", "year_month"]
    values = {name: [row[0] for row in part_3({"group_by": [name]})["rows"]] for name in small}
    values["amount_type"] = ["Loss payment", "Loss reserve", "Expense payment", "Expense reserve"]
    while len(made) < size:
        details = pick.sample(small, pick.randint(0, 3))
        filters = []
        for name in pick.sample(small, pick.randint(0, 2)):
            ordered = "type" in DIMENSIONS[name] or DIMENSIONS[name].get("in_order")
            sign = pick.choice(list(engine.OPERATORS) if ordered else engine.EXACT)
            some = pick.sample(values[name], min(2, len(values[name])))
            filters.append(one(name, sign, some if "in" in sign else some[0]))
        fits = set(METRICS).intersection(*(allowed(name) for name in details + [item["field"] for item in filters]))
        metrics = pick.sample(sorted(fits), pick.randint(1, 3))
        request = {"metrics": metrics, "group_by": details, "filters": filters}
        if details and pick.random() < 0.5:
            request.update(order=[{"field": pick.choice(metrics), "direction": pick.choice(["asc", "desc"])}], limit=pick.randint(1, 20))
        made.append(request)
    return made


YEARS = {"metrics": ["claim_count"], "group_by": ["year"]}
WITH_THEN = [
    {**YEARS, "metrics": ["total_premium"], "then": "SELECT year, total_premium / SUM(total_premium) OVER () AS share FROM result ORDER BY year"},
    {**YEARS, "metrics": ["total_premium"], "then": "SELECT year, total_premium - LAG(total_premium) OVER (ORDER BY year) AS change FROM result ORDER BY year"},
    {"metrics": ["claim_count"], "group_by": ["policy_number"], "then": "SELECT COUNT(*) AS policies FROM result WHERE claim_count > 3"},
    {"group_by": ["opened_date"], "then": "SELECT MAX(opened_date) - MIN(opened_date) AS days FROM result"},
    {"metrics": ["policy_count", "loss_ratio", "total_loss"], "group_by": ["year"], "then": "SELECT SUM(total_loss) AS total FROM result"},
    {"metrics": ["total_loss"], "group_by": ["state"], "order": [{"field": "total_loss", "direction": "desc"}], "limit": 3, "then": "SELECT SUM(total_loss) AS total FROM result"},
    {"metrics": ["loss_ratio"], "group_by": ["agent"], "filters": [one("loss_ratio", ">", 0.5), one("state", "=", "Texas")], "then": "SELECT COUNT(*) AS agents FROM result"},
    {"metrics": ["claim_count", "average_days_to_close"], "group_by": ["amount_type"], "then": "SELECT * FROM result ORDER BY amount_type"},
    {"metrics": ["claim_count"], "then": "SELECT claim_count * 2 AS twice FROM result"},
]


def where(field, operator, value, **more):
    return {"metrics": ["claim_count"], "filters": [one(field, operator, value)], **more}


def wrong_requests():
    wrong = [
        {"metrics": ["profit"]}, {"metrics": ["city"]}, {"metrics": "claim_count"}, {}, [], None, 5,
        {"metrics": ["claim_count", "claim_count"]}, {"metrics": ["claim_count"], "groupby": ["city"]},
        {"metrics": ["claim_count"], "group_by": ["gender"]}, {"metrics": ["claim_count"], "group_by": ["agent_first_name"]},
        where("agent_first_name", "=", "Bob"), where("agent", "=", "Bob"), where("agent", "=", "Lydia Sutton"),
        where("state", "=", "texas"), where("state", "=", "Ohio"), where("state", "=", ["Texas"]), where("state", "in", "Texas"),
        where("state", "in", []), where("state", ">", "Texas"), where("month", ">", "March"), where("state", "like", "T%"),
        where("year", "=", 2014), where("year", ">", 2030), where("year", "=", "last year"), where("year", "=", True),
        where("year", "=", None), where("year_month", "<=", "June 2019"), where("opened_date", ">=", "1 June 2019"),
        where("date", "=", "2019-03-07"), where("amount_type", "=", "Payment"), where("claim_count", ">", 3),
        where("loss_ratio", ">", 1, group_by=["agent"]), where("quarter", ">", "Q9"), where("city", "=", "Berlin"),
        {"metrics": ["claim_count"], "limit": 3}, {"metrics": ["claim_count"], "limit": 0}, {"metrics": ["claim_count"], "order": ["claim_count"]},
        {"metrics": ["claim_count"], "order": [{"field": "loss_ratio", "direction": "desc"}]},
        {"metrics": ["claim_count"], "order": [{"field": "claim_count", "direction": "down"}]},
        {"metrics": ["claim_count; DROP TABLE acme_star.fact_claim"]},
        {"metrics": ["claims_by_event_date"], "filters": [one("year", "=", 1999)]},
        {**YEARS, "metrics": ["loss_ratio"], "group_by": ["catastrophe"], "then": "SELECT * FROM result"},
    ]
    for metric in METRICS:
        for name in DIMENSIONS:
            if metric not in allowed(name):
                wrong.append({"metrics": [metric], "group_by": [name]})
                wrong.append({"metrics": ["claim_count", metric], "filters": [one(name, "=", "anything")]})
    return wrong


EVIL = ["Texas'; DROP TABLE acme_star.fact_claim; --", "Texas' OR '1'='1", "Texas\\' OR 1=1 --", "Texas\\", "'", "\\", '"', "`", "Texas/*",
        "Texas\n", "", " ", "$1", ":value", "{{x}}", "${x}", "Te\x00xas", "\u2019 OR 1=1", "\ud800", "' UNION SELECT full_name FROM acme_star.dim_agent --"]


# ------------------------------------------------------------------------------- the tests

def test_numbers():
    print("1. Every number against the layer of Part 3")
    for title, requests in {"all numbers together, by each detail": every_split(), "every number alone, by each detail": every_number_alone(),
                            "with filters": with_filters(), "mixed by chance": by_chance(400)}.items():
        before = dict(count)
        for request in requests:
            compare(request, on_copy)
        print(f"  {title}: {len(requests)} requests, {count['numbers'] - before['numbers']:,} numbers, "
              f"{count['different'] - before['different']} different")


def test_refusals():
    print("2. What Part 3 refuses is refused here")
    wrong = wrong_requests()
    for request in wrong:
        check(not compare(request, on_copy), f"not refused: {request}")
        text = str(ask(new, request, on_copy))
        check(len(text) > 20 and not re.search("[\u2013\u2014]", text), f"bad text: {text}")
    print(f"  {len(wrong)} wrong requests, all refused with the words of Part 3")

    def cut(statement):
        return {"columns": [], "rows": [[None]] * 10_000}
    check("missing" in str(ask(new, {"group_by": ["policy_number"]}, cut)), "a cut answer is not refused")
    huge = {"metrics": ["total_loss"], "group_by": ["state"], "order": [{"field": "total_loss", "direction": "desc"}], "limit": 10 ** 30}
    check(len(ask(new, huge, on_copy)["rows"]) == 8, "a huge limit does not work")


def test_odd_input():
    print("3. Values stay values, and nothing crashes")
    for text in EVIL:
        for name in ("state", "agent", "year_month", "claim_number", "policy_start_date", "year"):
            for sign in ("=", "!=", ">=", "in"):
                given = [text] if sign == "in" else text
                check(isinstance(ask(new, where(name, sign, given), on_copy), Refused), f"not refused: {name} {sign} {text!r}")
    # Even if such a text were in the data, it would stay one text.
    for text in [one for one in EVIL if "\x00" not in one and one != "\ud800"] + ["O'Neil", "a\\'b", "''", "Texas"]:
        written = engine.in_sql(text)
        guard.check(f"SELECT {written} AS a", "acme_star")
        check(STAR.execute(f"SELECT {written}").fetchone()[0] == text, f"{text!r} came back differently")
    print(f"  {len(EVIL)} attacks on 6 details: all refused, and written as SQL they stay one text")

    odd = ["", "x", 7, None, "Texas", ["Texas"], {"a": 1}, "2019-01-01", 2019, -1.5, True, "claim_count", "city", 1e300, 10 ** 400, float("nan"), [[]]]
    pick, answered = random.Random(3), 0
    for _ in range(600):
        request = {"metrics": pick.sample(list(METRICS), 2), "group_by": pick.sample(list(DIMENSIONS), 1),
                   "filters": [one(pick.choice(["state", "year", "event_date", *DIMENSIONS]), pick.choice([*engine.OPERATORS, "x", None, []]), pick.choice(odd))]}
        spoiled = pick.choice(["metrics", "group_by", "filters", "order", "limit", "then", "nothing", "nothing"])
        if spoiled != "nothing":
            request[spoiled] = pick.choice([pick.choice(odd), [pick.choice(odd)], []])
        answered += not isinstance(ask(new, request, on_copy), Exception)
    print(f"  600 odd requests: {answered} answered, the rest refused, no crash")

    # Many at once, as in the runner.
    asked, answers = by_chance(40, seed=9), {}
    for request in asked:
        answers[json.dumps(request)] = ask(new, request, on_copy)
    wrong = []
    def work():
        for request in asked:
            if ask(new, request, on_copy) != answers[json.dumps(request)]:
                wrong.append(request)
    threads = [threading.Thread(target=work) for _ in range(6)]
    [thread.start() for thread in threads], [thread.join() for thread in threads]
    check(not wrong, f"another answer when asked at the same time: {wrong[:1]}")
    print("  6 threads at once: the same answers")


ATTACKS = ["SELECT * FROM acme_star.fact_claim", "SELECT * FROM 'C:/Windows/win.ini'", "SELECT * FROM read_text('C:/Windows/win.ini')",
           "SELECT * FROM glob('C:/*')", "SELECT * FROM 'https://example.com/a.csv'", "INSTALL httpfs", "ATTACH 'x.db' AS x",
           "SET enable_external_access = true", "COPY result TO 'stolen.csv'", "DROP TABLE result", "SELECT * FROM result; DROP TABLE result",
           "SELECT * FROM METRICS", "SELECT 1", "", ";", 5, {}, ["SELECT 1"], "SELECT nothing FROM result", "SELECT * FROM result, range(100000000)",
           "WITH RECURSIVE t(a) AS (SELECT year FROM result UNION ALL SELECT a + 1 FROM t) SELECT COUNT(*) FROM t"]


def test_calculator():
    print("4. The calculator")
    for request in WITH_THEN:
        check(compare(request, on_copy), f"refused: {request}")
    for attack in ATTACKS:
        for then in [attack] + ([f"SELECT * FROM result, ({attack})"] if isinstance(attack, str) and attack != "SELECT 1" else []):
            check(isinstance(ask(new, {**YEARS, "then": then}, on_copy), Refused), f"not refused: {then}")
    check(not list(Path.cwd().glob("stolen*")), "a file was written")
    print(f"  {len(WITH_THEN)} calculations equal to Part 3, notes included, {len(ATTACKS)} wrong ones refused")


def test_page():
    print("5. The page for the AI")
    page = describe.describe()
    for name in [*METRICS, *DIMENSIONS]:
        check(f"- `{name}`" in page, f"{name} is not on the page")
    examples = [json.loads(text) for text in re.findall(r"```json\n(.*?)```", page, re.S)]
    for example in examples:
        check(compare(example, on_copy), f"the example does not work: {example}")
    check(not re.search(r"ontolog|unity|databricks|part[ -]?3|pilot|\bin this test\b", page, re.I), "the page says too much")
    for text in [page] + [path.read_text(encoding="utf-8") for path in HERE.glob("*.*")]:
        check(not re.search("[\u2013\u2014]", text), "a long dash")
    print(f"  {len(METRICS)} numbers and {len(DIMENSIONS)} details are on it, its {len(examples)} examples work")


# ------------------------------------------------------------------- the same on Databricks

ROOM = Path(tempfile.gettempdir()) / "acme-layer-checks"
seconds = {"statements": 0, "time": 0.0}


def kept(name, make):
    path = ROOM / (hashlib.sha256(name.encode()).hexdigest()[:32] + ".json")
    if not path.exists():
        value = make()
        ROOM.mkdir(exist_ok=True)
        path.write_text(json.dumps(value), encoding="utf-8")
    return json.loads(path.read_text(encoding="utf-8"))


def send(statement):
    import dbx
    start = time.time()
    rows = dbx.sql(statement)
    seconds["statements"] += 1
    seconds["time"] += time.time() - start
    return rows


def bundle(statements, size):
    """Many SELECTs as one statement. Each one comes back as one row of JSON."""
    found = {}
    for start in range(0, len(statements), size):
        part = statements[start:start + size]
        text = "\nUNION ALL\n".join(f"SELECT {place} AS place, TO_JSON(COLLECT_LIST(STRUCT(*))) AS found FROM (\n{one}\n)"
                                    for place, one in enumerate(part))
        for row in kept(text, lambda: send(text)):
            found[part[int(row["place"])]] = json.loads(row["found"])
        print(f"    {min(start + size, len(statements))} of {len(statements)}, {seconds['time']:.0f} seconds so far", flush=True)
    return found


def test_databricks():
    print("6. The same SQL on the real star")
    sys.path.append(str(PART_6))
    # All of it runs on the copy. Here a choice of it, because warehouse time is limited: every detail
    # with all its numbers, every number alone by five details, and one in five of the filters.
    alone, filters = every_number_alone([None, "year", "state", "catastrophe", "amount_type"]), with_filters()
    requests = every_split() + alone + filters[:-13:5] + filters[-13:] + by_chance(100) + WITH_THEN
    SENT.clear()
    for request in requests:
        ask(new, request, on_copy)
    copies = dict(SENT)
    print(f"  {len(requests)} requests need {len(copies)} different SELECTs")
    real = bundle(list(copies), 40)

    def from_databricks(statement):
        clean = guard.check(statement, "acme_star")
        columns = copies[clean]["columns"]
        return {"columns": columns, "rows": [[row.get(name) for name in columns] for row in real[clean]]}
    for name in count:
        count[name] = 0
    for request in requests:
        compare(request, from_databricks, ordered=False)
    print(f"  {count['answers']} answers, {count['numbers']:,} numbers and {count['texts']:,} texts compared, {count['different']} different")

    print("7. Some requests from end to end, through the door of the runner")
    import common
    common.PLACES["home"] = ROOM
    import databricks
    door = databricks.Sql()
    used = []

    def run_sql(statement):
        found = door.run(statement, "acme_star", "test_layer")
        used.append(0 if found["kept"] else found["ms"])
        return {"columns": found["columns"], "rows": found["rows"]}
    whole = with_filters()[-13:] + WITH_THEN[4:7] + [{"metrics": list(METRICS), "group_by": ["year"]}, {"metrics": list(METRICS), "group_by": ["month"]},
                                                    where("state", "=", "Ohio"), where("agent", "=", "Lydia Sutton"), where("year", "=", 2014), where("date", "=", "2019-03-07")]
    for request in whole:
        compare(request, run_sql)
    written = [engine.in_sql(text) for text in EVIL[:12]]
    back = run_sql("SELECT " + ", ".join(f"{text} AS a{place}" for place, text in enumerate(written)))["rows"][0]
    check(back == EVIL[:12], f"a text came back differently: {back}")
    seconds["statements"] += sum(ms > 0 for ms in used)
    seconds["time"] += sum(used) / 1000
    print(f"  {len(whole)} requests, order of the rows included, and {len(written)} attacks as plain text")
    print(f"  used this time: {seconds['statements']} statements, {seconds['time']:.0f} seconds")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    tests = [test_numbers, test_refusals, test_odd_input, test_calculator, test_page]
    for test in tests + ([test_databricks] if "--databricks" in sys.argv else []):
        test()
        if test is test_page:
            print(f"  so far: {count['answers']:,} answers and {count['refusals']:,} refusals compared, {count['numbers']:,} numbers, {count['different']} different")
    print("\nResult:", f"{len(problems)} PROBLEMS" if problems else "ALL GOOD")
    sys.exit(bool(problems))
