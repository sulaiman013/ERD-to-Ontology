"""The helper tables of the semantic model, schema acme_parts. No chatbot ever sees them. A Direct Lake model reads tables only: it cannot run
the SQL that metrics.yml has for three of its tables, and it joins on one column only. So that SQL is run once, here.

policies, policy_holders, agents    the own SQL of metrics.yml, word for word
claims                              the claims with the key of their coverage year (metrics.yml joins on two columns), and "outside_coverage_dates" as Yes or No
calendar                            the calendar with the quarter as text (Q1), as metrics.yml writes it
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "layer"))
from engine import DEFINITIONS, DIMENSIONS

TABLES = DEFINITIONS["tables"]


def statements():
    shared = TABLES["shared_names"]["sql"].strip()
    selects = {"policies": TABLES["dim_policy"]["sql"].strip()}
    for table, name in (("dim_policy_holder", "policy_holders"), ("dim_agent", "agents")):
        selects[name] = f"WITH shared_names AS (\n{shared})\n{TABLES[table]['sql'].strip()}"
    outside = re.sub(r"\bfact_claim\.", "claim.", DIMENSIONS["outside_coverage_dates"]["from"])
    selects["claims"] = f"SELECT claim.*, cover.coverage_year_key, {outside} AS outside_coverage_dates\nFROM acme_star.fact_claim AS claim\nJOIN acme_star.fact_coverage_year AS cover ON cover.policy_key = claim.policy_key AND cover.coverage_start_date = claim.coverage_start_date"
    selects["calendar"] = "SELECT calendar_date, year, CONCAT('Q', quarter) AS quarter, month_number, month_name AS month, year_month\nFROM acme_star.dim_date"
    return [f"CREATE OR REPLACE TABLE acme_parts.{name} USING DELTA AS\n{text}" for name, text in selects.items()]
