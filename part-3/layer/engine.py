"""The engine of the semantic layer: a request goes in, checked numbers come out.

    python engine.py '{"metrics": ["loss_ratio"], "group_by": ["year"]}'
    python engine.py --sql '{"metrics": ["loss_ratio"], "group_by": ["year"]}'

What the numbers mean is in metrics.yml. This file only checks, writes SQL and runs it.
"""
import datetime
import decimal
import difflib
import json
import math
import operator
import re
import sys
from pathlib import Path

import duckdb
import yaml

HERE = Path(__file__).resolve().parent
DATABASE = HERE.parent.parent / "data" / "pilot.duckdb"

DEFINITIONS = yaml.safe_load((HERE / "metrics.yml").read_text(encoding="utf-8"))
METRICS = DEFINITIONS["metrics"]
SPLITS = DEFINITIONS["splits"]
DATES = DEFINITIONS["dates"]
TABLES = DEFINITIONS["tables"]
DIMENSIONS = {name: {**dimension, "group": group}
              for group, members in DEFINITIONS["dimensions"].items()
              for name, dimension in members.items()}

USUAL_DATE = DATES["coverage start"]["from"]

# Each operator in SQL, and the same test in Python.
OPERATORS = {
    "=": ("=", operator.eq), "!=": ("IS DISTINCT FROM", operator.ne),
    "in": ("=", operator.eq), "not in": ("IS DISTINCT FROM", operator.ne),
    ">": (">", operator.gt), ">=": (">=", operator.ge),
    "<": ("<", operator.lt), "<=": ("<=", operator.le),
}
EXACT = ["=", "!=", "in", "not in"]


class Refused(Exception):
    """The layer will not answer. It says why, and what to ask instead if there is something."""

    def __init__(self, reason, instead=None):
        super().__init__(f"{reason} {instead}" if instead else reason)
        self.reason = reason
        self.instead = instead


def answer(request):
    """Check the request, write the SQL, run it."""
    ask = read_request(request)
    check_names(ask)
    check_meaning(ask)
    with open_database() as database:
        values = check_values(ask, database)
        sql = write_sql(ask, values)
        found = database.execute(sql, values)
        return {"sql": sql,
                "columns": [column[0] for column in found.description],
                "rows": [[plain(value) for value in row] for row in found.fetchall()]}


def open_database():
    """Read only, so no request can ever change the data."""
    database = duckdb.connect(str(DATABASE), read_only=True)
    # DuckDB 1.5.5 can mix up two uses of the same subquery. This switches that step off.
    database.execute("SET disabled_optimizers = 'common_subplan'")
    return database


# ------------------------------------------------------------- 1. check the request

def read_request(request):
    """Does it have the right parts? A part we do not know is refused, never skipped."""
    parts = {"metrics": [], "group_by": [], "filters": [], "order": [], "limit": None}
    if not isinstance(request, dict) or set(request) - set(parts):
        raise Refused(f"A request can only have these parts: {', '.join(parts)}.")
    ask = {**parts, **{part: value for part, value in request.items() if value is not None}}
    for part in ["metrics", "group_by"]:
        if not isinstance(ask[part], list) or not all(isinstance(one, str) for one in ask[part]):
            raise Refused(f"What you write under {part} has to be a list of names.")
    for part, keys in {"filters": ["field", "operator", "value"],
                       "order": ["field", "direction"]}.items():
        if not isinstance(ask[part], list) or not all(
                isinstance(one, dict) and sorted(one) == sorted(keys) for one in ask[part]):
            raise Refused(f"Under {part}, each item needs exactly: {', '.join(keys)}.")
    names = ask["metrics"] + ask["group_by"]
    if not names:
        raise Refused("The request asks for nothing.", "Name at least one metric.")
    if len(set(names)) < len(names):
        raise Refused("The request names the same thing twice.", "Name everything once.")
    if ask["limit"] is not None:
        if type(ask["limit"]) is not int or ask["limit"] < 1:
            raise Refused("The limit has to be a whole number, 1 or more.")
        if not ask["order"]:
            raise Refused(f"The first {ask['limit']} of what? A limit needs an order.",
                          "Say under order what to sort by.")
    return ask


