"""Load data/csv/ into data/pilot.duckdb and check every foreign key.

Keys are checked twice: DuckDB refuses a broken row while loading, and then every
foreign key named in the upstream DDL is counted here with its own query.
"""
import csv
import os
import re
import sys

import duckdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ACME, CSV_DIR, DATA, DB_PATH, TABLES

for leftover in (DB_PATH, DB_PATH + ".wal"):
    if os.path.exists(leftover):
        os.remove(leftover)
con = duckdb.connect(DB_PATH)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql"), encoding="utf-8") as f:
    con.execute(f.read())

print("Rows loaded")
for table in TABLES:
    path = os.path.join(CSV_DIR, table + ".csv").replace("\\", "/")
    con.execute(f"COPY {table} FROM '{path}' (HEADER, DELIMITER ',', NULLSTR '')")
    with open(path, newline="", encoding="utf-8") as f:
        in_file = sum(1 for _ in csv.reader(f)) - 1
    loaded = con.sql(f"SELECT count(*) FROM {table}").fetchone()[0]
    if loaded != in_file:
        raise SystemExit(f"{table}: {in_file} rows in the file but {loaded} loaded")
    print(f"  {table:24}{loaded:>8,}")

# ---- every foreign key in the upstream DDL
with open(os.path.join(ACME, "DDL", "ACME_small.ddl"), encoding="utf-8") as f:
    ddl = f.read()
keys = []
for block in re.split(r"(?=CREATE TABLE )", ddl)[1:]:
    child = re.match(r"CREATE TABLE (\w+)", block).group(1)
    for cols, parent, pcols in re.findall(r"FOREIGN KEY \(([^)]+)\) REFERENCES (\w+)\(([^)]+)\)", block):
        keys.append(("upstream DDL", child, cols.split(","), parent, pcols.split(",")))
n_upstream = len(keys)
# ---- links the upstream DDL leaves out but the data relies on
implied = [
    ("Policy_Coverage_Detail", "Policy_Identifier", "Policy", "Policy_Identifier"),
    ("Person", "Person_Identifier", "Party", "Party_Identifier"),
    ("Insurable_Object", "Geographic_Location_Identifier", "Geographic_Location", "Geographic_Location_Identifier"),
    ("Occurrence", "Geographic_Location_Identifier", "Geographic_Location", "Geographic_Location_Identifier"),
    ("Geographic_Location", "Location_Address_Identifier", "Location_Address", "Location_Address_Identifier"),
    ("Geographic_Location", "Physical_Location_Identifier", "Physical_Location", "Physical_Location_Identifier"),
    ("Physical_Location", "Location_Address_Identifier", "Location_Address", "Location_Address_Identifier"),
]
keys += [("implied", c, [a], p, [b]) for c, a, p, b in implied]

SUBSTITUTE = {"Claim_Payment": "Claim_Amount", "Claim_Reserve": "Claim_Amount"}
report, failed = [], 0
for source, child, cols, parent, pcols in keys:
    note, target = "", parent
    if parent not in TABLES:
        target = SUBSTITUTE.get(parent)
        note = f"{parent} was never published upstream"
        if target:
            note += f", so checked against {target}"
    filled = " AND ".join(f"c.{c} IS NOT NULL" for c in cols)
    total = con.sql(f"SELECT count(*) FROM {child} c").fetchone()[0]
    used = con.sql(f"SELECT count(*) FROM {child} c WHERE {filled}").fetchone()[0]
    if target:
        match = " AND ".join(f"p.{b} = c.{a}" for a, b in zip(cols, pcols))
        broken = con.sql(f"""SELECT count(*) FROM {child} c WHERE {filled}
                             AND NOT EXISTS (SELECT 1 FROM {target} p WHERE {match})""").fetchone()[0]
        result = "FAIL" if broken else "pass"
        if not used:
            result, note = "empty", (note + "; " if note else "") + "column is empty, as upstream"
    else:
        broken, result = 0, "FAIL" if used else "empty"
        note += ", and the column is empty, as upstream"
    failed += result == "FAIL"
    report.append([source, child, "+".join(cols), parent, "+".join(pcols), total, used, broken, result, note])

with open(os.path.join(DATA, "foreign_key_check.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["source", "child_table", "child_columns", "parent_table", "parent_columns",
                "child_rows", "rows_with_a_value", "broken_rows", "result", "note"])
    w.writerows(report)
