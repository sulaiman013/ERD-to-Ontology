"""Writes the metric views of Databricks from our metrics.yml. The file stays the source: change it there, run this again.

    python make_view.py              writes the YAML files, creates all six metric views, saves what Databricks gives back in ddl/
    python make_view.py --print      only writes the files
    python make_view.py --note       the three views of round 4, in a schema of their own. Only after the twelve setups have been asked

note     schema acme_view_note: plain, and one sentence more in the comment of coverage_year_month (setup view_note, round 4)
plain    schema acme_view: every number and detail of metrics.yml with its meaning as comment, and the repair of the cover limit (setup view_from)
extras   schema acme_view_extras: the same, plus synonyms, display names and formats (setups view_from_extras and view_from_ontology)

Why three views and not one, as on Snowflake: a metric view has one source, and "Fields can't reference a one-to-many join"
(https://docs.databricks.com/aws/en/uc-semantics/metric-views/joins). So nothing can be split by a detail of a claim in a view that starts at
the coverage year. Each view here starts at one of the three fact tables, and holds every detail that can be reached from it, many to one.
A number stands in the view of its own fact table and in the views of coarser ones, joined one to many. A count of claims also stands in the
finest view, as a distinct count. SKIPPED says what stands nowhere, and why.
Only finished features are used. Left out because they are Beta: relationships between metric views, query-time joins.
"""
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
OURS = HERE.parent
sys.path[:0] = [str(OURS / "layer"), str(OURS)]
from engine import DEFINITIONS, DIMENSIONS, METRICS

SCHEMAS = {"plain": "acme_view", "extras": "acme_view_extras"}
PARTS = "acme_parts"
NOTE = "acme_view_note"        # not in SCHEMAS, so that the twelve setups and their fingerprints know nothing of it
TABLES = DEFINITIONS["tables"]
CALENDARS = {"coverage": ("fact_coverage_year", "coverage_start_date", "the first day of the coverage year"), "event": ("fact_claim", "event_date", "the day it happened"),
             "opened": ("fact_claim", "opened_date", "the day the claim was opened"), "closed": ("fact_claim", "closed_date", "the day the claim was closed")}
OWN_SQL = {"dim_policy": "policies", "dim_policy_holder": "policy_holders", "dim_agent": "agents"}      # the tables that metrics.yml builds with its own SQL
# From coarse to fine. finer: the facts that are joined one to many, so that their numbers can stand here too.
VIEWS = {
    "insurance": {"fact": "fact_coverage_year", "finer": ["fact_claim", "fact_claim_amount"], "about": "All numbers by policy, people, place and coverage year: premium, cover, policies, claims, losses and loss ratio."},
    "claims": {"fact": "fact_claim", "finer": ["fact_claim_amount"], "about": "The numbers on claims, also by the details of a claim: catastrophe, status, and the days it happened, was opened and was closed."},
    "claim_amounts": {"fact": "fact_claim_amount", "finer": [], "about": "The losses, also by type of amount: loss or expense, paid or reserved."},
}
SKIPPED = {
    "claims": {"policy_count": "here it could only count the policies that have a claim, and policies_with_claims does that", "coverage_year_count": "here it could only count the years that have a claim"},
    "claim_amounts": {"policy_count": "as in claims", "coverage_year_count": "as in claims", "average_days_to_close": "a claim has several amounts, so it would count several times"},
}