def check_names(ask):
    """Is every name in metrics.yml, and used in the right place?"""
    for name in ask["metrics"]:
        find(name, METRICS, "metric")
    for name in ask["group_by"]:
        find(name, DIMENSIONS, "dimension")
    for item in ask["filters"]:
        name = item["field"]
        find(name, {**DIMENSIONS, **METRICS}, "metric or dimension")
        if item["operator"] not in list(OPERATORS):
            raise Refused(f"There is no operator {item['operator']}.",
                          f"Use one of: {', '.join(OPERATORS)}.")
        if name in METRICS and (name not in ask["metrics"] or not ask["group_by"]):
            raise Refused(f"A filter on {words(name)} is a test for each row of the answer.",
                          f"Add {name} to metrics, and say under group_by what one row is.")
    for item in ask["order"]:
        if item["field"] not in ask["metrics"] + ask["group_by"]:
            raise Refused(f"The answer has no {item['field']}, so it cannot be sorted by it.",
                          "Sort by a name that is under metrics or group_by.")
        if item["direction"] not in ["asc", "desc"]:
            raise Refused("The direction is asc (smallest first) or desc (largest first).")


def find(name, known, kind):
    if name in list(known):
        return
    if name in list(METRICS) + list(DIMENSIONS):
        place = "metrics" if name in METRICS else "group_by or filters"
        raise Refused(f"{name} is not a {kind}.", f"Write it under {place}.")
    close = difflib.get_close_matches(str(name), known, n=3)
    raise Refused(f"There is no {kind} called {name}. We have not agreed on a meaning for it.",
                  f"The closest names are: {', '.join(close)}." if close else None)


def check_meaning(ask):
    """May these metrics be split and filtered by these dimensions?"""
    for name in used_dimensions(ask):
        dimension = DIMENSIONS[name]
        how = "split" if name in ask["group_by"] else "filtered"
        for metric in ask["metrics"]:
            rule = METRICS[metric]
            if dimension["group"] not in SPLITS[rule["split_by"]]:
                raise Refused(f"{words(metric).capitalize()} cannot be {how} by {words(name)}. "
                              f"{rule['because']}",
                              f"Ask for {rule['instead']} {how} by {name}.")
        if dimension.get("only_with", name) not in ask["group_by"] + [name]:
            raise Refused(f"The {words(name)} alone does not say who it is. {dimension['because']}",
                          f"Add {dimension['only_with']} to group_by.")


def check_values(ask, database):
    """Is every value in the data? The values are returned apart from the SQL."""
    values = {}
    ask["filters"] = [dict(item) for item in ask["filters"]]     # leave the request as it came
    for item in ask["filters"]:
        name, sign, given = item["field"], item["operator"], item["value"]
        dimension = DIMENSIONS.get(name, {"type": "number"})     # a metric is a number
        kind = dimension.get("type", "text")
        if (sign in ["in", "not in"]) != isinstance(given, list) or given == []:
            raise Refused(f"The filter on {words(name)} needs a list of values for in and not in, "
                          "and one single value for every other operator.")
        if kind == "text" and sign not in EXACT and not dimension.get("in_order"):
            raise Refused(f"The {words(name)} is text. It cannot be more or less than something.",
                          f"Use one of: {', '.join(EXACT)}.")
        item["markers"] = []
        for value in given if isinstance(given, list) else [given]:
            value = read_value(name, value, kind)
            if name in DIMENSIONS:
                check_exists(ask, name, sign if kind != "text" else "=", value, database)
            values[f"value_{len(values) + 1}"] = value
            item["markers"].append(f"$value_{len(values)}")
    return values


def read_value(name, value, kind):
    """Read a value as a number, a date or a text."""
    try:
        if kind == "text" and isinstance(value, (str, int)):
            return str(value)
        if kind == "date":
            return datetime.date.fromisoformat(value)
        if kind == "number" and not isinstance(value, bool) and math.isfinite(float(value)):
            number = float(value)
            return int(number) if number.is_integer() else number
    except (ValueError, TypeError):
        pass
    example = {"number": "a number, such as 2019", "date": "a day, such as 2019-06-30"}
    raise Refused(f"The filter on {words(name)} needs {example.get(kind, 'a text')}. "
                  f"It got {json.dumps(value)}.")


