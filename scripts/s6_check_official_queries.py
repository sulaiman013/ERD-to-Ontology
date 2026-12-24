"""Run all of the benchmark's own SQL on the original data and on the pilot data,
and measure what goes wrong once there is more than one of everything."""
import csv
import os
import sys

import duckdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import official
from common import ACME, DB_PATH, KEY

small = duckdb.connect()
for table in ["Claim", "Claim_Amount", "Loss_Payment", "Loss_Reserve", "Expense_Payment", "Expense_Reserve",
              "Claim_Coverage", "Policy_Coverage_Detail", "Policy", "Policy_Amount", "Premium",
              "Agreement_Party_Role", "Catastrophe"]:
    path = os.path.join(ACME, "data", table + ".csv").replace("\\", "/")
    small.execute(f"CREATE TABLE {table} AS SELECT * FROM read_csv('{path}', header = true)")
big = duckdb.connect(DB_PATH, read_only=True)


def one(sql):
    return big.sql(sql).fetchone()


def run(con, sql):
    try:
        return len(con.sql(sql).fetchall()), ""
    except duckdb.Error as e:
        return "", str(e).splitlines()[0]


PROBLEM = {
    "four_way": "Joins a claim to several of its amounts at once: drops claims that miss one, repeats claims with two payments",
    "premium_group": "Groups by the premium amount instead of the coverage year",
    "needs_catastrophe": "Inner join to Catastrophe drops claims that have none",
    "wrong_label": "Policy holder id is returned under the name AgentID",
    "not_the_question": "The question asks for each policy, the query returns one row per agent",
    "half_key": "Joins coverage on one column of a two column key (harmless while ids are never reused)",
}
rows, tally = [], {k: [] for k in PROBLEM}
total = ran = 0
for number, question, variants in official.load():
    for v, sql in enumerate(variants, 1):
        total += 1
        low = " ".join(sql.lower().split())
        found = []
        if sum(x in low for x in ("ca_lp", "ca_lr", "ca_ep", "ca_er")) > 1:
            found.append("four_way")
        if "group by policy_number, policy_amount" in low:
            found.append("premium_group")
        if "inner join catastrophe" in low:
            found.append("needs_catastrophe")
        if "'ph'" in low and "party_identifier as agentid, policy_number" in low and "apr2" not in low:
            found.append("wrong_label")
        if question.startswith("What is the total loss of each policy that an agent has sold"):
            found.append("not_the_question")
        if "policy_coverage_detail_identifier = " in low and "policy_coverage_detail.effective_date = " not in low:
            found.append("half_key")
        for f in found:
            tally[f].append(number)
        n_small, err = run(small, sql)
        n_big, err_big = run(big, sql)
        ran += not (err or err_big)
        rows.append([number, v, question, "no: " + (err or err_big) if err or err_big else "yes", n_small, n_big,
                     "; ".join(PROBLEM[f] for f in found)])
with open(os.path.join(KEY, "official_queries_check.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["number", "variant", "question", "runs_in_duckdb", "rows_on_original_data", "rows_on_pilot_data", "problems"])
    w.writerows(rows)

print(f"  {len({r[0] for r in rows})} questions, {total} official SQL queries, {ran} run in DuckDB as written")
for r in rows:
    if r[3] != "yes":
        print(f"    number {r[0]} variant {r[1]} does not run: {r[3][4:120]}")
for k, numbers in tally.items():
    print(f"  {PROBLEM[k]}: {len(numbers)} queries {sorted(set(numbers))}")

ratio_sql = official.find("What is the loss ratio of each policy and agent who sold it")
got = big.sql(ratio_sql).fetchall()
policies = {}
for num, _, value in got:
    policies.setdefault(num, []).append(value)
have_claims = one("SELECT count(DISTINCT Policy_Identifier) FROM Claim_Coverage JOIN Policy_Coverage_Detail USING (Policy_Coverage_Detail_Identifier)")[0]
# The official joins, grouped by coverage year. Fewer groups under the official GROUP BY means years were merged.
keyed = big.sql(ratio_sql.replace("group by policy_number, policy_amount, party_identifier",
                                  "group by policy_number, policy_amount, party_identifier, policy_coverage_detail.policy_coverage_detail_identifier")).fetchall()
years = {}
for num, _, value in keyed:
    years.setdefault(num, []).append(value)
merged = {n for n in years if len(years[n]) > len(policies[n])}
print("\n  The official loss ratio query on the pilot data")
print(f"    policies: 3,000. Policies with a claim: {have_claims:,}. Policies it returns: {len(policies):,}")
print(f"    policies that get more than one row, with no year to tell them apart: {sum(len(v) > 1 for v in policies.values())}")
print(f"    policies where two or more years were merged because the premium was the same: {len(merged)}")
example = next(n for n in sorted(merged) if len(years[n]) == 2)
print(f"    example {example}: years {sorted(round(v * 100, 1) for v in years[example])} percent, official {[round(v * 100, 1) for v in policies[example]]} percent")

total_loss = one("SELECT sum(a.Claim_Amount) FROM Claim_Amount a")[0]
off = one("SELECT sum(Total_Loss), count(DISTINCT company_claim_number), count(*) FROM (" + official.find("What is the total loss of each claim by claim number") + ")")
claims = one("SELECT count(*) FROM Claim")[0]
no_cat = one("SELECT count(*) FROM Claim WHERE Catastrophe_Identifier IS NULL")[0]
print("\n  The official four way join on the pilot data")
print(f"    claims: {claims:,}. Dropped: {claims - off[1]}. Returned more than once: {off[2] - off[1]}")
print(f"    total loss {off[0]:,.0f} against {total_loss:,.0f}, {(off[0] / total_loss - 1) * 100:+.1f} percent")
print(f"  Claims without a catastrophe, dropped by the inner join: {no_cat:,} of {claims:,}")

# Official queries that match a pilot question and stay right.
assert one(official.find("How many policies do we have"))[0] == one("SELECT count(*) FROM Policy")[0]
size = one(official.find("What is the average policy size"))[0]
check = one("SELECT sum(a.Policy_Amount) / (SELECT count(*) FROM Policy) FROM Policy_Amount a JOIN Premium USING (Policy_Amount_Identifier)")[0]
assert abs(size - check) < 1e-6
print("  Still right on the pilot data: number of policies, average policy size")
