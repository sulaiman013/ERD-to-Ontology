"""Writes the semantic views of Snowflake from our metrics.yml. The file stays the source: change it there, run this again.

    python make_view.py              writes plain.sql and extras.sql, creates both views, saves what Snowflake gives back in ddl/
    python make_view.py --print      only writes the first file
    python make_view.py --round-2    only makes the view of round 2 and leaves the others alone

plain    every number and detail of metrics.yml with its meaning as comment, and the repair of the cover limit (setup 7)
extras   the same, plus synonyms, sample values, two boxes of instructions and three verified queries (setups 8 and 9)
extras_from   the same as extras, only the SQL of the verified queries has the other form (round 2)

Where a view cannot say the same as our layer, DIFFERENT holds the sentence that changes, and why.
Only finished features are used. Left out because they are previews: USING, many-to-many, level of detail, imports, range joins, EXECUTE AS.
"""
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
PART_7 = HERE.parent
sys.path[:0] = [str(PART_7 / "layer"), str(PART_7)]
from engine import DEFINITIONS, DIMENSIONS, METRICS

SCHEMA = "acme_view"
VIEWS = {"plain": f"{SCHEMA}.insurance", "extras": f"{SCHEMA}.insurance_extras", "extras_from": f"{SCHEMA}.insurance_extras_from"}
STAR = {t: t.split("_", 1)[1] for t in DEFINITIONS["tables"] if re.match("dim_|fact_", t) and t != "dim_date"}      # fact_claim is claim in the view
CALENDARS = {"coverage": ("coverage_year", "coverage_start_date", "the first day of the coverage year"), "event": ("claim", "event_date", "the day it happened"),
             "opened": ("claim", "opened_date", "the day the claim was opened"), "closed": ("claim", "closed_date", "the day the claim was closed")}
OWN_SQL = {"policy": "policies", "policy_holder": "policy_holders", "agent": "agents"}      # the tables that metrics.yml builds with its own SQL
DIFFERENT = {      # sentences of metrics.yml that are not true in the view
    # NON ADDITIVE BY keeps the last value of one detail. "What still held on a day" cannot be written with it, so the view goes by the year.
    "total_coverage_limit": ("each group shows its last state.", "each group shows its latest coverage year. For the cover on one day, take the coverage years that hold on that day, split them by policy_number and add up the rows."),
    # The view has one calendar for each kind of day.
    "claims_by_event_date": ("on the calendar by the day it happened.", "by the day it happened. Split it by event_year, event_quarter, event_month or event_year_month."),
    "claims_by_opened_date": ("on the calendar by the day the claim was opened.", "by the day the claim was opened. Split it by opened_year, opened_quarter, opened_month or opened_year_month."),
    "claims_by_closed_date": ("on the calendar by the day the claim was closed.", "by the day the claim was closed. Split it by closed_year, closed_quarter, closed_month or closed_year_month."),
    "policy_holder_first_name": ("It needs policy_holder under group_by.", "Use it together with policy_holder."), "policy_holder_last_name": ("It needs policy_holder under group_by.", "Use it together with policy_holder."),
    "agent_first_name": ("It needs agent under group_by.", "Use it together with agent."), "agent_last_name": ("It needs agent under group_by.", "Use it together with agent."),
}


def text(words):
    return "'" + re.sub(r"\s+", " ", words).strip().replace("'", "''") + "'"


def in_view(sql):
    """The names of the star tables become the names in the view."""
    for table, name in STAR.items():
        sql = re.sub(rf"\b{table}\.", f"{name}.", sql)
    return re.sub(r"\s+", " ", sql).strip()


def meaning(name, rule):
    said = re.sub(r"\s+", " ", rule["means"]).strip()
    if name in DIFFERENT:
        was, now = DIFFERENT[name]
        assert was in said, name
        said = said.replace(was, now)
    if name in METRICS:      # the same notes as on the page of our layer, see ../layer/describe.py
        said += f" It is {rule['formula']}." if "formula" in rule else ""
        said += " Not by claim details." if "because" in rule else ""
        said += " Do not add up its rows." if not rule.get("adds_up", True) else ""
    return said


