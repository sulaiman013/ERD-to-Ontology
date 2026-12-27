"""Checks the three floors in Databricks against the CSV files, the answer key and the layer of Part 3.

    python test_star.py

It only reads. Every check prints ok or WRONG, and one WRONG makes the whole run fail.
"""
import csv
import re
import sys
import zlib
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PILOT = HERE.parent.parent
sys.path[:0] = [str(HERE.parent), str(PILOT / "part-3" / "layer")]
import dbx
import engine

wrong = []


def check(what, found, expected):
    good = found == expected
    print(f"{'ok   ' if good else 'WRONG'} {what}" + ("" if good else f"\n      found    {str(found)[:300]}\n      expected {str(expected)[:300]}"))
    if not good:
        wrong.append(what)


def numbers(statement):
    """The first row of a query, as whole numbers."""
    return {name: int(value) for name, value in dbx.sql(statement)[0].items()}


def money(value):
    return Decimal(str(value or 0)).quantize(Decimal("0.01"))


def key_answer(question):
    with open(PILOT / "answer_key" / "results" / f"{question}_right.csv", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


# 1. Raw is the files, letter for letter. The same checksum of every row is made here and there.
files, parts = {}, []
for path in sorted((PILOT / "data" / "csv").glob("*.csv")):
    with open(path, encoding="utf-8", newline="") as file:
        head, *rows = csv.reader(file)
    files[path.stem] = [len(rows), sum(zlib.crc32("|".join(row).encode()) for row in rows)]
    text = ", ".join(f"COALESCE({column}, '')" for column in head)
    parts.append(f"SELECT '{path.stem}' AS t, COUNT(*) AS n, SUM(CRC32(CONCAT_WS('|', {text}))) AS c FROM acme_raw.{path.stem}")
found = {row["t"]: [int(row["n"]), int(row["c"])] for row in dbx.sql(" UNION ALL ".join(parts))}
check(f"raw: {len(files)} tables, {sum(n for n, _ in files.values()):,} rows, every row the same as in the files", found, files)

# 2. Row counts, and where every raw row went.
expected = {"acme_clean": dict(location=22, property=3000, person=2403, policy=3000, policy_role=6000,
                               coverage_year=8103, catastrophe=4, claim=2397, claim_amount=9222),
            "acme_star": dict(dim_date=4018, dim_policy=3000, dim_policy_holder=2349, dim_agent=60, dim_location=22,
                              dim_catastrophe=5, dim_amount_type=4, fact_coverage_year=8103, fact_claim=2397,
                              fact_claim_amount=9222)}
for schema, tables in expected.items():
    rows = dbx.sql(" UNION ALL ".join(f"SELECT '{t}' AS t, COUNT(*) AS n FROM {schema}.{t}" for t in tables))
    check(f"{schema}: row counts of {len(tables)} tables", {r["t"]: int(r["n"]) for r in rows}, tables)

lost = numbers("""
SELECT (SELECT COUNT(*) FROM acme_raw.Policy_Amount) - (SELECT COUNT(premium) + COUNT(coverage_limit) FROM acme_clean.coverage_year) AS policy_amounts,
       (SELECT COUNT(*) FROM acme_raw.Premium) - (SELECT COUNT(premium) FROM acme_clean.coverage_year) AS premiums,
       (SELECT COUNT(*) FROM acme_raw.Party p LEFT ANTI JOIN acme_clean.person c ON c.source_person_number = p.Party_Identifier) AS parties,
       (SELECT COUNT(*) FROM acme_raw.Agreement a LEFT ANTI JOIN acme_clean.policy c ON c.policy_id = a.Agreement_Identifier) AS agreements,
       (SELECT COUNT(*) FROM acme_raw.Occurrence) - (SELECT COUNT(event_date) FROM acme_clean.claim) AS events,
       (SELECT COUNT(*) FROM acme_raw.Claim_Coverage) - (SELECT COUNT(coverage_year_id) FROM acme_clean.claim) AS claim_links,
       (SELECT COUNT(*) FROM acme_raw.Location_Address) - (SELECT COUNT(street_address) FROM acme_clean.location) AS addresses,
       (SELECT COUNT(*) FROM acme_raw.Physical_Location) - (SELECT COUNT(latitude) FROM acme_clean.location) AS map_points,
       (SELECT COUNT(*) FROM acme_clean.claim_amount WHERE amount_type IS NULL OR amount IS NULL) AS amounts_without_kind,
       (SELECT COUNT(*) FROM acme_clean.location WHERE city IS NULL OR state IS NULL) AS places_without_city,
       (SELECT COUNT(*) FROM acme_raw.Party_Role r LEFT ANTI JOIN acme_raw.Agreement_Party_Role l ON l.Party_Role_Code = r.Party_Role_Code) - 1 AS unused_roles_besides_underwriter
""")
check("clean: no raw row lost", lost, dict.fromkeys(lost, 0))

folded = numbers("""
SELECT (SELECT COUNT(*) FROM acme_raw.Agreement a JOIN acme_raw.Policy p ON p.Policy_Identifier = a.Agreement_Identifier
        WHERE a.Agreement_Name <> CONCAT('Policy ', p.Policy_Number) OR a.Agreement_Original_Inception_Date <> p.Effective_Date) AS agreement_differs,
       (SELECT COUNT(*) FROM acme_raw.Person WHERE Full_Legal_Name <> CONCAT(First_Name, ' ', Last_Name)) AS legal_name_differs,
       (SELECT COUNT(*) FROM acme_raw.Occurrence WHERE NOT (Occurrence_Begin_Date <=> Occurrence_End_Date)) AS event_longer_than_a_day,
       (SELECT COUNT(*) FROM acme_raw.Policy_Amount a LEFT JOIN acme_raw.Premium p ON p.Policy_Amount_Identifier = a.Policy_Amount_Identifier
        WHERE (a.Amount_Type_Code <=> 'Year') <> (p.Policy_Amount_Identifier IS NOT NULL)) AS premium_marks_differ,
       (SELECT COUNT(*) FROM acme_clean.claim_amount a JOIN acme_clean.claim c ON c.claim_id = a.claim_id
        WHERE a.recorded_date <> c.opened_date) AS amount_date_differs
""")
check("clean: what was folded away said nothing new", folded, dict.fromkeys(folded, 0))

pairs = dbx.sql("""SELECT person_number, ARRAY_JOIN(SORT_ARRAY(COLLECT_LIST(source_person_number)), ' ') AS both
                   FROM acme_clean.person GROUP BY person_number HAVING COUNT(*) > 1 ORDER BY person_number""")
check("clean: the 4 double persons are linked, both numbers kept", [p["both"] for p in pairs],
      ["1003 2003", "1012 2004", "1021 2001", "1049 2002"])

# 3. Keys, read from the SQL file: unique, complete, no orphans, and known to Databricks.
text = (HERE / "3_star.sql").read_text(encoding="utf-8")
primary, foreign = {}, []
for table, body in re.findall(r"CREATE OR REPLACE TABLE acme_star\.(\w+) \((.*?)\);\n", text, flags=re.S):
    primary[table] = re.search(r"PRIMARY KEY \((\w+)\)", body)[1]
    foreign += [(table, *pair) for pair in re.findall(r"FOREIGN KEY \((\w+)\) REFERENCES acme_star\.(\w+)", body)]
bad = numbers("SELECT " + ", ".join(
    [f"(SELECT COUNT(*) - COUNT(DISTINCT {key}) FROM acme_star.{t}) AS {t}" for t, key in primary.items()]))
check(f"star: {len(primary)} primary keys unique and filled", bad, dict.fromkeys(bad, 0))
bad = numbers("SELECT " + ", ".join(
    f"(SELECT COUNT(*) FROM acme_star.{t} AS f LEFT ANTI JOIN acme_star.{to} AS d ON d.{primary[to]} = f.{column} "
    f"WHERE f.{column} IS NOT NULL) AS {t}_{column}" for t, column, to in foreign))
check(f"star: {len(foreign)} foreign keys without orphans", bad, dict.fromkeys(bad, 0))
kinds = Counter(r["constraint_type"] for r in dbx.sql(
    "SELECT constraint_type FROM information_schema.table_constraints WHERE table_schema = 'acme_star'"))
check("star: Databricks knows the keys", dict(kinds), {"PRIMARY KEY": len(primary), "FOREIGN KEY": len(foreign)})

other = numbers("""
SELECT (SELECT COUNT(*) FROM acme_star.fact_claim WHERE closed_date IS NULL) - 182 AS open_claims_besides_182,
       (SELECT COUNT(*) FROM acme_star.fact_claim WHERE event_date IS NULL OR opened_date IS NULL) AS claims_without_a_day,
       (SELECT COUNT(*) FROM acme_star.fact_coverage_year WHERE premium IS NULL OR coverage_limit IS NULL) AS years_without_money,
       (SELECT COUNT(*) - COUNT(DISTINCT policy_key, coverage_start_date) FROM acme_star.fact_coverage_year) AS policy_and_start_day_not_unique,
       (SELECT COUNT(*) FROM acme_star.fact_claim c LEFT ANTI JOIN acme_star.fact_coverage_year y
        ON y.policy_key = c.policy_key AND y.coverage_start_date = c.coverage_start_date AND y.policy_holder_key = c.policy_holder_key
        AND y.agent_key = c.agent_key AND y.location_key = c.location_key) AS claims_with_other_keys_than_their_year,
       (SELECT COUNT(*) FROM acme_star.fact_claim_amount a LEFT ANTI JOIN acme_star.fact_claim c
        ON c.claim_key = a.claim_key AND c.policy_key = a.policy_key AND c.coverage_start_date = a.coverage_start_date
        AND c.policy_holder_key = a.policy_holder_key AND c.agent_key = a.agent_key AND c.location_key = a.location_key
        AND c.catastrophe_key = a.catastrophe_key) AS amounts_with_other_keys_than_their_claim,
       (SELECT COUNT(*) - COUNT(DISTINCT full_name) FROM acme_star.dim_policy_holder) AS holders_sharing_a_name,
       (SELECT COUNT(*) - COUNT(DISTINCT full_name) FROM acme_star.dim_agent) AS agents_sharing_a_name
""")
check("star: the three facts carry the same keys", other, dict.fromkeys(other, 0))
notes = numbers("""
SELECT (SELECT COUNT(*) FROM information_schema.tables WHERE table_schema LIKE 'acme%' AND comment <> '') AS on_tables,
       (SELECT COUNT(*) FROM information_schema.columns WHERE table_schema LIKE 'acme%' AND comment <> '') AS on_columns,
       (SELECT COUNT(*) FROM information_schema.schemata WHERE schema_name LIKE 'acme%' AND comment <> '') AS on_schemas
""")
check("no descriptions yet, on any floor", notes, dict.fromkeys(notes, 0))

# 4. Every total, cell by cell: year, state, agent and catastrophe together, on every floor.
MEASURES = ["premium", "coverage_limit", "claims", "open_claims", "claims_outside",
            "loss_payments", "loss_reserves", "expense_payments", "expense_reserves"]
AMOUNTS = """SUM(CASE WHEN {kind} = 'Loss payment' THEN {amount} END) AS loss_payments,
             SUM(CASE WHEN {kind} = 'Loss reserve' THEN {amount} END) AS loss_reserves,
             SUM(CASE WHEN {kind} = 'Expense payment' THEN {amount} END) AS expense_payments,
             SUM(CASE WHEN {kind} = 'Expense reserve' THEN {amount} END) AS expense_reserves"""
FLOORS = {
    "raw": ["""
SELECT LEFT(c.Effective_Date, 4) AS year, g.State_Code AS state, s.person AS agent, '' AS catastrophe,
       SUM(CASE WHEN a.Policy_Amount_Identifier IN (SELECT Policy_Amount_Identifier FROM acme_raw.Premium) THEN CAST(a.Policy_Amount AS DECIMAL(15,2)) END) AS premium,
       SUM(CASE WHEN a.Policy_Amount_Identifier NOT IN (SELECT Policy_Amount_Identifier FROM acme_raw.Premium) THEN CAST(a.Policy_Amount AS DECIMAL(15,2)) END) AS coverage_limit
FROM acme_raw.Policy_Amount a
JOIN acme_raw.Policy_Coverage_Detail c ON c.Policy_Coverage_Detail_Identifier = a.Policy_Coverage_Detail_Identifier
JOIN acme_raw.Insurable_Object o ON o.Insurable_Object_Identifier = c.Insurable_Object_Identifier
JOIN acme_raw.Geographic_Location g ON g.Geographic_Location_Identifier = o.Geographic_Location_Identifier
JOIN sellers s ON s.policy = c.Policy_Identifier GROUP BY ALL""", """
SELECT LEFT(c.Effective_Date, 4) AS year, g.State_Code AS state, s.person AS agent, COALESCE(k.Catastrophe_Name, 'No catastrophe') AS catastrophe,
       COUNT(*) AS claims, COUNT(*) - COUNT(q.Claim_Close_Date) AS open_claims,
       COUNT_IF(e.Occurrence_Begin_Date < c.Effective_Date OR e.Occurrence_Begin_Date > c.Expiration_Date) AS claims_outside,
       SUM(m.lp) AS loss_payments, SUM(m.lr) AS loss_reserves, SUM(m.ep) AS expense_payments, SUM(m.er) AS expense_reserves
FROM acme_raw.Claim q
JOIN acme_raw.Claim_Coverage l ON l.Claim_Identifier = q.Claim_Identifier
JOIN acme_raw.Policy_Coverage_Detail c ON c.Policy_Coverage_Detail_Identifier = l.Policy_Coverage_Detail_Identifier
JOIN acme_raw.Insurable_Object o ON o.Insurable_Object_Identifier = c.Insurable_Object_Identifier
JOIN acme_raw.Geographic_Location g ON g.Geographic_Location_Identifier = o.Geographic_Location_Identifier
JOIN sellers s ON s.policy = c.Policy_Identifier
JOIN acme_raw.Occurrence e ON e.Occurrence_Identifier = q.Occurrence_Identifier
LEFT JOIN acme_raw.Catastrophe k ON k.Catastrophe_Identifier = q.Catastrophe_Identifier
LEFT JOIN (SELECT a.Claim_Identifier AS id,
             SUM(IF(lp.Claim_Amount_Identifier IS NULL, 0, CAST(a.Claim_Amount AS DECIMAL(15,2)))) AS lp, SUM(IF(lr.Claim_Amount_Identifier IS NULL, 0, CAST(a.Claim_Amount AS DECIMAL(15,2)))) AS lr,
             SUM(IF(ep.Claim_Amount_Identifier IS NULL, 0, CAST(a.Claim_Amount AS DECIMAL(15,2)))) AS ep, SUM(IF(er.Claim_Amount_Identifier IS NULL, 0, CAST(a.Claim_Amount AS DECIMAL(15,2)))) AS er
           FROM acme_raw.Claim_Amount a
           LEFT JOIN acme_raw.Loss_Payment lp ON lp.Claim_Amount_Identifier = a.Claim_Amount_Identifier
           LEFT JOIN acme_raw.Loss_Reserve lr ON lr.Claim_Amount_Identifier = a.Claim_Amount_Identifier
           LEFT JOIN acme_raw.Expense_Payment ep ON ep.Claim_Amount_Identifier = a.Claim_Amount_Identifier
           LEFT JOIN acme_raw.Expense_Reserve er ON er.Claim_Amount_Identifier = a.Claim_Amount_Identifier
           GROUP BY a.Claim_Identifier) m ON m.id = q.Claim_Identifier GROUP BY ALL"""],
    "clean": ["""
SELECT YEAR(y.start_date) AS year, g.state_code AS state, s.person AS agent, '' AS catastrophe,
       SUM(y.premium) AS premium, SUM(y.coverage_limit) AS coverage_limit
FROM acme_clean.coverage_year y JOIN acme_clean.property o USING (property_id) JOIN acme_clean.location g ON g.location_id = o.location_id
JOIN sellers s ON s.policy = y.policy_id GROUP BY ALL""", """
SELECT YEAR(y.start_date) AS year, g.state_code AS state, s.person AS agent, COALESCE(k.catastrophe, 'No catastrophe') AS catastrophe,
       COUNT(DISTINCT q.claim_id) AS claims, COUNT(DISTINCT IF(q.closed_date IS NULL, q.claim_id, NULL)) AS open_claims,
       COUNT(DISTINCT IF(q.event_date < y.start_date OR q.event_date > y.end_date, q.claim_id, NULL)) AS claims_outside,
""" + AMOUNTS.format(kind="a.amount_type", amount="a.amount") + """
FROM acme_clean.claim q JOIN acme_clean.coverage_year y USING (coverage_year_id)
JOIN acme_clean.property o ON o.property_id = y.property_id JOIN acme_clean.location g ON g.location_id = o.location_id
JOIN sellers s ON s.policy = y.policy_id
LEFT JOIN acme_clean.catastrophe k ON k.catastrophe_id = q.catastrophe_id
LEFT JOIN acme_clean.claim_amount a ON a.claim_id = q.claim_id GROUP BY ALL"""],
    "star": ["""
SELECT d.year, g.state_code AS state, a.person_number AS agent, '' AS catastrophe, SUM(f.premium) AS premium, SUM(f.coverage_limit) AS coverage_limit
FROM acme_star.fact_coverage_year f JOIN acme_star.dim_date d ON d.calendar_date = f.coverage_start_date
JOIN acme_star.dim_location g USING (location_key) JOIN acme_star.dim_agent a USING (agent_key) GROUP BY ALL""", """
SELECT d.year, g.state_code AS state, a.person_number AS agent, k.catastrophe, COUNT(*) AS claims,
       COUNT_IF(f.claim_status = 'Open') AS open_claims, COUNT_IF(f.is_outside_coverage_dates) AS claims_outside
FROM acme_star.fact_claim f JOIN acme_star.dim_date d ON d.calendar_date = f.coverage_start_date
JOIN acme_star.dim_location g USING (location_key) JOIN acme_star.dim_agent a USING (agent_key)
JOIN acme_star.dim_catastrophe k USING (catastrophe_key) GROUP BY ALL""", """
SELECT d.year, g.state_code AS state, a.person_number AS agent, k.catastrophe,
""" + AMOUNTS.format(kind="t.amount_type", amount="f.amount") + """
FROM acme_star.fact_claim_amount f JOIN acme_star.dim_date d ON d.calendar_date = f.coverage_start_date
JOIN acme_star.dim_location g USING (location_key) JOIN acme_star.dim_agent a USING (agent_key)
JOIN acme_star.dim_catastrophe k USING (catastrophe_key) JOIN acme_star.dim_amount_type t USING (amount_type_key) GROUP BY ALL"""],
}
SELLERS = {
    "raw": """WITH sellers AS (SELECT r.Agreement_Identifier AS policy, MIN(CAST(same.Person_Identifier AS BIGINT)) AS person
FROM acme_raw.Agreement_Party_Role r JOIN acme_raw.Person p ON p.Person_Identifier = r.Party_Identifier
JOIN acme_raw.Person same ON same.First_Name = p.First_Name AND same.Last_Name = p.Last_Name AND same.Birth_Date <=> p.Birth_Date
WHERE r.Party_Role_Code = 'AG' GROUP BY r.Agreement_Identifier)""",
    "clean": """WITH sellers AS (SELECT r.policy_id AS policy, p.person_number AS person
FROM acme_clean.policy_role r JOIN acme_clean.person p USING (source_person_number) WHERE r.role = 'Agent')""", "star": ""}


def grid(rows):
    """{(measure, year, state, agent, catastrophe): value}, without the zeros."""
    cells = defaultdict(Decimal)
    for row in rows:
        for measure in MEASURES:
            if money(row.get(measure)):
                cells[measure, int(row["year"]), row["state"], int(row["agent"]), row["catastrophe"]] += money(row[measure])
    return dict(cells)


NAMES = {"total_premium": "premium", "total_coverage_limit": "coverage_limit", "claim_count": "claims",
         "open_claim_count": "open_claims", "claims_outside_coverage_dates": "claims_outside", "state_code": "state",
         "agent_person_id": "agent"}


def layer(metrics, group_by):
    answer = engine.answer({"metrics": metrics, "group_by": group_by})
    return [dict(zip([NAMES.get(c, c) for c in answer["columns"]], row)) for row in answer["rows"]]


BY = ["year", "state_code", "agent_person_id"]
CLAIM_NUMBERS = ["claim_count", "open_claim_count", "claims_outside_coverage_dates",
                 "loss_payments", "loss_reserves", "expense_payments", "expense_reserves"]
right = grid([{**row, "catastrophe": ""} for row in layer(["total_premium", "total_coverage_limit"], BY)]
             + layer(CLAIM_NUMBERS, BY + ["catastrophe"]))
# First show that the comparison itself notices one cent.
spoiled = dict(right)
spoiled[next(iter(spoiled))] += Decimal("0.01")
check("the comparison notices a difference of one cent", spoiled != right, True)

SPLITS = {"in total": [], "per year": [1], "per state": [2], "per agent": [3], "per catastrophe": [4]}


def roll(cells, places):
    sums = defaultdict(Decimal)
    for cell, value in cells.items():
        sums[(cell[0], *[cell[p] for p in places])] += value
    return dict(sums)


for floor, queries in FLOORS.items():
    cells = grid(row for q in queries for row in dbx.sql(SELLERS[floor] + q))
    for split, places in SPLITS.items():
        mine, theirs = roll(cells, places), roll(right, places)
        check(f"{floor}: 9 totals {split} equal the layer of Part 3 ({len(theirs)} numbers)",
              {k: (mine.get(k), theirs.get(k)) for k in mine.keys() | theirs.keys() if mine.get(k) != theirs.get(k)}, {})
    check(f"{floor}: all {len(right):,} cells of year x state x agent x catastrophe equal", cells == right, True)
    if floor == "star":
        print("      " + ", ".join(f"{m} {roll(cells, [])[(m,)]:,.2f}" for m in MEASURES))

# 5. Policy by policy, with the right people and the right place.
star = {r["policy_number"]: r for r in dbx.sql("""
SELECT p.policy_number, y.policy_holder_key AS holder, y.agent_key AS agent, y.location_key, y.years, y.premium, y.coverage_limit,
       p.number_of_coverage_years, p.policy_start_date, p.policy_end_date, COALESCE(c.claims, 0) AS claims, COALESCE(m.loss, 0) AS loss
FROM acme_star.dim_policy p
JOIN (SELECT policy_key, policy_holder_key, agent_key, location_key, COUNT(*) AS years, SUM(premium) AS premium, SUM(coverage_limit) AS coverage_limit
      FROM acme_star.fact_coverage_year GROUP BY ALL) y USING (policy_key)
LEFT JOIN (SELECT policy_key, COUNT(*) AS claims FROM acme_star.fact_claim GROUP BY ALL) c USING (policy_key)
LEFT JOIN (SELECT policy_key, SUM(amount) AS loss FROM acme_star.fact_claim_amount GROUP BY ALL) m USING (policy_key)""")}
theirs = engine.answer({"metrics": ["total_premium", "total_coverage_limit", "claim_count", "total_loss"],
                        "group_by": ["policy_number", "policy_holder_person_id", "agent_person_id", "policy_start_date",
                                     "policy_end_date", "number_of_coverage_years"]})
theirs = {row[0]: dict(zip(theirs["columns"], row)) for row in theirs["rows"]}
same = lambda s, t: (int(s["holder"]), int(s["agent"]), s["policy_start_date"], s["policy_end_date"], int(s["years"]),
                     int(s["number_of_coverage_years"]), money(s["premium"]), money(s["coverage_limit"]), int(s["claims"]), money(s["loss"])) \
    == (t["policy_holder_person_id"], t["agent_person_id"], str(t["policy_start_date"])[:10], str(t["policy_end_date"])[:10],
        t["number_of_coverage_years"], t["number_of_coverage_years"], money(t["total_premium"]), money(t["total_coverage_limit"]),
        t["claim_count"], money(t["total_loss"]))
check("star: 3,000 policies, 10 facts each, equal the layer of Part 3",
      [n for n in star.keys() | theirs.keys() if n not in star or n not in theirs or not same(star[n], theirs[n])], [])

# 6. The ten questions of the answer key, answered from the star.
ratio = lambda loss, premium: round(float(loss) / float(premium), 6)
check("Q1 policies", len(star), int(key_answer("Q1")[0]["policies"]))
check("Q2 policies without a claim", sum(r["claims"] == "0" for r in star.values()), int(key_answer("Q2")[0]["policies"]))
check("Q3 total loss", sum(money(r["loss"]) for r in star.values()), money(key_answer("Q3")[0]["total_loss"]))
check("Q4 average policy size", round(sum(money(r["premium"]) for r in star.values()) / len(star), 6), Decimal(key_answer("Q4")[0]["average_size"]))
q5 = {r["policy_number"]: r for r in key_answer("Q5")}
check("Q5 loss ratio and agent of 3,000 policies",
      [n for n in q5 if n not in star or star[n]["agent"] != q5[n]["agent_id"]
       or abs(ratio(star[n]["loss"], star[n]["premium"]) - float(q5[n]["loss_ratio"])) > 0.000001] + [n for n in star if n not in q5], [])
one = dbx.sql("""SELECT (SELECT SUM(amount) FROM acme_star.fact_claim_amount WHERE YEAR(coverage_start_date) = 2022)
                      / (SELECT SUM(premium) FROM acme_star.fact_coverage_year WHERE YEAR(coverage_start_date) = 2022) AS r""")
check("Q6 loss ratio 2022", round(float(one[0]["r"]), 6), float(key_answer("Q6")[0]["loss_ratio"]))
rows = dbx.sql("""SELECT DISTINCT a.agent_key, a.full_name FROM acme_star.fact_claim f JOIN acme_star.dim_agent a USING (agent_key)
                  JOIN acme_star.dim_catastrophe k USING (catastrophe_key) WHERE k.catastrophe = 'Tornado'""")
check("Q7 agents with a tornado claim", sorted((r["agent_key"], r["full_name"]) for r in rows),
      sorted((r["agent_id"], r["agent_name"]) for r in key_answer("Q7")))
rows = dbx.sql("SELECT a.full_name, a.birth_date FROM acme_star.dim_agent a JOIN acme_star.dim_policy_holder h USING (person_number)")
check("Q8 agent and policy holder", sorted((r["full_name"], r["birth_date"]) for r in rows),
      sorted((r["name"], r["birth_date"]) for r in key_answer("Q8")))
rows = dbx.sql("""SELECT a.agent_key, a.full_name, COUNT(DISTINCT f.policy_key) AS n FROM acme_star.fact_coverage_year f
                  JOIN acme_star.dim_agent a USING (agent_key) WHERE a.first_name = 'Bob' GROUP BY ALL""")
check("Q9 policies sold by each Bob", sorted((r["agent_key"], r["full_name"], r["n"]) for r in rows),
      sorted((r["agent_id"], r["agent_name"], r["policies"]) for r in key_answer("Q9")))
rows = dbx.sql("SELECT claim_number FROM acme_star.fact_claim WHERE is_outside_coverage_dates")
check("Q10 claims outside their coverage dates", sorted(r["claim_number"] for r in rows), sorted(r["claim_number"] for r in key_answer("Q10")))

print(f"\n{'FAILED: ' + str(len(wrong)) + ' checks are wrong' if wrong else 'All checks passed'}")
sys.exit(1 if wrong else 0)
