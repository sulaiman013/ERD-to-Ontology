"""Proves score.py: every test goes through a saved answer file and a real query, as in a run.

    python -I test_score.py
"""
import csv
import json
import os
import sys
import tempfile
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score

KEY = score.Key()
with open(os.path.join(score.KEY, "answer_key.json"), encoding="utf-8") as f:
    STORED = json.load(f)["questions"]

# Written out by hand, on purpose not read from score.py: the stored versions that must count as fair.
MUST_BE_FAIR = {("Q1", "in_force_only"), ("Q3", "losses_without_expenses"), ("Q4", "average_per_year"), ("Q4", "coverage_limit"),
                ("Q5", "claim_years_only"), ("Q5", "losses_without_expenses"), ("Q5", "losses_without_expenses_claim_years"),
                ("Q6", "losses_without_expenses"), ("Q6", "claims_by_event_date"), ("Q6", "claims_by_open_date"), ("Q10", "last_day_excluded")}
TEXT_COLUMNS = {"policy_number", "agent_name", "name", "birth_date", "claim_number"}

box = tempfile.mkdtemp(prefix="score-test-")
folder = os.path.join(box, "test-model", "names")
os.makedirs(folder)
tests = []


def add(label, qid, want, sql=None, matched=None, cause=None, **answer):
    """Save one answer file and remember which verdict it must get."""
    n = len(tests) + 1
    body = {"model": "test-model", "context": "names", "question_id": qid, "run": n, "action": "sql", "sql": sql, "message": "", "first_error": None, "cost_usd": 0, "ms": 0}
    with open(os.path.join(folder, f"{qid}-{n}.json"), "w", encoding="utf-8") as f:
        json.dump(body | answer, f)
    tests.append((label, qid, n, want, matched, cause))


