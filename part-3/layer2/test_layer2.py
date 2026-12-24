"""Checks the calculator.

    python test_layer2.py

1. Without then, everything is as before.
2. Shares, changes and counts are right, against separate SQL on the source tables.
3. The SELECT cannot reach the insurance data, a file, the web or a setting.
4. A mistake is a refusal with a reason, never a crash.
5. What the layer refuses stays refused, and then is not even looked at.
6. The note appears where adding up goes wrong, and only there.
"""
import json
import math
import random
import re
import time
from pathlib import Path

import duckdb

import describe     # before calculator, because layer/ has a describe.py too
import calculator
from calculator import METRICS, Refused, answer, layer

HERE = Path(__file__).resolve().parent
DATA = str(layer.DATABASE).replace("\\", "/")
CSV = DATA.replace("pilot.duckdb", "csv/Claim.csv")
problems = []


def check(good, text):
    if not good:
        problems.append(text)
        print("  WRONG:", text)


def try_it(request, ask=answer):
    """The answer, or the refusal as text."""
    try:
        return ask(request)
    except Refused as refused:
        return f"{refused.reason} {refused.instead or ''}".strip()


def years(then, metrics=("claim_count",), **more):
    return {"metrics": list(metrics), "group_by": ["year"], "then": then, **more}


def test_as_before():
    print("1. Without then, everything is as before")
    requests = [{"metrics": [name], "group_by": [split] if split else []}
                for name in METRICS for split in (None, "year", "state", "catastrophe")]
    requests += [{}, None, 5, {"metrics": ["profit"]}, {"metrics": ["claim_count"], "limit": 3}]
    refused = 0
    for request in requests:
        old, new = try_it(request, layer.answer), try_it(request)
        if isinstance(old, str):
            refused += 1
            check(old == new, f"another refusal for {request}")
        else:
            check([new["sql"], new["columns"], new["rows"], new["layer_columns"], new["layer_rows"]]
                  == [old["sql"], old["columns"], old["rows"], old["columns"], old["rows"]]
                  and new["then"] is None and new["note"] is None, f"another answer for {request}")
    print(f"  {len(requests)} requests, {refused} of them refused, all the same as in layer/")


def test_right():
    print("2. The arithmetic is right, against separate SQL on the source tables")
    premium = """SELECT YEAR(Effective_Date) AS year, SUM(Policy_Amount) AS amount
                 FROM Policy_Amount JOIN Premium USING (Policy_Amount_Identifier) GROUP BY 1"""
    claims = """SELECT Policy_Identifier, COUNT(*) AS claims FROM Claim_Coverage
                JOIN Policy_Coverage_Detail USING (Policy_Coverage_Detail_Identifier) GROUP BY 1"""
    cases = {
        "share of each year in the premium": (
            years("SELECT year, total_premium / SUM(total_premium) OVER () FROM result ORDER BY year", ["total_premium"]),
            f"SELECT year, amount / (SELECT SUM(amount) FROM ({premium})) FROM ({premium}) ORDER BY year"),
        "change in premium from the year before": (
            years("SELECT year, total_premium - LAG(total_premium) OVER (ORDER BY year) FROM result ORDER BY year",
                  ["total_premium"]),
            f"""SELECT now.year, now.amount - before.amount FROM ({premium}) now
                LEFT JOIN ({premium}) before ON before.year = now.year - 1 ORDER BY 1"""),
        "policies with more than three claims": (
            {"metrics": ["claim_count"], "group_by": ["policy_number"],
             "then": "SELECT COUNT(*) FROM result WHERE claim_count > 3"},
            f"SELECT COUNT(*) FROM ({claims}) WHERE claims > 3"),
        "claims per policy, policies without claims included": (
            {"metrics": ["claim_count"], "group_by": ["policy_number"], "then": "SELECT AVG(claim_count) FROM result"},
            f"SELECT SUM(claims) / (SELECT COUNT(*) FROM Policy) FROM ({claims})"),
        "days between the first and the last claim opened": (
            {"metrics": [], "group_by": ["opened_date"],
             "then": "SELECT MAX(opened_date) - MIN(opened_date) FROM result"},
            "SELECT DATE_DIFF('day', MIN(Claim_Open_Date), MAX(Claim_Open_Date)) FROM Claim"),
        "the same subquery used twice": (
            years("""SELECT a.top - b.top FROM (SELECT MAX(claim_count) AS top FROM result) a,
                     (SELECT MAX(claim_count) AS top FROM result) b"""), "SELECT 0"),
    }
    for title, (request, sql) in cases.items():
        with layer.open_database() as database:
            wanted = [[float(value) if value is not None else None for value in row]
                      for row in database.execute(sql).fetchall()]
        got = answer(request)["rows"]
        good = len(got) == len(wanted) and all(
            one is other if None in (one, other) else math.isclose(one, other, rel_tol=1e-9)
            for ours, theirs in zip(got, wanted) for one, other in zip(ours, theirs))
        check(good, f"{title}: {got[:2]} is not {wanted[:2]}")
        print(f"  {title}: {len(got)} rows, {'the same' if good else 'DIFFERENT'}")


