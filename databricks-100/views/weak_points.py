"""The weak points that showed on Snowflake, asked here with plain queries, no AI. Prints every query and what came back, and writes weak-points.md.

    python weak_points.py

For the questions "what if one had built it differently" it makes small metric views in a schema of its own, acme_try, and drops them again.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import dbx

lines = ["# The weak points, asked with plain queries", "", "Written by `weak_points.py` on the real views, without any AI. Snowflake's side stands in `../../part-7/SNOWFLAKE-FACTS.md` and `../../part-7/RESULTS.md`.", ""]


def head(text):
    lines.extend([f"## {text}", ""])


def ask(what, statement, schema="acme_view", most=12):
    try:
        got = dbx.run(statement, schema)
        shown = [" | ".join("(empty)" if v is None else f"{v:,.4f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v) for v in row) for row in got["rows"][:most]]
        back = [" | ".join(got["columns"]), *shown, *([f"... {len(got['rows'])} rows"] if len(got["rows"]) > most else [])]
    except dbx.DbxError as error:
        got, back = None, [f"ERROR {' '.join(str(error).split())[:420]}"]
    lines.extend([what, "", "```sql", statement.strip(), "```", "", "```text", *back, "```", ""])
    return got


def build(name, yaml):
    dbx.run(f"CREATE OR REPLACE VIEW acme_try.{name} WITH METRICS LANGUAGE YAML AS\n$$\n{yaml}\n$$")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    dbx.run("CREATE SCHEMA IF NOT EXISTS acme_try")
    try:
        head("1. A customer's policy without a claim")
        ask("The view that starts at the coverage year, with a number of claims:", "SELECT policy_number, agent, MEASURE(claim_count) AS claims, MEASURE(open_claim_count) AS open_claims\nFROM insurance WHERE policy_holder = 'Oscar Norris' GROUP BY ALL ORDER BY policy_number")
        ask("The same person in the view that starts at the claim:", "SELECT policy_number, agent, MEASURE(claim_count) AS claims, MEASURE(open_claim_count) AS open_claims\nFROM claims WHERE policy_holder = 'Oscar Norris' GROUP BY ALL ORDER BY policy_number")
        ask("All policies, counted the same way in both views (the company has 3,000):", "SELECT 'insurance' AS view, COUNT(*) AS policies, COUNT_IF(n = 0) AS without_claim FROM (SELECT policy_number, MEASURE(claim_count) AS n FROM insurance GROUP BY ALL)\nUNION ALL\nSELECT 'claims', COUNT(*), COUNT_IF(n = 0) FROM (SELECT policy_number, MEASURE(claim_count) AS n FROM claims GROUP BY ALL)")

        head("2. The loss ratio by catastrophe")
        ask("Our views, the one with the loss ratio:", "SELECT catastrophe, MEASURE(loss_ratio) AS ratio FROM insurance GROUP BY catastrophe")
        ask("Our views, the one with the catastrophe:", "SELECT catastrophe, MEASURE(loss_ratio) AS ratio FROM claims GROUP BY catastrophe")
        ask("The number that has a meaning:", "SELECT catastrophe, MEASURE(total_loss) AS loss, MEASURE(claim_count) AS claims FROM claims GROUP BY catastrophe ORDER BY catastrophe")
        source = "version: 1.1\nsource: acme.acme_star.fact_claim\njoins:\n- name: dim_catastrophe\n  source: acme.acme_star.dim_catastrophe\n  'on': source.catastrophe_key = dim_catastrophe.catastrophe_key\n- name: years\n  source: acme.acme_star.fact_coverage_year\n  'on': source.policy_key = years.policy_key AND source.coverage_start_date = years.coverage_start_date\n"
        source += "- name: amounts\n  source: acme.acme_star.fact_claim_amount\n  'on': source.claim_key = amounts.claim_key\n  cardinality: one_to_many\nfields:\n- name: catastrophe\n  expr: dim_catastrophe.catastrophe\nmeasures:\n- name: loss\n  expr: SUM(amounts.amount)\n- name: premium\n  expr: SUM(years.premium)\n- name: ratio\n  expr: MEASURE(loss) / MEASURE(premium)"
        build("from_the_claim", source)
        ask("What if one had put the premium into the view of the claims, by a join many to one? Databricks accepts the definition and answers:", "SELECT catastrophe, MEASURE(loss) AS loss, MEASURE(premium) AS premium, MEASURE(ratio) AS ratio FROM from_the_claim GROUP BY catastrophe ORDER BY catastrophe", "acme_try")
        ask("The same view without a split (true: 64,223,390 loss, 148,532,800 premium, 0.4324):", "SELECT MEASURE(loss) AS loss, MEASURE(premium) AS premium, MEASURE(ratio) AS ratio FROM from_the_claim", "acme_try")
        ask("The premium of the years that have a claim, each year once:", "SELECT SUM(premium) AS premium FROM acme_star.fact_coverage_year y WHERE EXISTS (SELECT 1 FROM acme_star.fact_claim c WHERE c.policy_key = y.policy_key AND c.coverage_start_date = y.coverage_start_date)", None)
        try:
            build("from_the_year", "version: 1.1\nsource: acme.acme_star.fact_coverage_year\njoins:\n- name: claim\n  source: acme.acme_star.fact_claim\n  'on': source.policy_key = claim.policy_key AND source.coverage_start_date = claim.coverage_start_date\n  cardinality: one_to_many\nfields:\n- name: status\n  expr: claim.claim_status\nmeasures:\n- name: premium\n  expr: SUM(source.premium)")
            ask("What if one had put a detail of the claim into the view of the years?", "SELECT status, MEASURE(premium) AS premium FROM from_the_year GROUP BY status", "acme_try")
        except dbx.DbxError as error:
            lines.extend(["What if one had put a detail of the claim (`claim.claim_status`) as a field into the view of the years, where the claims are joined one to many? The definition is refused:", "", "```text", f"ERROR {' '.join(str(error).split())[:420]}", "```", ""])

        head("3. The cover limit")
        ask("New Orleans, nothing chosen (right: 46,200,000):", "SELECT MEASURE(total_coverage_limit) AS cover FROM insurance WHERE city = 'New Orleans'")
        ask("The whole company (right: 656,200,000):", "SELECT MEASURE(total_coverage_limit) AS cover FROM insurance")
        ask("On a day in the middle of a year, 30 June 2022 (right: 663,600,000):", "SELECT MEASURE(total_coverage_limit) AS cover FROM insurance\nWHERE coverage_start_date <= DATE'2022-06-30' AND coverage_end_date >= DATE'2022-06-30'")
        ask("The same day, split by policy and added up, as the comment of the number says:", "SELECT SUM(cover) AS cover FROM (\n  SELECT policy_number, MEASURE(total_coverage_limit) AS cover FROM insurance\n  WHERE coverage_start_date <= DATE'2022-06-30' AND coverage_end_date >= DATE'2022-06-30' GROUP BY policy_number)")
        ask("The truth, from the star:", "SELECT SUM(coverage_limit) AS cover FROM acme_star.fact_coverage_year WHERE DATE'2022-06-30' BETWEEN coverage_start_date AND coverage_end_date", None)
        year = "version: 1.1\nsource: acme.acme_star.fact_coverage_year\njoins:\n- name: place\n  source: acme.acme_star.dim_location\n  'on': source.location_key = place.location_key\n"
        year += "fields:\n- name: city\n  expr: place.city\n- name: coverage_year\n  expr: YEAR(source.coverage_start_date)\n- name: start_day\n  expr: source.coverage_start_date\nmeasures:\n- name: no_rule\n  expr: SUM(source.coverage_limit)\n- name: by_year\n  expr: SUM(source.coverage_limit)\n  window:\n  - order: coverage_year\n    range: current\n    semiadditive: last\n- name: by_start_day\n  expr: SUM(source.coverage_limit)\n  window:\n  - order: start_day\n    range: current\n    semiadditive: last"
        build("one_rule", year)
        ask("One rule, three answers for New Orleans: no rule, the last year, the last start day:", "SELECT MEASURE(no_rule) AS no_rule, MEASURE(by_year) AS by_year, MEASURE(by_start_day) AS by_start_day FROM one_rule WHERE city = 'New Orleans'", "acme_try")
        build("cover_on_a_day", "version: 1.1\nsource: acme.acme_star.fact_coverage_year\nparameters:\n- name: on_day\n  data_type: date\n  default: DATE'2024-12-31'\njoins:\n- name: place\n  source: acme.acme_star.dim_location\n  'on': source.location_key = place.location_key\nfields:\n- name: city\n  expr: place.city\nmeasures:\n- name: cover\n  expr: SUM(source.coverage_limit) FILTER (WHERE on_day BETWEEN source.coverage_start_date AND source.coverage_end_date)")
        ask("Not used in the test, but finished and possible on Databricks: a metric view with the day as a parameter. 30 June 2022:", "SELECT MEASURE(cover) AS cover FROM cover_on_a_day(on_day => DATE'2022-06-30')", "acme_try")
        ask("The same view for New Orleans without a day given:", "SELECT MEASURE(cover) AS cover FROM cover_on_a_day WHERE city = 'New Orleans'", "acme_try")

        head("4. Totals against the sum of the splits")
        ask("Loss by catastrophe, by state and by type of amount, each added up again, and the total in all three views (right: 64,223,390):", "SELECT (SELECT SUM(x) FROM (SELECT catastrophe, MEASURE(total_loss) AS x FROM claims GROUP BY ALL)) AS by_catastrophe,\n       (SELECT SUM(x) FROM (SELECT state, MEASURE(total_loss) AS x FROM insurance GROUP BY ALL)) AS by_state,\n       (SELECT SUM(x) FROM (SELECT amount_type, MEASURE(total_loss) AS x FROM claim_amounts GROUP BY ALL)) AS by_type,\n       (SELECT MEASURE(total_loss) FROM insurance) AS insurance, (SELECT MEASURE(total_loss) FROM claims) AS claims, (SELECT MEASURE(total_loss) FROM claim_amounts) AS claim_amounts")
        ask("Premium by year, state and agent, added up again (right: 148,532,800):", "SELECT (SELECT SUM(x) FROM (SELECT coverage_year, MEASURE(total_premium) AS x FROM insurance GROUP BY ALL)) AS by_year,\n       (SELECT SUM(x) FROM (SELECT state, MEASURE(total_premium) AS x FROM insurance GROUP BY ALL)) AS by_state,\n       (SELECT SUM(x) FROM (SELECT agent, MEASURE(total_premium) AS x FROM insurance GROUP BY ALL)) AS by_agent, (SELECT MEASURE(total_premium) FROM insurance) AS total")
        ask("Numbers that must not be added up, and the view does not stop it: policies by year against the total of 3,000, and the cover by year against 656,200,000:", "SELECT SUM(n) AS policies_added_up, SUM(c) AS cover_added_up FROM (SELECT coverage_year, MEASURE(policy_count) AS n, MEASURE(total_coverage_limit) AS c FROM insurance GROUP BY ALL)")
        ask("By type of amount a claim counts under each type it has (2,397 claims):", "SELECT amount_type, MEASURE(claim_count) AS claims FROM claim_amounts GROUP BY ALL ORDER BY 1")

        head("5. What a chatbot will stumble over")
        ask("A number without MEASURE:", "SELECT state, total_loss FROM insurance")
        ask("SUM around a number:", "SELECT state, SUM(total_loss) AS x FROM insurance GROUP BY state")
        ask("SELECT *:", "SELECT * FROM insurance LIMIT 1")
        ask("A test on a number in HAVING, with an alias that is the name of the number:", "SELECT agent, MEASURE(loss_ratio) AS loss_ratio FROM insurance GROUP BY agent HAVING MEASURE(loss_ratio) > 0.6 ORDER BY loss_ratio DESC LIMIT 2")
        ask("The name of the join in front of a detail:", "SELECT dim_location.state, MEASURE(total_loss) AS x FROM insurance GROUP BY 1 LIMIT 1")
        ask("A window function right on the view:", "SELECT city, MEASURE(claim_count) / SUM(MEASURE(claim_count)) OVER () AS share FROM insurance GROUP BY city ORDER BY share DESC LIMIT 2")
        ask("Two views joined directly (query-time joins, Beta):", "SELECT i.policy_number, MEASURE(i.total_premium) AS p, MEASURE(c.total_loss) AS l FROM insurance i JOIN claims c ON i.policy_number = c.policy_number GROUP BY ALL LIMIT 1")
        ask("Two views joined after adding up:", "WITH p AS (SELECT state, MEASURE(total_premium) AS premium FROM insurance GROUP BY state), f AS (SELECT state, MEASURE(total_loss) AS fire FROM claims WHERE catastrophe = 'Fire' GROUP BY state)\nSELECT p.state, fire, premium FROM p JOIN f ON f.state = p.state ORDER BY 1 LIMIT 2")
    finally:
        dbx.run("DROP SCHEMA acme_try CASCADE")
    (HERE / "weak-points.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