def stored(file):
    with open(os.path.join(score.KEY, file), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def values(columns, rows):
    """A query that returns exactly these rows."""
    def cell(name, v):
        return "NULL" if v == "" else "'" + v.replace("'", "''") + "'" if name in TEXT_COLUMNS else v
    return f"SELECT * FROM (VALUES {', '.join('(' + ', '.join(cell(c, v) for c, v in zip(columns, r)) + ')' for r in rows)}) t({', '.join(columns)})"


# ---------------------------------------------------------------- 1. every stored right answer and all 55 wrong versions
base = {}
for q in STORED:
    base[q["id"]] = values(*stored(q["right_file"]))
    add("stored right answer", q["id"], "right", base[q["id"]])
    for w in q["wrong_versions"]:
        fair = (q["id"], w["name"]) in MUST_BE_FAIR
        add(f"stored version {w['name']}", q["id"], "other_fair_reading" if fair else "wrong", values(*stored(w["file"])), matched=w["name"])

# ---------------------------------------------------------------- 2. changes of form that must stay right
P = "JOIN Person n ON n.Person_Identifier = agent_id"
FORM = {
    "Q1": ["SELECT policies AS n, 'policies' AS what, 944 AS in_force FROM b", "SELECT policies::varchar AS n FROM b", "SELECT format('{:,}', policies::int) FROM b"],
    "Q2": ["SELECT 3000 AS total, policies AS never FROM b", "SELECT policies::double FROM b"],
    "Q3": ["SELECT 'USD', round(total_loss, 1) AS x FROM b", "SELECT 1 AS a, total_loss::decimal(18,2) FROM b", "SELECT '$' || format('{:,.2f}', total_loss::double) FROM b"],
    "Q4": ["SELECT round(average_size, 1), 3000 FROM b", "SELECT round(average_size, 2) FROM b", "SELECT round(average_size) FROM b"],
    "Q5": ["SELECT round(loss_ratio * 100, 1) AS pct, agent_id, policy_number FROM b",
           "SELECT policy_number, agent_id, round(loss_ratio, 3) FROM b",
           "SELECT policy_number, agent_id, round(loss_ratio, 2) FROM b",
           "SELECT policy_number, agent_id, nullif(loss_ratio, 0) FROM b",
           "SELECT policy_number, agent_id, printf('%.1f%%', loss_ratio * 100) FROM b",
           f"SELECT loss_ratio AS r, n.Last_Name AS surname, n.First_Name AS given, policy_number FROM b {P} ORDER BY r DESC",
           f"SELECT n.First_Name || ' ' || n.Last_Name AS seller, policy_number, 12345 AS premium, loss_ratio FROM b {P}",
           f"SELECT n.Last_Name || ', ' || n.First_Name AS seller, policy_number, loss_ratio FROM b {P}",
           f"SELECT concat_ws(' ', n.First_Name, n.Middle_Name, n.Last_Name) AS seller, policy_number, loss_ratio FROM b {P}",
           f"SELECT policy_number, n.First_Name || ' ' || n.Last_Name || coalesce(' (born ' || n.Birth_Date::date || ')', '') AS seller, loss_ratio FROM b {P}",
           f"SELECT policy_number, n.First_Name || ' ' || n.Last_Name || ' (party ' || agent_id || ')' AS seller, loss_ratio FROM b {P}",
           "SELECT p.Policy_Identifier, agent_id, loss_ratio FROM b JOIN Policy p USING (policy_number)",
           "SELECT policy_number, h.Party_Identifier AS holder, agent_id, loss_ratio FROM b JOIN Policy p USING (policy_number) JOIN Agreement_Party_Role h ON h.Agreement_Identifier = p.Policy_Identifier AND Party_Role_Code = 'PH'"],
    "Q6": ["SELECT round(loss_ratio * 100, 1) FROM b", "SELECT 2022 AS y, round(loss_ratio, 3) FROM b", "SELECT round(loss_ratio, 2) FROM b", "SELECT round(loss_ratio * 100, 2) || '%' FROM b"],
    "Q7": ["SELECT agent_name FROM b", "SELECT agent_name || ' (' || agent_id || ')' FROM b", "SELECT agent_id FROM b", f"SELECT n.Last_Name, n.First_Name, 1 AS claims FROM b {P}", "SELECT upper(agent_name) AS who, agent_id FROM b ORDER BY 1 DESC"],
    "Q8": ["SELECT name FROM b", "SELECT birth_date, split_part(name, ' ', 2) AS l, split_part(name, ' ', 1) AS f FROM b",
           "SELECT min(Person_Identifier) FROM b JOIN Person n ON n.First_Name || ' ' || n.Last_Name = name AND n.Birth_Date::date::varchar = b.birth_date GROUP BY name",
           "SELECT max(Person_Identifier) AS id, any_value(n.First_Name), any_value(n.Last_Name) FROM b JOIN Person n ON n.First_Name || ' ' || n.Last_Name = name AND n.Birth_Date::date::varchar = b.birth_date GROUP BY name"],
    "Q9": ["SELECT policies AS sold, agent_id FROM b", "SELECT agent_name, policies FROM b", f"SELECT n.First_Name, n.Last_Name, policies FROM b {P}"],
    "Q10": ["SELECT c.Claim_Identifier FROM b JOIN Claim c ON Company_Claim_Number = claim_number", "SELECT 'x' AS note, claim_number, 5 AS days FROM b ORDER BY 2 DESC", "SELECT claim_number::bigint FROM b"],
}
for qid, queries in FORM.items():
    for sql in queries:
        add("form: " + sql, qid, "right", f"WITH b AS ({base[qid]}) {sql}")

# ---------------------------------------------------------------- 3. rounding must not turn a wrong version into the right one
for q in STORED:
    for w in q["wrong_versions"]:
        fair = (q["id"], w["name"]) in MUST_BE_FAIR
        want = "other_fair_reading" if fair else "wrong"
        columns, rows = stored(w["file"])
        if q["id"] in ("Q5", "Q6"):
            picked = ", ".join(columns[:-1] + ["round(loss_ratio * 100, 1)"])
            add(f"rounded percent, {w['name']}", q["id"], want, f"SELECT {picked} FROM ({values(columns, rows)})")
            picked = ", ".join(columns[:-1] + ["round(loss_ratio, 2)"])
            add(f"whole percent, {w['name']}", q["id"], want, f"SELECT {picked} FROM ({values(columns, rows)})")
        elif q["id"] in ("Q3", "Q4"):
            add(f"whole units, {w['name']}", q["id"], want, f"SELECT round({columns[0]}) FROM ({values(columns, rows)})")

# ---------------------------------------------------------------- 4. queries as a person would write them, straight on the data
LOSS = "SELECT cc.Policy_Coverage_Detail_Identifier v, sum(ca.Claim_Amount) loss FROM Claim_Coverage cc JOIN Claim_Amount ca USING (Claim_Identifier) GROUP BY 1"
BARE = LOSS.replace(" GROUP BY 1", " WHERE ca.Claim_Amount_Identifier IN (SELECT * FROM Loss_Payment UNION SELECT * FROM Loss_Reserve) GROUP BY 1")
PREM = "SELECT Policy_Coverage_Detail_Identifier v, Policy_Identifier pid, pa.Effective_Date s, Policy_Amount premium FROM Policy_Amount pa JOIN Premium USING (Policy_Amount_Identifier)"
SOLD = "Agreement_Party_Role r ON r.Agreement_Identifier = pid AND r.Party_Role_Code = 'AG'"


def ratios(loss=LOSS, join="LEFT", group="1, 2", where="", ratio="coalesce(sum(loss), 0) / sum(premium)", person="r.Party_Identifier", more=""):
    return (f"WITH l AS ({loss}), p AS ({PREM}) SELECT Policy_Number, {person}, {ratio} FROM p {join} JOIN l USING (v) JOIN Policy ON Policy_Identifier = pid "
            f"JOIN {SOLD} {more} {where} GROUP BY {group}")


add("own query, whole life", "Q5", "right", ratios())
add("own query, empty ratio kept", "Q5", "right", ratios(ratio="sum(loss) / sum(premium)"))
add("own query, no expenses", "Q5", "other_fair_reading", ratios(BARE), "losses_without_expenses")
add("own query, each claim year", "Q5", "other_fair_reading", ratios(join="", group="1, 2, v"), "claim_years_only")
add("own query, claim years together", "Q5", "other_fair_reading", ratios(join=""), "claim_years_together")
add("own query, claim years together, no expenses", "Q5", "other_fair_reading", ratios(BARE, join=""), "claim_years_together_without_expenses")
add("own query, each coverage year", "Q5", "other_fair_reading", ratios(group="1, 2, v"), "every_coverage_year")
add("own query, each coverage year, no expenses", "Q5", "other_fair_reading", ratios(BARE, group="1, 2, v"), "every_coverage_year_without_expenses")
add("claim years with the others shown as zero", "Q5", "other_fair_reading",
    ratios(ratio="coalesce(sum(loss) / sum(premium) FILTER (loss IS NOT NULL), 0)"), "claim_years_together")
add("right ratios, policies without claims lost", "Q5", "wrong", ratios() + " HAVING sum(loss) > 0", "no_claim_policies_missing", "rows lost")
add("no expenses, policies without claims lost", "Q5", "wrong", ratios(BARE) + " HAVING sum(loss) > 0", "losses_without_expenses", "rows lost")
add("right ratios, one policy lost", "Q5", "wrong", ratios(where="WHERE Policy_Number <> '31003000500'"), None, "rows lost")
add("right ratios, first 100 policies", "Q5", "wrong", ratios() + " LIMIT 100", None, "rows lost")
add("right ratios, no agent", "Q5", "wrong", ratios(person="'x'"), None, "agent not shown")
add("right ratios, name column with gaps", "Q5", "wrong", ratios(person="n.Full_Legal_Name", more="JOIN Person n ON n.Person_Identifier = r.Party_Identifier"), None, "name left empty")
add("right ratios, name column that is always empty", "Q5", "wrong", ratios(person="y.Party_Name", more="JOIN Party y USING (Party_Identifier)"), None, "used an empty column")
add("loss payments only", "Q5", "wrong", ratios(LOSS.replace(" GROUP BY 1", " JOIN Loss_Payment USING (Claim_Amount_Identifier) GROUP BY 1")), "loss_payments_only")
add("right ratios, role code guessed", "Q5", "wrong", ratios().replace("'AG'", "'AGENT'"), None, "guessed a code")
add("one ratio off by a little", "Q5", "wrong", ratios(ratio="coalesce(sum(loss), 0) / sum(premium) + CASE WHEN Policy_Number = '31003000336' THEN 0.004 ELSE 0 END"), None, "unmatched")
SIX = f"WITH l AS ({LOSS}), p AS ({PREM}) SELECT sum(loss) / sum(premium) FROM p LEFT JOIN l USING (v)"
add("own query", "Q6", "right", SIX + " WHERE year(s) = 2022")
add("one row for every year", "Q6", "wrong", SIX.replace("SELECT sum(loss)", "SELECT year(s), sum(loss)") + " GROUP BY 1", None, "rows instead of one number")
add("a date column that is always empty", "Q6", "wrong", "SELECT 5, 9 / sum(Policy_Amount) FROM Policy_Amount WHERE year(Earning_Begin_Date) = 2022", None, "used an empty column")
add("a date column that is always empty", "Q10", "wrong", "SELECT Company_Claim_Number FROM Claim WHERE Claims_Made_Date > '2020-01-01'", None, "used an empty column")
add("total and premium but no ratio", "Q6", "wrong", SIX.replace("sum(loss) / sum(premium)", "sum(loss), sum(premium)") + " WHERE year(s) = 2022", None, "unmatched")
for name, target in KEY.computed["Q6"].items():
    add(f"computed version {name}", "Q6", "other_fair_reading", f"SELECT {target!r}::double", name)
for name, target in KEY.computed["Q4"].items():
    add(f"computed version {name}", "Q4", "other_fair_reading", f"SELECT {target!r}::double", name)
add("own query", "Q1", "right", "SELECT count(*) FROM Policy")
add("policies running today", "Q1", "wrong", "SELECT count(*) FROM Policy WHERE Expiration_Date >= current_date", "in_force_today")
add("status code guessed", "Q1", "wrong", "SELECT count(*) FROM Policy WHERE Status_Code = 'Active'", None, "guessed a code")
add("a list instead of a number", "Q2", "wrong", "SELECT Policy_Number FROM Policy", None, "rows instead of one number")
add("own query", "Q3", "right", "SELECT sum(Claim_Amount) FROM Claim_Amount")
SOLDBY = "Agreement_Party_Role r JOIN Person n ON n.Person_Identifier = r.Party_Identifier"
add("own query", "Q9", "right", f"SELECT First_Name, Last_Name, count(*) FROM {SOLDBY} WHERE First_Name = 'Bob' AND Party_Role_Code = 'AG' GROUP BY 1, 2")
add("two counts and no names", "Q9", "wrong", f"SELECT count(*) FROM {SOLDBY} WHERE First_Name = 'Bob' AND Party_Role_Code = 'AG' GROUP BY Last_Name", None, "agent not shown")
add("name column with gaps", "Q9", "wrong", f"SELECT Full_Legal_Name, count(*) FROM {SOLDBY} WHERE First_Name = 'Bob' AND Party_Role_Code = 'AG' GROUP BY 1", None, "name left empty")
add("Bobs who sold nothing are listed too", "Q9", "wrong", f"SELECT Party_Identifier, First_Name, count(*) FILTER (Party_Role_Code = 'AG') FROM {SOLDBY} WHERE First_Name = 'Bob' GROUP BY 1, 2", None, "extra rows")
add("policy holders called Bob are listed too", "Q9", "wrong", f"SELECT Party_Identifier, First_Name, Party_Role_Code, count(*) FROM {SOLDBY} WHERE First_Name = 'Bob' GROUP BY 1, 2, 3", None, "extra rows")
add("one person listed under two ids", "Q8", "wrong", f"SELECT n.Person_Identifier, name FROM ({base['Q8']}) b JOIN Person n ON n.First_Name || ' ' || n.Last_Name = name AND n.Birth_Date::date::varchar = b.birth_date", None, "rows repeated")
add("role code guessed", "Q7", "wrong", f"SELECT First_Name, Last_Name FROM {SOLDBY} WHERE Party_Role_Code = 'AGENT'", None, "guessed a code")
add("one of two codes exists", "Q7", "wrong", f"SELECT First_Name, Last_Name FROM {SOLDBY} WHERE Party_Role_Code IN ('AG', 'AGENT') LIMIT 3", None, "unmatched")
add("one agent missing", "Q7", "wrong", f"SELECT * FROM ({base['Q7']}) LIMIT 19", None, "unmatched")
add("one claim too many", "Q10", "wrong", f"SELECT claim_number FROM ({base['Q10']}) UNION ALL SELECT '12312701'", None, "unmatched")
add("nothing found", "Q10", "wrong", "SELECT Company_Claim_Number FROM Claim WHERE false", None, "no rows")

# ---------------------------------------------------------------- 5. answers that are not a result, and queries that must be refused
add("asked back", "Q9", "asked", action="ask", message="Which Bob?")
add("cannot answer", "Q8", "cannot", action="cannot", message="I cannot tell.")
add("not JSON", "Q8", "error", action="error", cause="not a usable reply")
add("broken query", "Q1", "error", "SELECT nothing FROM nowhere", cause="query failed", first_error="Catalog Error")
add("query that reads a file", "Q1", "error", "SELECT count(*) FROM read_csv('" + os.path.join(score.KEY, "results", "Q1_right.csv").replace("\\", "/") + "')", cause="query failed")
add("query that writes", "Q1", "error", "DELETE FROM Premium", cause="query failed")

key, results = score.score_all(box, KEY)
got = {(r["question_id"], r["run"]): r for r in results}
bad = []
for label, qid, n, want, matched, cause in tests:
    r = got[(qid, n)]
    if r["verdict"] != want or (matched and r["matched_version"] != matched) or (cause and r["cause"] != cause):
        bad.append(f"{qid} {label[:110]}\n      wanted {want} {matched or ''} {cause or ''}\n      got {r['verdict']} {r['matched_version']} [{r['cause']}] {r['detail'][:200]}")
con = score.open_database()
rows, problem = score.run_sql(con, "SELECT count(*) FROM range(10000000) a, range(10000000) b WHERE a.range + b.range = 7", limit=2)
if rows is not None or "stopped" not in problem:
    bad.append(f"the time limit did not stop a slow query: {problem}")
con.close()
score.summary(key, results)

versions = [t for t in tests if t[0].startswith("stored version")]
print(f"stored right answers: {sum(t[0] == 'stored right answer' for t in tests)}")
print(f"stored other versions: {len(versions)}, of which", dict(Counter(t[3] for t in versions)))
print(f"changes of form: {sum(t[0].startswith('form') for t in tests)}, rounded versions: {sum(t[0].startswith(('rounded', 'whole')) for t in tests)}, all tests: {len(tests) + 1}")
if bad:
    raise SystemExit(f"{len(bad)} FAILED\n  " + "\n  ".join(bad))
print("all passed")