def helper_views():
    """The tables that metrics.yml builds itself, as plain views next to the semantic one."""
    shared = DEFINITIONS["tables"]["shared_names"]["sql"].strip()
    policy = DEFINITIONS["tables"]["dim_policy"]["sql"].strip()
    out = [f"""CREATE OR REPLACE VIEW {SCHEMA}.policies AS
-- One row for each policy. People and place stand here, so that there is one way from a claim to each of them.
WITH one_policy AS (
{policy})
SELECT one_policy.*, who.policy_holder_key, who.agent_key, who.location_key
FROM one_policy
JOIN (SELECT DISTINCT policy_key, policy_holder_key, agent_key, location_key FROM acme_star.fact_coverage_year) AS who
  ON who.policy_key = one_policy.policy_key"""]
    for table in ("dim_policy_holder", "dim_agent"):
        out.append(f"CREATE OR REPLACE VIEW {SCHEMA}.{OWN_SQL[STAR[table]]} AS\nWITH shared_names AS (\n{shared})\n{DEFINITIONS['tables'][table]['sql'].strip()}")
    return out


def details():
    """[(table, name, expression, comment)]"""
    out = []
    names = "|".join(sorted(STAR.values(), key=len, reverse=True))
    for name, d in DIMENSIONS.items():
        if d["group"] == "calendar":
            continue
        source = in_view(d["from"].replace("the_fact.", "fact_coverage_year."))
        out.append((re.search(rf"\b({names})\.", source)[1], name, source, meaning(name, d)))
    for kind, (_, _, day) in CALENDARS.items():
        table = f"{kind}_calendar"
        if kind != "coverage":
            out.append((table, f"{kind}_year", f"{table}.year", f"The calendar year of {day}."))
        for part, source, words in (("quarter", f"CONCAT('Q', {table}.quarter)", "The quarter, Q1 to Q4 of any year,"), ("month", f"{table}.month_name", "The name of the month, of any year,"),
                                    ("year_month", f"{table}.year_month", "Year and month together, for example 2019-06,")):
            out.append((table, f"{kind}_{part}", source, f"{words} of {day}."))
    return out


def numbers():
    """[(table or None, name, extra, expression, comment)]"""
    home = {name: STAR[rule["table"]] for name, rule in METRICS.items() if "table" in rule}

    def full(name):
        return f"{home[name]}.{name}"
    out = []
    for name, rule in METRICS.items():
        if "formula" in rule:
            left, sign, right = rule["formula"].split()      # nothing found is zero, and divided by zero is empty, as in our layer
            sql = f"COALESCE({full(left)}, 0) {sign} " + (f"NULLIF({full(right)}, 0)" if sign == "/" else f"COALESCE({full(right)}, 0)")
            out.append((None, name, "", sql, meaning(name, rule)))
            continue
        sql = in_view(rule["value"]).replace("COUNT(*)", f"COUNT({home[name]}.{DEFINITIONS['tables'][rule['table']]['key']})")
        latest = "NON ADDITIVE BY (coverage_year.coverage_year)" if "last_state" in rule else ""
        out.append((home[name], name, latest, sql, meaning(name, rule)))
    return out


def rules():
    return yaml.safe_load((HERE / "extras.yml").read_text(encoding="utf-8"))


