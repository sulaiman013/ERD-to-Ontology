"""Writes the semantic model of Power BI from our metrics.yml. The file stays the source: change it there, run this again.

    python make_model.py             writes the TMDL files, creates or updates the three models in Fabric, saves what Fabric gives back in given-back/
    python make_model.py --print     only writes the files

plain    acme_model          every number and detail of metrics.yml with its meaning as description (setup view_from)
extras   acme_model_extras   the same, plus synonyms and a percent format (setups view_from_extras and view_from_ontology)
note     acme_model_note     plain, and one sentence more in the description of the calendar (setup view_note, the round of its own)

One model is enough here: it can start at three fact tables at once. The storage mode is Direct Lake on OneLake, so the model reads the tables of the
lakehouse and holds no copy. Every number is translated as it stands in metrics.yml (value, last_state, formula, and "split by everything").
What metrics.yml forbids stands in the description, as on the other platforms: "Not by claim details." Power BI does not stop it, see weak-points.md.
Ids of workspace and lakehouse go in while a model is sent and are saved nowhere here.
"""
import base64
import json
import re
import sys
from pathlib import Path

import yaml

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OURS = HERE.parent
sys.path[:0] = [str(OURS / "layer"), str(OURS)]
from engine import DIMENSIONS, METRICS

MODELS = {"plain": "acme_model", "extras": "acme_model_extras", "note": "acme_model_note"}
SOURCE = "OneLake"
# {table of the model: (schema, table in the lakehouse, what one row is)}
TABLES = {
    "policy": ("acme_parts", "policies", "One row is one policy, renewals included."),
    "policy_holder": ("acme_parts", "policy_holders", "One row is one real person who bought a policy."),
    "agent": ("acme_parts", "agents", "One row is one real person who sold a policy."),
    "place": ("acme_star", "dim_location", "One row is one place, a city or a street address in it."),
    "coverage_calendar": ("acme_parts", "calendar", "One row is one day. The calendar goes by the first day of the coverage year."),
    "coverage": ("acme_star", "fact_coverage_year", "One row is one year of cover within a policy."),
    "catastrophe": ("acme_star", "dim_catastrophe", "One row is one kind of catastrophe, or none."),
    "event_calendar": ("acme_parts", "calendar", "One row is one day. The calendar goes by the day it happened."),
    "opened_calendar": ("acme_parts", "calendar", "One row is one day. The calendar goes by the day the claim was opened."),
    "closed_calendar": ("acme_parts", "calendar", "One row is one day. The calendar goes by the day the claim was closed."),
    "claim": ("acme_parts", "claims", "One row is one claim."),
    "amount_type": ("acme_star", "dim_amount_type", "One row is one of the four kinds of claim amount."),
    "claim_amount": ("acme_star", "fact_claim_amount", "One row is one amount of one claim."),
}
IN_MODEL = {"dim_policy": "policy", "dim_policy_holder": "policy_holder", "dim_agent": "agent", "dim_location": "place", "dim_catastrophe": "catastrophe", "dim_amount_type": "amount_type",
            "fact_coverage_year": "coverage", "fact_claim": "claim", "fact_claim_amount": "claim_amount"}
# Without "rely on referential integrity" a Direct Lake model adds one empty row to every list of names, so VALUES(policy[policy_number]) had 3,001 rows
# (tried on 2026-12-27). ../data/test_star.py proves the keys. Only the closing day is really empty for some claims, those that are open.
# Many to one, one way: from the side of one row to the side of many. (many, column, one, column)
LINKS = [("coverage", "policy_key", "policy", "policy_key"), ("coverage", "policy_holder_key", "policy_holder", "policy_holder_key"), ("coverage", "agent_key", "agent", "agent_key"),
         ("coverage", "location_key", "place", "location_key"), ("coverage", "coverage_start_date", "coverage_calendar", "calendar_date"),
         ("claim", "coverage_year_key", "coverage", "coverage_year_key"), ("claim", "catastrophe_key", "catastrophe", "catastrophe_key"), ("claim", "event_date", "event_calendar", "calendar_date"),
         ("claim", "opened_date", "opened_calendar", "calendar_date"), ("claim", "closed_date", "closed_calendar", "calendar_date"),
         ("claim_amount", "claim_key", "claim", "claim_key"), ("claim_amount", "amount_type_key", "amount_type", "amount_type_key")]