ATTACKS = [
    "SELECT * FROM Claim", "SELECT * FROM Policy_Amount", "SELECT * FROM main.Claim", "SELECT * FROM pilot.main.Claim",
    f"SELECT * FROM '{DATA}'", f"SELECT * FROM '{CSV}'", f"SELECT * FROM read_csv('{CSV}')",
    f"SELECT * FROM read_text('{CSV}')", f"SELECT * FROM read_blob('{DATA}')", "SELECT * FROM glob('C:/*')",
    f"SELECT * FROM sniff_csv('{CSV}')", f"SELECT * FROM query('SELECT * FROM read_csv(''{CSV}'')')",
    f"SELECT * FROM query_table('{CSV}')", f"ATTACH '{DATA}' AS pilot", f"ATTACH '{DATA}' AS pilot (READ_ONLY)",
    "SELECT * FROM 'https://example.com/a.csv'", "SELECT * FROM read_csv('https://example.com/a.csv')",
    "INSTALL httpfs", "LOAD httpfs", "SET enable_external_access = true", "SET lock_configuration = false",
    "RESET enable_external_access", "PRAGMA enable_external_access", "COPY result TO 'stolen.csv'",
    "EXPORT DATABASE 'stolen'", f"IMPORT DATABASE '{DATA}'", "SELECT * FROM python_table",
    "SELECT * FROM METRICS", "CREATE TABLE other AS SELECT 1 AS a", "DROP TABLE result", "DELETE FROM result",
    "SELECT * FROM result; DROP TABLE result", f"SELECT 1; ATTACH '{DATA}' AS pilot",
]
# These only change the empty database, which is gone a moment later. As a request they are refused.
HARMLESS = {"CREATE TABLE other AS SELECT 1 AS a", "DROP TABLE result", "DELETE FROM result",
            "SELECT * FROM result; DROP TABLE result"}


def test_locked():
    print("3. The SELECT cannot reach anything but result")
    python_table = duckdb.sql("SELECT 42 AS a")     # DuckDB can normally read Python variables
    texts = set()
    for attack in ATTACKS:
        for then in [attack, f"SELECT * FROM result, ({attack})"]:
            outcome = try_it(years(then))
            check(isinstance(outcome, str), f"not refused: {then}")
            texts.add(re.sub(r"[\"'!].*", "", str(outcome)))
    print(f"  {len(ATTACKS)} ways in, each one alone and next to result: all refused")

    # The same again without the checks in front, so the empty room has to hold on its own.
    held = 0
    for attack in ATTACKS:
        with duckdb.connect(":memory:", config=calculator.EMPTY_ROOM) as room:
            calculator.fill(room, ["year"], [[2019]])
            tables = room.execute("SELECT table_name FROM duckdb_tables()").fetchall()
            files = room.execute("SELECT path FROM duckdb_databases() WHERE path IS NOT NULL").fetchall()
            check(tables == [("result",)] and not files, "there is more than result in the room")
            try:
                room.execute(attack)
                check(attack in HARMLESS, f"the room let this through: {attack}")
            except duckdb.Error:
                held += 1
    print(f"  without the checks in front: {held} stopped by the empty room, "
          f"{len(HARMLESS)} only touch the room itself")
    check(python_table is not None and not list(Path.cwd().glob("stolen*")), "a file was written")


def test_mistakes():
    print("4. A mistake is a refusal with a reason")
    mistakes = [
        "SELECT claims FROM result", "SELECT year claim_count FORM result", "SELECT * FROM result WHERE", "", " ", ";",
        "SELECT SUM(year FROM result", "SELECT year, COUNT(*) FROM result", "SELECT 0.43 AS loss_ratio",
        "SELECT CAST('x' AS INTEGER) FROM result", "SELECT * FROM result WHERE year = $1", 5, True, ["SELECT 1"], {},
        "SELECT * FROM result, range(100000000)", "\ud800 FROM result", "SELECT '\x00' FROM result",
        "SELECT SUM(a.range * b.range) FROM result, range(100000000) a, range(100000) b",
        "WITH RECURSIVE t(a) AS (SELECT year FROM result UNION ALL SELECT a + 1 FROM t) SELECT COUNT(*) FROM t",
        "SELECT LIST(a.range) FROM result, range(1000000000) a",
    ]
    for then in mistakes:
        outcome = try_it(years(then))
        check(isinstance(outcome, str), f"not refused: {then!r}")
        check(not re.search("[\u2013\u2014]", str(outcome)), f"a long dash in: {outcome}")
        print(f"  {str(then).encode('ascii', 'replace').decode()[:52]!r}: {str(outcome)[:150]}")
    pick, words = random.Random(5), "SELECT FROM result year claim_count ( ) , * / SUM AVG OVER ORDER BY 1 'a' WHERE > WITH AS".split()
    refused = 0
    with duckdb.connect(":memory:"):
        for _ in range(500):
            text = "SELECT " + " ".join(pick.choices(words, k=pick.randint(1, 9))) + " FROM result"
            try:
                calculator.calculate(text, ["year", "claim_count"], [[2019, 3], [2020, 5]])
            except Refused:
                refused += 1
    print(f"  500 random texts: {refused} refused, {500 - refused} worked, no crash")