# The same sentences as in ../../part-7/views/make_view.py, because the same things differ from our layer.
DIFFERENT = {
    "total_coverage_limit": ("each group shows its last state.", "each group shows its latest coverage year. For the cover on one day, take the coverage years that hold on that day, split them by policy_number and add up the rows."),
    "claims_by_event_date": ("on the calendar by the day it happened.", "by the day it happened. Split it by event_year, event_quarter, event_month or event_year_month."),
    "claims_by_opened_date": ("on the calendar by the day the claim was opened.", "by the day the claim was opened. Split it by opened_year, opened_quarter, opened_month or opened_year_month."),
    "claims_by_closed_date": ("on the calendar by the day the claim was closed.", "by the day the claim was closed. Split it by closed_year, closed_quarter, closed_month or closed_year_month."),
    "policy_holder_first_name": ("It needs policy_holder under group_by.", "Use it together with policy_holder."), "policy_holder_last_name": ("It needs policy_holder under group_by.", "Use it together with policy_holder."),
    "agent_first_name": ("It needs agent under group_by.", "Use it together with agent."), "agent_last_name": ("It needs agent under group_by.", "Use it together with agent."),
}
# Three sentences of metrics.yml speak of a split that only one of the three views has. {view: {number: (was, now)}}
ELSEWHERE = {
    "insurance": {"policy_count": ("Split by a detail of a claim, it is the policies that have such a claim.", "For a detail of a claim, take policies_with_claims in the view claims."),
                  "coverage_year_count": ("Split by a detail of a claim, it is the years that have such a claim.", "It cannot be split by a detail of a claim."),
                  "claim_count": ("Split by type of amount, a claim counts once under each type it has.", "The view claims splits it by the details of a claim, the view claim_amounts by type of amount.")},
    "claims": {"claim_count": ("Split by type of amount, a claim counts once under each type it has.", "The view claim_amounts splits it by type of amount.")},
}


def tidy(words):
    return re.sub(r"\s+", " ", words).strip()


def in_view(sql, fact):
    """The joins are called like the star tables. A join must not have the name of a field: a field called agent hides a join called agent."""
    return tidy(re.sub(rf"\b{fact}\.", "source.", sql))


def meaning(name, rule, view=None):
    said = tidy(rule["means"])
    if name in ELSEWHERE.get(view, {}):
        was, now = ELSEWHERE[view][name]
        assert was in said, name
        said = said.replace(was, now)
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
    """The tables that metrics.yml builds itself, as plain views. And the amounts with their type, because below a one-to-many join nothing can be joined many to one."""
    shared = TABLES["shared_names"]["sql"].strip()
    out = {"policies": TABLES["dim_policy"]["sql"].strip()}
    for table in ("dim_policy_holder", "dim_agent"):
        out[OWN_SQL[table]] = f"WITH shared_names AS (\n{shared})\n{TABLES[table]['sql'].strip()}"
    out["amounts"] = "SELECT amount.*, kind.amount_type, kind.paid_or_reserved, kind.loss_or_expense\nFROM acme_star.fact_claim_amount AS amount\nJOIN acme_star.dim_amount_type AS kind ON kind.amount_type_key = amount.amount_type_key"
    return {name: f"CREATE OR REPLACE VIEW {PARTS}.{name} AS\n{sql}" for name, sql in out.items()}


def place_of(table):
    return f"acme.{PARTS}.{OWN_SQL[table]}" if table in OWN_SQL else f"acme.acme_star.{table}"


def joins(view):
    fact, out = VIEWS[view]["fact"], []
    for table, keys in TABLES[fact]["belongs_to"].items():
        keys = [keys] if isinstance(keys, str) else keys
        out.append({"name": table, "source": place_of(table), "on": " AND ".join(f"source.{k} = {table}.{k}" for k in keys), "rely": {"at_most_one_match": True}})
    for kind, (table, day, _) in CALENDARS.items():
        if table == fact or kind == "coverage":
            out.append({"name": f"{kind}_calendar", "source": "acme.acme_star.dim_date", "on": f"source.{day} = {kind}_calendar.calendar_date", "rely": {"at_most_one_match": True}})
    for table in VIEWS[view]["finer"]:
        keys = TABLES[table]["belongs_to"][fact]
        keys = [keys] if isinstance(keys, str) else keys
        source = f"acme.{PARTS}.amounts" if table == "fact_claim_amount" else place_of(table)
        out.append({"name": table, "source": source, "on": " AND ".join(f"source.{k} = {table}.{k}" for k in keys), "cardinality": "one_to_many", "rely": {"at_most_one_match": True}})
    return out