print(f"\nForeign keys: {n_upstream} from the upstream DDL and {len(implied)} more the data relies on")
for r in report:
    print(f"  {r[8]:5} {r[1]}({r[2]}) -> {r[3]}  used {r[6]:,} broken {r[7]}" + (f"  [{r[9]}]" if r[9] else ""))

# ---- shape checks: things the questions and the answer key take for granted
shape = {
    "every claim is recorded against exactly one coverage year":
        "SELECT count(*) FROM (SELECT c.Claim_Identifier, count(cc.Claim_Identifier) n FROM Claim c "
        "LEFT JOIN Claim_Coverage cc USING (Claim_Identifier) GROUP BY 1 HAVING n <> 1)",
    "every coverage year has exactly one premium":
        "SELECT count(*) FROM (SELECT d.Policy_Coverage_Detail_Identifier, count(p.Policy_Amount_Identifier) n "
        "FROM Policy_Coverage_Detail d LEFT JOIN Policy_Amount a USING (Policy_Coverage_Detail_Identifier) "
        "LEFT JOIN Premium p ON p.Policy_Amount_Identifier = a.Policy_Amount_Identifier GROUP BY 1 HAVING n <> 1)",
    "every claim amount is exactly one of the four types":
        "SELECT count(*) FROM (SELECT a.Claim_Amount_Identifier, count(t.Claim_Amount_Identifier) n FROM Claim_Amount a "
        "LEFT JOIN (SELECT * FROM Loss_Payment UNION ALL SELECT * FROM Loss_Reserve UNION ALL "
        "SELECT * FROM Expense_Payment UNION ALL SELECT * FROM Expense_Reserve) t USING (Claim_Amount_Identifier) "
        "GROUP BY 1 HAVING n <> 1)",
    "every policy has exactly one agent and one policy holder":
        "SELECT count(*) FROM (SELECT p.Policy_Identifier, count(*) FILTER (Party_Role_Code = 'AG') a, "
        "count(*) FILTER (Party_Role_Code = 'PH') h FROM Policy p LEFT JOIN Agreement_Party_Role r "
        "ON r.Agreement_Identifier = p.Policy_Identifier GROUP BY 1 HAVING a <> 1 OR h <> 1)",
    "a coverage year id is never used twice":
        "SELECT count(*) - count(DISTINCT Policy_Coverage_Detail_Identifier) FROM Policy_Coverage_Detail",
    "a policy number is never used twice":
        "SELECT count(*) - count(DISTINCT Policy_Number) FROM Policy",
    "a claim and its coverage year name the same insured object (original claims 1 and 2 aside)":
        "SELECT count(*) FROM Claim c JOIN Claim_Coverage USING (Claim_Identifier) JOIN Policy_Coverage_Detail d "
        "USING (Policy_Coverage_Detail_Identifier) WHERE c.Claim_Identifier > 2 "
        "AND c.Insurable_Object_Identifier <> d.Insurable_Object_Identifier",
    "no claim happens after it is opened, or opens after it is closed":
        "SELECT count(*) FROM Claim JOIN Occurrence USING (Occurrence_Identifier) "
        "WHERE Occurrence_Begin_Date > Claim_Open_Date OR Claim_Open_Date > Claim_Close_Date",
}
print("\nShape checks")
for text, sql in shape.items():
    bad = con.sql(sql).fetchone()[0]
    failed += bad > 0
    print(f"  {'FAIL' if bad else 'pass'}  {text}" + (f" ({bad} exceptions)" if bad else ""))
odd = con.sql("""SELECT c.Company_Claim_Number, p.Policy_Number, c.Insurable_Object_Identifier, d.Insurable_Object_Identifier
    FROM Claim c JOIN Claim_Coverage USING (Claim_Identifier) JOIN Policy_Coverage_Detail d
    USING (Policy_Coverage_Detail_Identifier) JOIN Policy p USING (Policy_Identifier)
    WHERE c.Insurable_Object_Identifier <> d.Insurable_Object_Identifier""").fetchall()
for claim, policy, on_claim, on_coverage in odd:
    print(f"  note  claim {claim} is recorded against policy {policy}, which covers object {on_coverage}, "
          f"but the claim names object {on_claim}. It is like this upstream and was kept.")
con.close()
if failed:
    raise SystemExit(f"{failed} checks failed")