DAYS = {"coverage": "the first day of the coverage year", "event": "the day it happened", "opened": "the day the claim was opened", "closed": "the day the claim was closed"}
# The same sentences as in ../../part-7/views/make_view.py, where the same things differ from our layer. The rule of the cover limit needs no other words here: DAX can say it as it is.
DIFFERENT = {
    "claims_by_event_date": ("on the calendar by the day it happened.", "by the day it happened. Split it by event_year, event_quarter, event_month or event_year_month."),
    "claims_by_opened_date": ("on the calendar by the day the claim was opened.", "by the day the claim was opened. Split it by opened_year, opened_quarter, opened_month or opened_year_month."),
    "claims_by_closed_date": ("on the calendar by the day the claim was closed.", "by the day the claim was closed. Split it by closed_year, closed_quarter, closed_month or closed_year_month."),
    "policy_holder_first_name": ("It needs policy_holder under group_by.", "Use it together with policy_holder."), "policy_holder_last_name": ("It needs policy_holder under group_by.", "Use it together with policy_holder."),
    "agent_first_name": ("It needs agent under group_by.", "Use it together with agent."), "agent_last_name": ("It needs agent under group_by.", "Use it together with agent."),
}
KINDS = {"number": "int64", "date": "dateTime"}
# Not to be used by a chatbot: keys and the bare amounts. {table: {column: type}}
HIDDEN = {
    "policy": {"policy_key": "int64", "whole_life_premium": "decimal"}, "policy_holder": {"policy_holder_key": "int64"}, "agent": {"agent_key": "int64"}, "place": {"location_key": "int64"},
    "coverage": {"coverage_year_key": "int64", "policy_key": "int64", "policy_holder_key": "int64", "agent_key": "int64", "location_key": "int64", "premium": "decimal", "coverage_limit": "decimal"},
    "catastrophe": {"catastrophe_key": "int64"}, "amount_type": {"amount_type_key": "int64"},
    "claim": {"claim_key": "int64", "coverage_year_key": "int64", "policy_key": "int64", "catastrophe_key": "int64", "days_to_close": "int64", "is_outside_coverage_dates": "boolean"},
    "claim_amount": {"claim_amount_key": "int64", "claim_key": "int64", "amount_type_key": "int64", "amount": "decimal"},
    **{f"{kind}_calendar": {"calendar_date": "dateTime"} for kind in DAYS},
}


def tidy(words):
    return re.sub(r"\s+", " ", words).strip()


def meaning(name, rule):
    said = tidy(rule["means"])
    if name in DIFFERENT:
        was, now = DIFFERENT[name]
        assert was in said, name
        said = said.replace(was, now)
    if name in METRICS:      # the same notes as on the page of our layer, see ../layer/describe.py
        said += f" It is {rule['formula']}." if "formula" in rule else ""
        said += " Not by claim details." if "because" in rule else ""
        said += " Do not add up its rows." if not rule.get("adds_up", True) else ""
    return said


def details():
    """[(table, column, type, column in the lakehouse, description)]"""
    out = []
    for name, d in DIMENSIONS.items():
        if d["group"] == "calendar":
            continue
        if name == "coverage_year":
            table, column = "coverage_calendar", "year"
        elif name == "outside_coverage_dates":        # worked out in ../data/4_parts.py with the words of metrics.yml
            table, column = "claim", name
        else:
            table, column = d["from"].replace("the_fact.", "fact_coverage_year.").split(".")
            table = IN_MODEL[table]
        out.append((table, name, KINDS.get(d.get("type"), "string"), column, meaning(name, d)))
    for kind, day in DAYS.items():
        table = f"{kind}_calendar"
        if kind != "coverage":
            out.append((table, f"{kind}_year", "int64", "year", f"The calendar year of {day}."))
        for part, words in (("quarter", "The quarter, Q1 to Q4 of any year,"), ("month", "The name of the month, of any year,"), ("year_month", "Year and month together, for example 2019-06,")):
            out.append((table, f"{kind}_{part}", "string", part, f"{words} of {day}."))
    return out


def in_dax(sql):
    """fact_claim.closed_date -> claim[closed_date]"""
    return re.sub(r"\b(\w+)\.(\w+)\b", lambda m: f"{IN_MODEL[m[1]]}[{m[2]}]", sql)