def details(view):
    """[(name, expression, comment)]"""
    fact, out = VIEWS[view]["fact"], []
    reach = {fact, *TABLES[fact]["belongs_to"]}
    for name, d in DIMENSIONS.items():
        if d["group"] == "calendar":
            continue
        sql = d["from"].replace("the_fact.", f"{fact}.")
        if {t for t in TABLES if re.search(rf"\b{t}\b", sql)} <= reach:
            out.append((name, in_view(sql, fact), meaning(name, d)))
    for kind, (table, _, day) in CALENDARS.items():
        if table != fact and kind != "coverage":
            continue
        c = f"{kind}_calendar"
        if kind != "coverage":
            out.append((f"{kind}_year", f"{c}.year", f"The calendar year of {day}."))
        for part, sql, words in (("quarter", f"CONCAT('Q', {c}.quarter)", "The quarter, Q1 to Q4 of any year,"), ("month", f"{c}.month_name", "The name of the month, of any year,"), ("year_month", f"{c}.year_month", "Year and month together, for example 2019-06,")):
            out.append((f"{kind}_{part}", sql, f"{words} of {day}."))
    return out


def numbers(view):
    """[(name, expression, comment, more)]"""
    fact, finer, out, have = VIEWS[view]["fact"], VIEWS[view]["finer"], [], set()
    for name, rule in METRICS.items():
        if name in SKIPPED.get(view, {}):
            continue
        if "formula" in rule:
            left, sign, right = rule["formula"].split()      # nothing found is zero, and divided by zero is empty, as in our layer
            if {left, right} <= have:
                sql = f"COALESCE(MEASURE({left}), 0) {sign} " + (f"NULLIF(MEASURE({right}), 0)" if sign == "/" else f"COALESCE(MEASURE({right}), 0)")
                out.append((name, sql, meaning(name, rule, view), {}))
                have.add(name)
            continue
        table, value, more = rule["table"], tidy(rule["value"]), {}
        if name == "average_policy_size":        # one row for each policy, then the average: a finer level of detail
            if view != "insurance":
                continue
            value, more = "MAX(dim_policy.whole_life_premium)", {"partition": {"include": ["policy_number"], "outer_aggregate": "AVG"}}
        elif "date" in rule and table != fact:      # its calendar can only be joined to the claim itself
            continue
        elif table != fact and table not in finer:
            if not (fact == "fact_claim_amount" and table == "fact_claim" and value.startswith("COUNT")):
                continue
            key = f"{fact}.{TABLES[table]['key']}"       # a claim has several amounts here
            value = f"COUNT(DISTINCT {key})" if value == "COUNT(*)" else re.sub(r"^COUNT_IF\((.*)\)$", rf"COUNT(DISTINCT CASE WHEN \1 THEN {key} END)", value).replace("fact_claim.policy_key", f"{fact}.policy_key")
        elif value == "COUNT(*)":
            value = f"COUNT({table}.{TABLES[table]['key']})"
        elif value.startswith("COUNT_IF") and table != fact:
            value = re.sub(r"^COUNT_IF\((.*)\)$", rf"COUNT(CASE WHEN \1 THEN {table}.{TABLES[table]['key']} END)", value)
        if "last_state" in rule:
            more = {"window": [{"order": "coverage_year", "range": "current", "semiadditive": "last"}]}
        if table == "fact_claim_amount" and table != fact:      # the type stands next to the amount
            value = value.replace("dim_amount_type.", "fact_claim_amount.")
        out.append((name, in_view(value, fact), meaning(name, rule, view), more))
        have.add(name)
    return out


def note():
    """The sentence of round 4: the second one of the description of the calendar table, word for word but for its first word. Behind the comment of
    coverage_year_month "It" would mean the month or the coverage year, so it says "The calendar". A join, which is what the calendar is here, cannot carry a comment."""
    said = json.loads((OURS / "descriptions" / "descriptions.json").read_text(encoding="utf-8"))["dim_date"]["description"].split(". ", 1)[1]
    assert said == "It reaches further than the data: the last events and claims are from the end of December 2024."
    return "The calendar" + said.removeprefix("It")