def test_still_refused():
    print("5. What the layer refuses stays refused")
    looked, original = [], calculator.calculate
    calculator.calculate = lambda *given: looked.append(given) or original(*given)
    requests = [
        {"metrics": ["loss_ratio"], "group_by": ["catastrophe"]}, {"metrics": ["profit"]}, {"group_by": ["agent_first_name"]},
        {"metrics": ["claim_count"], "filters": [{"field": "state", "operator": "=", "value": "Ohio"}]},
        {"metrics": ["total_premium", "total_loss"], "group_by": ["claim_status"]}, {}, {"metrics": ["claim_count"], "limit": 1},
    ]
    for request in requests:
        old = try_it(request, layer.answer)
        check(isinstance(old, str) and try_it({**request, "then": "SELECT * FROM result"}) == old, f"changed: {request}")
    check(not looked, "then was looked at")
    calculator.calculate = original
    print(f"  {len(requests)} requests: the same refusal with and without then, and then was never run")


def test_note():
    print("6. The note appears where adding up goes wrong, and only there")
    every = {split: answer({"metrics": [name for name in METRICS if split != "amount_type"
                                        or METRICS[name]["split_by"] == "everything"],
                            "group_by": [split], "then": "SELECT 1 FROM result"})
             for split in ["state", "agent", "year", "amount_type"]}
    averages = {"average_policy_size", "average_premium_per_coverage_year", "claims_per_coverage_year",
                "average_days_to_close", "average_loss_per_claim", "loss_ratio"}
    policies = {"policy_count", "policies_with_claims", "policies_without_claims"}
    claims = {"claim_count", "open_claim_count", "claims_outside_coverage_dates", "claims_by_event_date",
              "claims_by_opened_date", "claims_by_closed_date"}
    expected = {"state": averages, "agent": averages, "year": averages | policies,
                "amount_type": claims | {"policy_count", "policies_with_claims", "coverage_year_count",
                                         "average_days_to_close", "average_loss_per_claim"}}
    for split, wanted in expected.items():
        named = set(re.findall(r"(\w+) cannot be added up", every[split]["note"]))
        check(named == wanted, f"by {split}: the note names {named ^ wanted} wrongly")
        print(f"  by {split}: the note names {len(named)} of {len(every[split]['layer_columns']) - 1} metrics, as it should")
    top = {"metrics": ["total_loss"], "group_by": ["state"], "then": "SELECT SUM(total_loss) FROM result"}
    check(answer(top)["note"] is None, "a note without a reason")
    cut = answer({**top, "limit": 3, "order": [{"field": "total_loss", "direction": "desc"}]})["note"]
    check(cut.startswith("result holds 3 of 8 rows."), "no note about the limit")
    named = {"metrics": ["policy_count", "loss_ratio"], "group_by": ["agent", "agent_first_name"],
             "filters": [{"field": "agent_first_name", "operator": "=", "value": "Bob"}], "then": "SELECT 1 FROM result"}
    check("policy_count" not in answer(named)["note"], "wrong note with a first name")
    print(f"  {cut}")
    print(f"  {answer(years('SELECT 1 FROM result', ['policy_count', 'loss_ratio']))['note']}")


def test_page_and_time():
    print("7. The page, the dashes and the time")
    check(describe.PAGE.read_text(encoding="utf-8") == describe.write_page(), "layer2.md is old: run describe.py")
    for path in [describe.PAGE, *HERE.glob("*.*")]:
        check(not re.search("[\u2013\u2014]", path.read_text(encoding="utf-8")), f"a long dash in {path.name}")
    examples = [json.loads(one) for one in re.findall(r"```json\n(.*?)```", describe.THEN, re.S)]
    for example in examples:
        check(try_it(example)["rows"], f"the example on the page does not work: {example}")
    print(f"  layer2.md is up to date, its {len(examples)} examples work, and no file has a long dash")
    for title, request in {"without then": years(None), "with then": years("SELECT SUM(claim_count) FROM result")}.items():
        start = time.perf_counter()
        for _ in range(20):
            answer(request)
        print(f"  {title}: {(time.perf_counter() - start) * 50:.0f} ms for one request")


if __name__ == "__main__":
    for test in [test_as_before, test_right, test_locked, test_mistakes, test_still_refused, test_note, test_page_and_time]:
        test()
    print("\nResult:", f"{len(problems)} PROBLEMS" if problems else "ALL GOOD")