def numbers():
    """[(table, name, DAX, description)]"""
    out = []
    for name, rule in METRICS.items():
        if "formula" in rule:        # nothing found is zero, and divided by zero is empty, as in our layer
            left, sign, right = rule["formula"].split()
            out.append((next(t for t, n, *_ in out if n == left), name, f"DIVIDE([{left}] + 0, [{right}])" if sign == "/" else f"[{left}] {sign} [{right}]", meaning(name, rule)))
            continue
        table, value, more = IN_MODEL[rule["table"]], tidy(rule["value"]), []
        if m := re.fullmatch(r"COUNT\(DISTINCT ([\w.]+)\)", value):
            dax = f"DISTINCTCOUNT({in_dax(m[1])})"
        elif value == "COUNT(*)":
            dax = f"COUNTROWS({table})"
        elif m := re.fullmatch(r"COUNT_IF\(([\w.]+) = '(\w+)'\)", value):
            dax, more = f"COUNTROWS({table})", [f'KEEPFILTERS({in_dax(m[1])} = "{m[2]}")']
        elif m := re.fullmatch(r"COUNT_IF\(([\w.]+)\)", value):
            dax, more = f"COUNTROWS({table})", [f"KEEPFILTERS({in_dax(m[1])} = TRUE())"]
        elif m := re.fullmatch(r"SUM\(CASE WHEN ([\w.]+) = '([\w ]+)' THEN ([\w.]+) END\)", value):
            dax, more = f"SUM({in_dax(m[3])})", [f'KEEPFILTERS({in_dax(m[1])} = "{m[2]}")']
        elif m := re.fullmatch(r"(SUM|AVG|COUNT)\(([\w.]+)\)", value):
            dax = f"{'AVERAGE' if m[1] == 'AVG' else m[1]}({in_dax(m[2])})"
        else:
            raise ValueError(f"{name}: no rule for {value}")
        # A relationship filters from one to many. "Split by everything" also asks the other way: the policies that have such a claim.
        if table == "policy":
            more.append("CROSSFILTER(coverage[policy_key], policy[policy_key], BOTH)")
        if rule["split_by"] == "everything" and table == "coverage":
            more.append("CROSSFILTER(claim[coverage_year_key], coverage[coverage_year_key], BOTH)")
        if rule["split_by"] == "everything" and table in ("coverage", "claim"):
            more.append("CROSSFILTER(claim_amount[claim_key], claim[claim_key], BOTH)")
        before = ""
        if "last_state" in rule:
            first, last = map(in_dax, rule["last_state"])
            before, more = f"VAR last_first_day = MAX({first}) RETURN ", [*more, f"KEEPFILTERS({last} >= last_first_day)"]
        out.append((table, name, before + (f"CALCULATE({', '.join([dax, *more])})" if more else dax), meaning(name, rule)))
    return out


def note():
    """The sentence of the round of its own: the second one of the description of the calendar table, word for word."""
    said = json.loads((OURS / "descriptions" / "descriptions.json").read_text(encoding="utf-8"))["dim_date"]["description"].split(". ", 1)[1]
    assert said == "It reaches further than the data: the last events and claims are from the end of December 2024."
    return said


def synonyms(columns, measures, extra):
    """The linguistic schema of the model: the other names of a number or a detail."""
    pages = {p["title"]: p for p in json.loads((OURS / "ontology" / "pages.json").read_text(encoding="utf-8"))}
    place = {n: t for t, n, *_ in columns} | {n: t for t, n, *_ in measures}
    entities = {name: {"Definition": {"Binding": {"ConceptualEntity": place[name], "ConceptualProperty": name}}, "State": "Authored",
                       "Terms": [{word: {"State": "Authored"}} for word in dict.fromkeys([name.replace("_", " "), *(s.lower() for s in pages[page]["synonyms"])])]} for name, page in extra["synonyms"].items()}
    text = json.dumps({"Version": "1.0.0", "Language": "en-US", "Entities": entities}, indent=2, ensure_ascii=False)
    return "cultureInfo en-US\n\n\tlinguisticMetadata =\n" + "\n".join("\t\t\t" + line for line in text.splitlines()) + "\n\t\tcontentType: json\n"