def write(view, kind):
    """The definition as YAML."""
    extra = yaml.safe_load((HERE / "extras.yml").read_text(encoding="utf-8"))
    pages = {p["title"]: p for p in json.loads((OURS / "ontology" / "pages.json").read_text(encoding="utf-8"))}

    def one(name, sql, comment, more=None):
        out = {"name": name, "expr": sql, "comment": f"{comment} {note()}" if kind == "note" and name == "coverage_year_month" else comment, **(more or {})}
        if kind == "extras":
            out["display_name"] = name.replace("_", " ").capitalize()
            if name in extra["formats"]:
                out["format"] = extra["formats"][name]
            if name in extra["synonyms"]:
                out["synonyms"] = pages[extra["synonyms"][name]]["synonyms"][:extra["most_synonyms"]]
        return out
    fact = VIEWS[view]["fact"]
    about = {"version": 1.1, "comment": f"What our numbers mean. {VIEWS[view]['about']} One row behind it is {TABLES[fact]['one_row_is']}.", "source": place_of(fact), "joins": joins(view),
             "fields": [one(*d) for d in details(view)], "measures": [one(*n) for n in numbers(view)]}
    return yaml.safe_dump(about, sort_keys=False, allow_unicode=True, width=1000)


def create(view, kind, schema=None):
    return f"CREATE OR REPLACE VIEW {schema or SCHEMAS[kind]}.{view} WITH METRICS LANGUAGE YAML AS\n$$\n{write(view, kind)}$$"


def read_back(view, kind, run, schema=None):
    """The definition as Databricks gives it back: "The complete YAML definition is shown in the View Text field"
    (https://docs.databricks.com/aws/en/uc-semantics/metric-views/query#view-metric-view-definition-and-metadata)."""
    return next(r[1] for r in run(f"DESCRIBE TABLE EXTENDED {schema or SCHEMAS[kind]}.{view}")["rows"] if r[0] == "View Text").strip()


def make_note(schema=NOTE, run=None):
    """The three views of round 4. Gives back what Databricks gives back."""
    if run is None:
        import dbx
        run = dbx.run
    run(f"CREATE SCHEMA IF NOT EXISTS {schema}")
    for view in VIEWS:
        run(create(view, "note", schema))
    return {view: read_back(view, "note", run, schema) for view in VIEWS}


def main():
    if "--note" in sys.argv:
        for view, back in make_note().items():
            print(f"{NOTE}.{view}: created, {len(back):,} characters come back from Databricks")
        return
    helpers = helper_views()
    (HERE / "helpers.sql").write_text(";\n\n".join(helpers.values()) + ";\n", encoding="utf-8", newline="\n")
    for kind in SCHEMAS:
        for view in VIEWS:
            (HERE / kind).mkdir(exist_ok=True)
            (HERE / kind / f"{view}.yml").write_text(write(view, kind), encoding="utf-8", newline="\n")
    if "--print" in sys.argv:
        return
    import dbx
    for schema in (PARTS, *SCHEMAS.values()):
        dbx.run(f"CREATE SCHEMA IF NOT EXISTS {schema}")
    for statement in helpers.values():
        dbx.run(statement)
    for kind in SCHEMAS:
        for view in VIEWS:
            dbx.run(create(view, kind))
            back = read_back(view, kind, dbx.run)
            (HERE / "ddl" / kind).mkdir(parents=True, exist_ok=True)
            (HERE / "ddl" / kind / f"{view}.yml").write_text(back + "\n", encoding="utf-8", newline="\n")
            print(f"{SCHEMAS[kind]}.{view}: created, {len(numbers(view))} numbers, {len(details(view))} details, {len(back):,} characters come back from Databricks")


if __name__ == "__main__":
    main()