def write(kind, values=None):
    """The CREATE statement. values: {detail: [every value]} for the extras."""
    more, pages, extra = kind != "plain", {}, rules()
    if more:
        pages = {p["title"]: p for p in json.loads((PART_7 / "ontology" / "pages.json").read_text(encoding="utf-8"))}

    def tail(name, comment):
        words = f" WITH SYNONYMS = ({', '.join(text(w) for w in pages[extra['synonyms'][name]]['synonyms'])})" if more and name in extra["synonyms"] else ""
        shown = f" SAMPLE_VALUES ({', '.join(text(v) for v in values[name])}) IS_ENUM" if more and name in extra["sample_values"] else ""
        return f"{words} COMMENT = {text(comment)}{shown}"
    tables, links = [], []
    for table, name in STAR.items():
        about = DEFINITIONS["tables"][table]
        source = f"{SCHEMA}.{OWN_SQL[name]}" if name in OWN_SQL else f"acme_star.{table}"
        unique = " UNIQUE (policy_key, coverage_start_date)" if name == "coverage_year" else ""
        tables.append(f"{name} AS {source} PRIMARY KEY ({about['key']}){unique} COMMENT = {text('One row is ' + about['one_row_is'] + '.')}")
    for kind_, (table, day, words) in CALENDARS.items():
        tables.append(f"{kind_}_calendar AS acme_star.dim_date PRIMARY KEY (calendar_date) COMMENT = {text('The calendar of ' + words + '.')}")
        links.append(f"{table} ({day}) REFERENCES {kind_}_calendar")
    links = ["policy (policy_holder_key) REFERENCES policy_holder", "policy (agent_key) REFERENCES agent", "policy (location_key) REFERENCES location", "coverage_year (policy_key) REFERENCES policy",
             "claim (policy_key, coverage_start_date) REFERENCES coverage_year (policy_key, coverage_start_date)", "claim (catastrophe_key) REFERENCES catastrophe",
             "claim_amount (claim_key) REFERENCES claim", "claim_amount (amount_type_key) REFERENCES amount_type"] + links

    def join(parts):
        return ",\n    ".join(parts)
    sql = [f"CREATE OR REPLACE SEMANTIC VIEW {VIEWS[kind]}", f"  TABLES (\n    {join(tables)})", f"  RELATIONSHIPS (\n    {join(links)})",
           f"  DIMENSIONS (\n    {join(f'{t}.{n} AS {s}{tail(n, c)}' for t, n, s, c in details())})",
           f"  METRICS (\n    {join((f'{t}.' if t else '') + n + (f' {x}' if x else '') + f' AS {s}{tail(n, c)}' for t, n, x, s, c in numbers())})",
           "  COMMENT = 'What our numbers mean. Premium, policies, claims and losses of an insurance company.'"]
    if more:
        def box(titles):
            return text(" ".join(f"{t}: {pages[t]['description']}" for t in titles))
        sql += [f"  AI_SQL_GENERATION {box(extra['how_to_write_sql'])}", f"  AI_QUESTION_CATEGORIZATION {box(extra['how_to_sort_questions'])}",
                "  AI_VERIFIED_QUERIES (\n    " + join(f"{n} AS (QUESTION {text(q['question'])} SQL {text(q['sql'].replace('{view}', VIEWS[kind]))})" for n, q in extra["verified_queries_from" if kind == "extras_from" else "verified_queries"].items()) + ")"]
    return "\n".join(sql)


def every_value(run):
    """All values of the details that get sample values, from the data itself."""
    return {name: [str(r[0]) for r in run(f"SELECT * FROM SEMANTIC_VIEW({VIEWS['plain']} DIMENSIONS {name}) ORDER BY 1")["rows"] if r[0] is not None] for name in rules()["sample_values"]}


def main():
    plain = write("plain")
    (HERE / "plain.sql").write_text(plain + ";\n", encoding="utf-8", newline="\n")
    if "--print" in sys.argv:
        return
    import snow
    if "--round-2" in sys.argv:
        return make("extras_from", write("extras_from", every_value(snow.run)), snow)
    snow.run(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA}")
    helpers = helper_views()
    (HERE / "helpers.sql").write_text(";\n\n".join(helpers) + ";\n", encoding="utf-8", newline="\n")
    for statement in helpers:
        snow.run(statement)
    make("plain", plain, snow)
    values = every_value(snow.run)
    for kind in ("extras", "extras_from"):
        make(kind, write(kind, values), snow)


def make(kind, statement, snow):
    """Creates one view and saves the statement and what Snowflake gives back."""
    (HERE / f"{kind}.sql").write_text(statement + ";\n", encoding="utf-8", newline="\n")
    snow.run(statement)
    (HERE / "ddl").mkdir(exist_ok=True)
    back = snow.run(f"SELECT GET_DDL('SEMANTIC_VIEW', '{VIEWS[kind]}', TRUE)")["rows"][0][0]
    (HERE / "ddl" / f"{kind}.sql").write_text(back + "\n", encoding="utf-8", newline="\n")
    print(f"{VIEWS[kind]}: created, {len(back):,} characters come back from Snowflake")


if __name__ == "__main__":
    main()