def check_exists(ask, name, sign, value, database):
    """Refuse a value that is not in the data, and show what is."""
    dates, existing = dates_in_use(ask), set()
    for the_date in dates:
        source = from_dimension(name, the_date)
        table = tables_in(source)[0]
        found = database.execute(f"{with_tables([table])}\nSELECT DISTINCT {source} FROM {table}")
        existing |= {row[0] for row in found.fetchall()}
    existing = sorted(existing - {None})
    test = operator.eq if sign in EXACT else OPERATORS[sign][1]
    if any(test(one, value) for one in existing):
        return
    reason = (f"There is no {words(name)} {value} in the data." if sign in EXACT
              else f"No {words(name)} in the data is {sign} {value}.")
    if DIMENSIONS[name]["group"] == "calendar":
        days = [date["means"] for date in DATES.values() if date["from"] in dates]
        reason += f" The calendar goes by {' and '.join(days)} here."
    if not isinstance(value, str) or DIMENSIONS[name].get("in_order"):
        raise Refused(reason, f"The data has {existing[0]} to {existing[-1]}.")
    close = [one for one in existing if value.lower() in one.lower()]
    close = close or difflib.get_close_matches(value, existing, n=5)
    if close:
        more = f" There are {len(close) - 5} more." if len(close) > 5 else ""
        raise Refused(reason, f"Did you mean {' or '.join(close[:5])}?{more}")
    raise Refused(reason, f"The data has: {', '.join(existing)}." if len(existing) < 20 else None)


# ---------------------------------------------------------------- 2. write the SQL

def write_sql(ask, values):
    """Add up each metric on its own table first, and only then join the results."""
    steps = [f"every_group AS (\n{list_groups(ask)}\n)"]
    columns = [f"every_group.{name}" for name in ask["group_by"]]
    joins = []
    for (table, the_date), names in batches(ask).items():
        step = f"{table if the_date == USUAL_DATE else names[0]}_added_up"
        steps.append(f"{step} AS (\n{add_up(table, the_date, names, ask)}\n)")
        same_group = [f"{step}.{name} IS NOT DISTINCT FROM every_group.{name}"
                      for name in ask["group_by"]]
        joins.append(f"  LEFT JOIN {step} ON {' AND '.join(same_group) or 'TRUE'}")
        for name in names:
            # Nothing found is zero for a sum or a count. An average of nothing stays empty.
            average = METRICS[name]["value"].startswith("AVG")
            columns.append(f"{step}.{name}" if average else f"COALESCE({step}.{name}, 0) AS {name}")
    steps.append("together AS (\n  SELECT " + ",\n         ".join(columns)
                 + "\n  FROM every_group\n" + "\n".join(joins) + "\n)")

    last = ["SELECT " + ", ".join(ask["group_by"] + [with_formula(one) for one in ask["metrics"]]),
            "FROM together"]
    tests = [condition(item, item["field"]) for item in ask["filters"] if item["field"] in METRICS]
    if tests:
        last.append("WHERE " + " AND ".join(tests))
    # The groups are sorted last, so that equal rows always come in the same order.
    order = ask["order"] + [{"field": name, "direction": "asc"} for name in ask["group_by"]]
    if order:
        last.append("ORDER BY " + ", ".join(
            f"{DIMENSIONS.get(one['field'], {}).get('sort_by', one['field'])} "
            f"{one['direction'].upper()} NULLS LAST" for one in order))
    if ask["limit"]:
        last.append(f"LIMIT {ask['limit']}")

    # For the reader only. json.dumps keeps a value on its line, so it cannot leave the comment.
    notes = [f"-- ${marker} is {json.dumps(str(value))}" for marker, value in values.items()]
    body = ",\n".join(steps)
    return "\n".join(notes + [with_tables(tables_in(body)) + ",", body] + last)


def batches(ask):
    """Metrics on the same table and the same date are added up together."""
    found = {}
    for name in parts_of(ask["metrics"]):
        rule = METRICS[name]
        own_date = DATES[rule.get("date", "coverage start")]["from"]
        the_date = own_date if uses_calendar(ask) else USUAL_DATE
        found.setdefault((rule["table"], the_date), []).append(name)
    return found


def add_up(table, the_date, names, ask):
    """One small query that adds up metrics on the one table they live on."""
    splits = splits_in_sql(ask, the_date)
    start, rows = rows_of(table, the_date, ask)
    if start != table:
        # The request needs a finer table. Take each row of our own table once per group.
        rows = f"  FROM (\n  SELECT DISTINCT {', '.join(splits + [table])}\n{rows}\n  )"
        splits = ask["group_by"]
    columns = splits + [f"{METRICS[name]['value']} AS {name}" for name in names]
    return "  SELECT " + ",\n         ".join(columns) + f"\n{rows}\n  GROUP BY ALL"


def list_groups(ask):
    """Every group that belongs in the answer, also when there is nothing to add up."""
    if not ask["group_by"]:
        return "  SELECT 'all' AS everything"
    lists = []
    for the_date in dates_in_use(ask):
        # Coverage years, not claims, so that a policy without claims is in the list too.
        rows = rows_of("coverage_years", the_date, ask)[1]
        lists.append(f"  SELECT DISTINCT {', '.join(splits_in_sql(ask, the_date))}\n{rows}")
    return "\n  UNION\n".join(lists)


