"""The weak points of the platforms, asked here with plain queries, no AI. Prints nothing but the file name, and writes weak-points.md: every query and what came back.

    python weak_points.py

The same list as ../../databricks-100/views/weak_points.py, plus what is special in DAX and in T-SQL. Reads only.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import fabric
from make_model import MODELS

lines = ["# The weak points, asked with plain queries", "", "Written by `weak_points.py` on the real model `acme_model` and the real tables, without any AI. The other sides stand in `../../part-7/SNOWFLAKE-FACTS.md` and `../../databricks-100/views/weak-points.md`.", ""]


def head(text):
    lines.extend([f"## {text}", ""])


def show(value):
    return "(empty)" if value is None else f"{value:,.4f}".rstrip("0").rstrip(".") if isinstance(value, float) else str(value)


def ask(what, statement, language="dax", most=12):
    statement = statement.strip()
    try:
        got = fabric.dax(statement, MODELS["plain"]) if language == "dax" else fabric.run(statement)
        back = [" | ".join(got["columns"]) or "(no column, no row)", *[" | ".join(map(show, row)) for row in got["rows"][:most]], *([f"... {len(got['rows'])} rows"] if len(got["rows"]) > most else [])]
    except fabric.FabricError as error:
        got, back = None, [f"ERROR {' '.join(str(error).split())[:420]}"]
    lines.extend([what, "", f"```{language}", statement, "```", "", "```text", *back, "```", ""])
    return got


def main():
    head("1. A customer's policy without a claim")
    oscar = 'TREATAS({"Oscar Norris"}, policy_holder[policy_holder])'
    ask("The way the help text shows it. Oscar Norris has three policies, one of them without a claim:", f'EVALUATE SUMMARIZECOLUMNS(policy[policy_number], agent[agent], {oscar}, "claims", [claim_count], "open claims", [open_claim_count])\nORDER BY policy[policy_number]')
    ask("The same with a number that every policy has:", f'EVALUATE SUMMARIZECOLUMNS(policy[policy_number], agent[agent], {oscar}, "policies", [policy_count], "claims", [claim_count])\nORDER BY policy[policy_number]')
    ask("The count turned into a zero inside SUMMARIZECOLUMNS, a usual trick. It gives every policy with every agent:", f'EVALUATE ROW("rows", COUNTROWS(SUMMARIZECOLUMNS(policy[policy_number], agent[agent], {oscar}, "claims", [claim_count] + 0)))')
    ask("All policies, counted both ways (the company has 3,000):", 'EVALUATE ROW("with a number of claims", COUNTROWS(SUMMARIZECOLUMNS(policy[policy_number], "claims", [claim_count])), "names alone", COUNTROWS(VALUES(policy[policy_number])))')

    head("2. The loss ratio by catastrophe")
    ask("Power BI answers. The premium cannot be split, so every line holds the premium of the whole company:", 'EVALUATE SUMMARIZECOLUMNS(catastrophe[catastrophe], "loss", [total_loss], "premium", [total_premium], "ratio", [loss_ratio])\nORDER BY catastrophe[catastrophe]')
    ask("The number that has a meaning:", 'EVALUATE SUMMARIZECOLUMNS(catastrophe[catastrophe], "loss", [total_loss], "claims", [claim_count])\nORDER BY catastrophe[catastrophe]')
    ask("The total (true: 64,223,390 loss, 148,532,800 premium, 0.4324):", 'EVALUATE ROW("loss", [total_loss], "premium", [total_premium], "ratio", [loss_ratio])')

    head("3. The cover limit")
    ask("New Orleans, nothing chosen (right: 46,200,000):", 'EVALUATE SUMMARIZECOLUMNS(TREATAS({"New Orleans"}, place[city]), "cover", [total_coverage_limit])')
    ask("The whole company (right: 656,200,000):", 'EVALUATE ROW("cover", [total_coverage_limit])')
    day = "FILTER(ALL(coverage[coverage_start_date]), coverage[coverage_start_date] <= DATE(2022, 6, 30)), FILTER(ALL(coverage[coverage_end_date]), coverage[coverage_end_date] >= DATE(2022, 6, 30))"
    ask("On a day in the middle of a year, 30 June 2022 (right: 663,600,000):", f'EVALUATE SUMMARIZECOLUMNS({day}, "cover", [total_coverage_limit])')
    ask("The truth, from the star:", "SELECT SUM(coverage_limit) AS cover FROM acme_star.fact_coverage_year WHERE '2022-06-30' BETWEEN coverage_start_date AND coverage_end_date", "sql")
    ask("By year (each year shows what held on the last first day in it):", 'EVALUATE SUMMARIZECOLUMNS(coverage_calendar[coverage_year], "cover", [total_coverage_limit])\nORDER BY coverage_calendar[coverage_year]')

    head("4. Totals against the sum of the splits")
    ask("Loss by catastrophe, by state and by type of amount, each added up again, and the total (right: 64,223,390):", 'EVALUATE ROW(\n  "by catastrophe", SUMX(VALUES(catastrophe[catastrophe]), [total_loss]),\n  "by state", SUMX(VALUES(place[state]), [total_loss]),\n  "by type", SUMX(VALUES(amount_type[amount_type]), [total_loss]),\n  "total", [total_loss])')
    ask("Premium by year, state and agent, added up again (right: 148,532,800):", 'EVALUATE ROW(\n  "by year", SUMX(VALUES(coverage_calendar[coverage_year]), [total_premium]),\n  "by state", SUMX(VALUES(place[state]), [total_premium]),\n  "by agent", SUMX(VALUES(agent[agent]), [total_premium]),\n  "total", [total_premium])')
    ask("Numbers that must not be added up, and the model does not stop it: policies by year against the total of 3,000, and the cover by year against 656,200,000:", 'EVALUATE ROW(\n  "policies added up", SUMX(VALUES(coverage_calendar[coverage_year]), [policy_count]),\n  "cover added up", SUMX(VALUES(coverage_calendar[coverage_year]), [total_coverage_limit]))')
    ask("By type of amount a claim counts under each type it has (2,397 claims):", 'EVALUATE SUMMARIZECOLUMNS(amount_type[amount_type], "claims", [claim_count])\nORDER BY amount_type[amount_type]')

    head("5. What a chatbot will stumble over in DAX")
    ask("An empty value is smaller than every other one. Agents born up to 1960, with the one whose birth date is missing:", 'EVALUATE FILTER(SUMMARIZECOLUMNS(agent[agent], agent[agent_birth_date], "policies", [policy_count]), agent[agent_birth_date] <= DATE(1960, 12, 31))\nORDER BY agent[agent_birth_date]', most=5)
    ask("Text is compared without capitals:", 'EVALUATE SUMMARIZECOLUMNS(place[state], TREATAS({"texas"}, place[state]), "claims", [claim_count])')
    ask("A column without its table:", 'EVALUATE SUMMARIZECOLUMNS([state], "loss", [total_loss])')
    ask("A name that does not exist:", 'EVALUATE ROW("x", [total_losses])')
    ask("SQL instead of DAX:", "SELECT state, total_loss FROM place")
    ask("A sorting by a name that is not in the answer:", 'EVALUATE SUMMARIZECOLUMNS(place[state], "loss", [total_loss])\nORDER BY [total_premium]')
    ask("A whole table instead of agreed numbers. It answers, with its hidden columns. Our guard refuses hidden columns when they are named, but not a whole table:", "EVALUATE TOPN(1, amount_type)")

    head("6. What a chatbot will stumble over in T-SQL")
    ask("Capitals count in names, because the lakehouse has its usual setting (Latin1_General_100_BIN2_UTF8). The table is called Claim:", "SELECT COUNT(*) AS n FROM acme_raw.claim", "sql")
    ask("And in names of columns:", "SELECT COUNT(claim_identifier) AS n FROM acme_raw.Claim", "sql")
    ask("And in names given in the statement itself:", "WITH Losses AS (SELECT 1 AS x) SELECT x FROM losses", "sql")
    ask("Whole numbers are divided without a rest:", "SELECT COUNT(DISTINCT policy_key) / COUNT(*) AS share, 1.0 * COUNT(DISTINCT policy_key) / COUNT(*) AS right_share FROM acme_star.fact_coverage_year", "sql")
    ask("LIMIT is unknown:", "SELECT state FROM acme_star.dim_location LIMIT 5", "sql")
    ask("true and false are 1 and 0:", "SELECT COUNT(*) AS n FROM acme_star.fact_claim WHERE is_outside_coverage_dates = TRUE", "sql")
    ask("A subquery inside SUM:", "SELECT SUM(CASE WHEN Policy_Amount_Identifier IN (SELECT Policy_Amount_Identifier FROM acme_raw.Premium) THEN 1 ELSE 0 END) AS n FROM acme_raw.Policy_Amount", "sql")
    ask("QUALIFY works, and GROUP BY ALL works, but not both in one SELECT:", "SELECT state, city, COUNT(*) AS places FROM acme_star.dim_location GROUP BY ALL QUALIFY ROW_NUMBER() OVER (PARTITION BY state ORDER BY city) = 1 ORDER BY state", "sql", 4)
    (HERE / "weak-points.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print("weak-points.md")


if __name__ == "__main__":
    main()