def write(kind):
    """The definition as {path: text}, in TMDL."""
    extra = yaml.safe_load((HERE / "extras.yml").read_text(encoding="utf-8")) if kind == "extras" else {"formats": {}}
    columns, measures, out = details(), numbers(), {}
    for table, (schema, source, row) in TABLES.items():
        lines = [f"/// {row}{' ' + note() if kind == 'note' and table == 'coverage_calendar' else ''}", f"table {table}", ""]
        for t, name, dax, words in measures:
            if t == table:
                lines += [f"\t/// {words}", f"\tmeasure {name} = {dax}", *([f"\t\tformatString: {extra['formats'][name]}"] if name in extra["formats"] else []), ""]
        for t, name, kind_, column, words in columns:
            if t == table:
                lines += [f"\t/// {words}", f"\tcolumn {name}", f"\t\tdataType: {kind_}", *(["\t\tformatString: yyyy-mm-dd"] if kind_ == "dateTime" else []), "\t\tsummarizeBy: none", f"\t\tsourceColumn: {column}", ""]
        for name, kind_ in HIDDEN[table].items():
            if not any(t == table and n == name for t, n, *_ in columns):
                lines += [f"\tcolumn {name}", f"\t\tdataType: {kind_}", "\t\tisHidden", "\t\tsummarizeBy: none", f"\t\tsourceColumn: {name}", ""]
        lines += [f"\tpartition {table} = entity", "\t\tmode: directLake", "\t\tsource", f"\t\t\tentityName: {source}", f"\t\t\tschemaName: {schema}", f"\t\t\texpressionSource: {SOURCE}", ""]
        out[f"definition/tables/{table}.tmdl"] = "\n".join(lines)
    out["definition/relationships.tmdl"] = "\n".join(f"relationship {many}_{column}\n\tfromColumn: {many}.{column}\n\ttoColumn: {one}.{key}\n" + ("" if column == "closed_date" else "\trelyOnReferentialIntegrity\n") for many, column, one, key in LINKS)
    out["definition/expressions.tmdl"] = f'expression {SOURCE} =\n\t\tlet\n\t\t    Source = AzureStorage.DataLake("https://onelake.dfs.fabric.microsoft.com/<workspace>/<lakehouse>", [HierarchicalNavigation=true])\n\t\tin\n\t\t    Source\n'
    out["definition/model.tmdl"] = "/// What our numbers mean.\nmodel Model\n\tculture: en-US\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n\tdiscourageImplicitMeasures\n\n" + "".join(f"ref table {t}\n" for t in TABLES) + ("\nref cultureInfo en-US\n" if kind == "extras" else "")
    out["definition/database.tmdl"] = "database\n\tcompatibilityLevel: 1604\n"
    out["definition.pbism"] = json.dumps({"version": "4.2", "settings": {}}, indent=2)
    if kind == "extras":
        out["definition/cultures/en-US.tmdl"] = synonyms(columns, measures, extra)
    return out


def send(kind):
    """Creates the model or puts the new definition in its place, then lets it look at the tables ("framing"). No data is copied."""
    import fabric
    where, name = f"{fabric.FABRIC}workspaces/{fabric.workspace()}/", MODELS[kind]
    fill = lambda text: text.replace("<workspace>", fabric.workspace()).replace("<lakehouse>", fabric.item(fabric.LAKEHOUSE, "Lakehouse"))
    definition = {"parts": [{"path": p, "payloadType": "InlineBase64", "payload": base64.b64encode(fill(t).encode("utf-8")).decode()} for p, t in write(kind).items()]}
    there = fabric.item(name, "SemanticModel")
    if there:
        fabric.operation(fabric.call("POST", f"{where}semanticModels/{there}/updateDefinition", {"definition": definition}))
    else:
        fabric.operation(fabric.call("POST", f"{where}semanticModels", {"displayName": name, "definition": definition}))
    fabric.call("POST", f"{fabric.POWERBI}groups/{fabric.workspace()}/datasets/{fabric.item(name, 'SemanticModel')}/refreshes", {"type": "full"})


def read_back(kind):
    """The definition as Fabric gives it back, in TMDL: tables, relationships and synonyms, in the order of TABLES. The address of the lakehouse stays out."""
    import fabric
    answer = fabric.call("POST", f"{fabric.FABRIC}workspaces/{fabric.workspace()}/semanticModels/{fabric.item(MODELS[kind], 'SemanticModel')}/getDefinition?format=TMDL", {})
    parts = {p["path"]: base64.b64decode(p["payload"]).decode("utf-8").replace("\r\n", "\n").strip() for p in fabric.operation(answer)["definition"]["parts"]}
    wanted = [f"definition/tables/{t}.tmdl" for t in TABLES] + ["definition/relationships.tmdl"] + [p for p in parts if "/cultures/" in p and kind == "extras"]
    return "\n\n".join(parts[p] for p in wanted)


def main():
    for kind in MODELS:
        for path, text in write(kind).items():
            place = HERE / kind / path.removeprefix("definition/")
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_text(text, encoding="utf-8", newline="\n")
    if "--print" in sys.argv:
        return
    for kind in MODELS:
        send(kind)
        back = read_back(kind)
        (HERE / "given-back").mkdir(exist_ok=True)
        (HERE / "given-back" / f"{kind}.tmdl").write_text(back + "\n", encoding="utf-8", newline="\n")
        print(f"{MODELS[kind]}: {len(numbers())} numbers, {len(details())} details, {len(back):,} characters come back from Fabric")


if __name__ == "__main__":
    main()