def rows_of(table, the_date, ask):
    """FROM, JOIN and WHERE: a table with all the details the request uses."""
    sources = {name: from_dimension(name, the_date) for name in used_dimensions(ask)}
    needed = {table}.union(*(tables_in(source) for source in sources.values()))
    start = min((one for one in TABLES if needed <= reach(one)), key=lambda one: len(reach(one)))
    lines = [f"  FROM {start}"] + joins_up(start, needed)
    tests = [condition(item, sources[item["field"]])
             for item in ask["filters"] if item["field"] in DIMENSIONS]
    if uses_calendar(ask) and the_date != USUAL_DATE:
        tests.append(f"{the_date} IS NOT NULL")     # without a date it is not on the calendar
    if tests:
        lines.append("  WHERE " + "\n    AND ".join(tests))
    return start, "\n".join(lines)


def joins_up(table, needed):
    """Join from many rows to one, never the other way. So no amount is ever repeated."""
    lines = []
    for parent, key in TABLES[table].get("belongs_to", {}).items():
        if needed & reach(parent):
            lines.append(f"  JOIN {parent} ON {parent}.{key} = {table}.{key}")
            lines += joins_up(parent, needed)
    return lines


def reach(table):
    """The table itself and every table above it."""
    return {table}.union(*(reach(parent) for parent in TABLES[table].get("belongs_to", {})))


def with_tables(names):
    """The SQL of these tables, and of the tables they are built from."""
    needed = list(names)
    for name in needed:     # the list grows while we walk through it
        needed += [one for one in TABLES[name].get("built_from", []) if one not in needed]
    blocks = [f"{name} AS (     -- one row is {table['one_row_is']}\n  "
              + table["sql"].strip().replace("\n", "\n  ") + "\n)"
              for name, table in TABLES.items() if name in needed]
    return "WITH " + ",\n".join(blocks)


# ------------------------------------------------------------------ small helpers

def words(name):
    return name.replace("_", " ")


def tables_in(text):
    return [table for table in TABLES if re.search(rf"\b{table}\b", text)]


def used_dimensions(ask):
    filtered = [item["field"] for item in ask["filters"] if item["field"] in DIMENSIONS]
    return ask["group_by"] + filtered


def uses_calendar(ask):
    return any(DIMENSIONS[name]["group"] == "calendar" for name in used_dimensions(ask))


def dates_in_use(ask):
    """The day or days that put this request on the calendar."""
    return list({the_date: 1 for table, the_date in batches(ask)}) or [USUAL_DATE]


def from_dimension(name, the_date):
    return DIMENSIONS[name]["from"].replace("the_date", the_date)


def splits_in_sql(ask, the_date):
    return [f"{from_dimension(name, the_date)} AS {name}" for name in ask["group_by"]]


def parts_of(names):
    """The metrics to add up. A formula such as total_loss / total_premium has two."""
    parts = [part for name in names for part in METRICS[name].get("formula", name).split()]
    return [part for part in dict.fromkeys(parts) if part in METRICS]


def with_formula(name):
    if "formula" not in METRICS[name]:
        return name
    left, sign, right = METRICS[name]["formula"].split()
    if sign == "/":
        right = f"NULLIF({right}, 0)"     # divided by zero is empty, not an error
    return f"{left} {sign} {right} AS {name}"


def condition(item, source):
    """One filter in SQL, with a marker such as $value_1 in the place of the value."""
    tests = [f"{source} {OPERATORS[item['operator']][0]} {marker}" for marker in item["markers"]]
    both = " AND " if item["operator"] == "not in" else " OR "
    return f"({both.join(tests)})" if len(tests) > 1 else tests[0]


def plain(value):
    """Only numbers, texts and dates as text, so an answer also fits in JSON."""
    if isinstance(value, decimal.Decimal):
        return float(value)
    return value.isoformat() if isinstance(value, datetime.date) else value


if __name__ == "__main__":
    try:
        result = answer(json.loads(sys.argv[-1]))
        if "--sql" in sys.argv:
            print(result["sql"], end="\n\n")
        print("  ".join(result["columns"]))
        for row in result["rows"]:
            print("  ".join("(empty)" if value is None else str(value) for value in row))
    except Refused as refused:
        print(f"Refused: {refused.reason}\nInstead: {refused.instead or '(nothing to suggest)'}")
        sys.exit(1)
    except json.JSONDecodeError:
        sys.exit("The request is not valid JSON.")
