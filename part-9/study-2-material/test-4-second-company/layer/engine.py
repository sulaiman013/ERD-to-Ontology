"""The engine of the semantic layer: a request goes in, checked numbers come out.

What the numbers mean is in metrics.yml. This file only checks and writes SQL for Snowflake.
It never connects by itself. It gets run_sql, a function that runs one SELECT and gives back
{"columns": [...], "rows": [[...]]}, with dates as text and empty values as None.
"""
import datetime
import difflib
import json
import math
import operator
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
MOST_ROWS = 150_000     # run_sql gives back no more than this

DEFINITIONS = yaml.safe_load((HERE / "metrics.yml").read_text(encoding="utf-8"))
STAR, MAIN, USUAL = DEFINITIONS["star"], DEFINITIONS["main_table"], DEFINITIONS["usual_date"]      # second company: the names of the company stand in its file
METRICS = DEFINITIONS["metrics"]
SPLITS = DEFINITIONS["splits"]
DATES = DEFINITIONS["dates"]
TABLES = DEFINITIONS["tables"]
DIMENSIONS = {name: {**dimension, "group": group}
              for group, members in DEFINITIONS["dimensions"].items()
              for name, dimension in members.items()}

USUAL_DATE = DATES[USUAL]["from"]

# measures that hold on a day, or on every day of cover. Their "from" is a test on the day.
FIRST_DAY, LAST_DAY = (f"DATE '{DEFINITIONS[one].isoformat()}'" for one in ("data_begins", "data_ends"))
DAYS = {date[side]: date["days"] for date in DATES.values() if "days" in date for side in ("from", "began") if side in date}
BEGAN = {date["from"]: date["began"] for date in DATES.values() if "began" in date}
EMPTY_IF_NOTHING = ("AVG(", "MEDIAN(", "MAX(")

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


def answer(request, run_sql):
    """Check the request, write the SQL, run it."""
    ask = read_request(request)
    check_names(ask)
    check_meaning(ask)
    check_values(ask, run_sql)
    sql = write_sql(ask)
    found = run_sql(sql)
    if len(found["rows"]) >= MOST_ROWS and (ask["limit"] or MOST_ROWS) >= MOST_ROWS:
        raise Refused(f"The answer has {MOST_ROWS:,} rows or more, and the end would be missing.",
                      "Ask for fewer names under group_by, or add a filter.")
    return {"sql": sql, "columns": ask["group_by"] + ask["metrics"], "rows": found["rows"]}


# ------------------------------------------------------------- 1. check the request

def read_request(request):
    """Does it have the right parts? A part we do not know is refused, never skipped."""
    parts = {"metrics": [], "group_by": [], "bands": {}, "filters": [], "order": [], "limit": None}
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
    check_bands(ask)
    if ask["limit"] is not None:
        if type(ask["limit"]) is not int or ask["limit"] < 1:
            raise Refused("The limit has to be a whole number, 1 or more.")
        if not ask["order"]:
            raise Refused(f"The first {ask['limit']} of what? A limit needs an order.",
                          "Say under order what to sort by.")
    return ask


def check_bands(ask):
    """{"days_to_close": [30, 60, 90]} puts a number detail of group_by into groups."""
    if not isinstance(ask["bands"], dict):
        raise Refused("Bands are written as {detail: [upper limits]}.")
    for name, limits in ask["bands"].items():
        if name not in ask["group_by"] or DIMENSIONS.get(name, {}).get("type") != "number":
            raise Refused(f"Bands need a number detail that is under group_by. {words(name)} is not.")
        if (not isinstance(limits, list) or not 1 <= len(limits) <= 20
                or not all(type(one) in (int, float) and math.isfinite(one) for one in limits)
                or any(a >= b for a, b in zip(limits, limits[1:]))):
            raise Refused(f"The bands of {words(name)} need 1 to 20 rising numbers, such as [30, 60, 90].")


def band_names(limits):
    """up to 30, over 30 to 60, over 60. Each upper limit is included."""
    said = [str(int(one)) if float(one).is_integer() else str(one) for one in limits]
    return ([f"up to {said[0]}"] + [f"over {a} to {b}" for a, b in zip(said, said[1:])] + [f"over {said[-1]}"])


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


def check_values(ask, run_sql):
    """Is every value in the data? Only a checked value is written into the SQL."""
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
        item["literals"], existing = [], None
        for value in given if isinstance(given, list) else [given]:
            value = read_value(name, value, kind)
            if name in DIMENSIONS:
                existing = existing or existing_values(ask, name, run_sql)
                # A text has to be in the data letter for letter, so no other text gets any further.
                check_exists(ask, name, sign if kind != "text" else "=", value, existing)
            item["literals"].append(in_sql(value))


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
    except (ValueError, TypeError, OverflowError):
        pass
    example = {"number": "a number, such as 3", "date": "a day, such as 2019-06-30"}
    raise Refused(f"The filter on {words(name)} needs {example.get(kind, 'a text')}. "
                  f"It got {json.dumps(value)}.")


def existing_values(ask, name, run_sql):
    """Every value of a dimension that is in the data, sorted."""
    found = set()
    for sql in dict.fromkeys(list_values(name, the_date) for the_date in dates_in_use(ask)):
        found |= {row[0] for row in run_sql(sql)["rows"]}
    found -= {None}
    if DIMENSIONS[name].get("type") == "date":
        found = {datetime.date.fromisoformat(one) for one in found}
    return sorted(found)


def check_exists(ask, name, sign, value, existing):
    """Refuse a value that is not in the data, and show what is."""
    test = operator.eq if sign in EXACT else OPERATORS[sign][1]
    if any(test(one, value) for one in existing):
        return
    reason = (f"There is no {words(name)} {value} in the data." if sign in EXACT
              else f"No {words(name)} in the data is {sign} {value}.")
    if DIMENSIONS[name]["group"] == "calendar":
        days = [date["means"] for date in DATES.values() if date["from"] in dates_in_use(ask)]
        reason += f" The calendar goes by {' and '.join(days)} here."
    if not existing:
        raise Refused(f"The {words(name)} is empty in every row.", DIMENSIONS[name]["means"])
    if not isinstance(value, str) or DIMENSIONS[name].get("in_order"):
        raise Refused(reason, f"The data has {existing[0]} to {existing[-1]}.")
    close = [one for one in existing if value.lower() in one.lower()]
    close = close or difflib.get_close_matches(value, existing, n=5)
    if close:
        more = f" There are {len(close) - 5} more." if len(close) > 5 else ""
        raise Refused(reason, f"Did you mean {' or '.join(close[:5])}?{more}")
    raise Refused(reason, f"The data has: {', '.join(existing)}." if len(existing) < 20 else None)


# ---------------------------------------------------------------- 2. write the SQL

def write_sql(ask):
    """Add up each metric on its own table first, and only then join the results."""
    steps = [f"every_group AS (\n{list_groups(ask)}\n)"]
    if any(DAYS.get(the_date) == "last" for the_date in dates_in_use(ask)):
        steps.insert(0, f"last_days AS (     -- the day each row stands for\n{last_days(ask)}\n)")
    columns = [f"every_group.{name}" for name in ask["group_by"]]
    joins = []
    for (table, the_date, last_state), names in batches(ask).items():
        step = f"{table if the_date == USUAL_DATE and not last_state else names[0]}_added_up"
        steps.append(f"{step} AS (\n{(add_up_last_state if last_state else add_up)(table, the_date, names, ask)}\n)")
        same_group = [f"{step}.{name} IS NOT DISTINCT FROM every_group.{name}"
                      for name in ask["group_by"]]
        joins.append(f"  LEFT JOIN {step} ON {' AND '.join(same_group) or 'TRUE'}")
        for name in names:
            # Nothing found is zero for a sum or a count. An average of nothing stays empty.
            average = METRICS[name]["value"].startswith(EMPTY_IF_NOTHING)
            columns.append(f"{step}.{name}" if average else f"COALESCE({step}.{name}, 0) AS {name}")
    steps.append("together AS (\n  SELECT " + ",\n         ".join(columns)
                 + "\n  FROM every_group\n" + "\n".join(joins) + "\n)")

    metrics = [name if formula(name) == name else f"{formula(name)} AS {name}" for name in ask["metrics"]]
    last = ["SELECT " + ", ".join(ask["group_by"] + metrics), "FROM together"]
    tests = [condition(item, formula(item["field"])) for item in ask["filters"] if item["field"] in METRICS]
    if tests:
        last.append("WHERE " + " AND ".join(tests))
    # The groups are sorted last, so that equal rows always come in the same order.
    order = ask["order"] + [{"field": name, "direction": "asc"} for name in ask["group_by"]]
    if order:
        last.append("ORDER BY " + ", ".join(
            f"{DIMENSIONS.get(one['field'], {}).get('sort_by', one['field'])} "
            f"{one['direction'].upper()} NULLS LAST" for one in order))
    if ask["limit"]:
        last.append(f"LIMIT {min(ask['limit'], MOST_ROWS)}")
    body = ",\n".join(steps)
    return "\n".join(["WITH " + ",\n".join(own_tables(body) + [body])] + last)


def batches(ask):
    """Metrics on the same table and the same date are added up together, those with a last_state apart."""
    found = {}
    for name in parts_of(ask["metrics"]):
        rule = METRICS[name]
        own_date = DATES[rule.get("date", USUAL)]["from"]
        the_date = own_date if uses_calendar(ask) or own_date in DAYS else USUAL_DATE
        found.setdefault((rule["table"], the_date, "last_state" in rule), []).append(name)
    return found


def add_up(table, the_date, names, ask):
    """One small query that adds up metrics on the one table they live on."""
    splits, values = splits_in_sql(ask), [METRICS[name]["value"] for name in names]
    start, rows = rows_of({table, *tables_in(" ".join(values))}, the_date, ask)
    if start != table:
        # The request needs a finer table. Take each row of our own table once per group.
        key = f"{table}.{TABLES[table]['key']}"
        once = with_fact(",\n                       ".join(splits + [f"{key} AS row_key"]), start)
        rows = (f"  FROM (SELECT DISTINCT {once}\n{rows}) AS once\n"
                f"  JOIN {in_star(table)} ON {key} = once.row_key")
        splits = [f"once.{name}" for name in ask["group_by"]]
    columns = splits + [f"{value} AS {name}" for value, name in zip(values, names)]
    return "  SELECT " + with_fact(",\n         ".join(columns), start) + f"\n{rows}\n  GROUP BY ALL"


def add_up_last_state(table, the_date, names, ask):
    """For a promise that is renewed: only the rows that still held on the last first day of their group are added up."""
    start, rows = rows_of({table}, the_date, ask)
    parts = []
    for name in names:
        (first, last), amount = METRICS[name]["last_state"], METRICS[name]["value"][len("SUM("):-1]
        over = f"PARTITION BY {', '.join(with_fact(split_source(one, ask), start) for one in ask['group_by'])}" if ask["group_by"] else ""
        parts.append(f"CASE WHEN {last} >= MAX({first}) OVER ({over}) THEN {amount} END AS {name}")
    inner = splits_in_sql(ask) + parts
    outer = ask["group_by"] + [f"SUM({name}) AS {name}" for name in names]
    return (f"  SELECT {', '.join(outer)}\n  FROM (SELECT " + with_fact(",\n               ".join(inner), start)
            + f"\n{rows}) AS each_row\n  GROUP BY ALL")


def list_groups(ask):
    """Every group that belongs in the answer, also when there is nothing to add up."""
    if not ask["group_by"]:
        return "  SELECT 'all' AS everything"
    lists = []
    about_claims = any(DIMENSIONS[name]["group"] in ("claim", "claim amount") for name in used_dimensions(ask))
    for the_date in dates_in_use(ask):
        # On a day: whoever had started by then belongs in the list, with zero if nothing holds any more.
        # A claim can be opened before its own year of cover begins, so those that hold are listed too.
        for one in [the_date] if about_claims or the_date not in BEGAN else [BEGAN[the_date], the_date]:
            # Coverage years, not claims, so that a policy without claims is in the list too.
            start, rows = rows_of({MAIN}, one, ask)
            lists.append(f"  SELECT DISTINCT {with_fact(', '.join(splits_in_sql(ask)), start)}\n{rows}")
    return "\n  UNION\n".join(lists)


def last_days(ask):
    """the last day in the period, one for each group of the calendar in the answer."""
    tests = [f"dim_date.calendar_date <= {LAST_DAY}"]
    tests += [condition(item, DIMENSIONS[item["field"]]["from"]) for item in ask["filters"]
              if DIMENSIONS.get(item["field"], {}).get("group") == "calendar"]
    groups = [split_source(name, ask) for name in ask["group_by"] if DIMENSIONS[name]["group"] == "calendar"]
    return (f"  SELECT MAX(dim_date.calendar_date) AS the_day\n  FROM {in_star('dim_date')}\n  WHERE "
            + " AND ".join(tests) + (f"\n  GROUP BY {', '.join(groups)}" if groups else ""))


def list_values(name, the_date):
    """Every value of one dimension that is in the data."""
    source = DIMENSIONS[name]["from"]
    if "dim_date" in source:           # every day of the data is a day, also one on which nothing happened
        return f"SELECT DISTINCT {source} AS {name}\n  FROM {in_star('dim_date')}\n  WHERE dim_date.calendar_date BETWEEN {FIRST_DAY} AND {LAST_DAY}"
    tables = set(tables_in(source)) - {"dim_date"}
    if not tables:     # a day, or something made of a day, belongs to the fact that carries it
        tables = {([one for one in tables_in(the_date) if one != "dim_date"] or [MAIN])[0]}
    start, rows = joined(tables, the_date if "dim_date" in source else None)
    before = own_tables(rows)
    return (("WITH " + ",\n".join(before) + "\n" if before else "")
            + f"SELECT DISTINCT {with_fact(source, start)} AS {name}\n{rows}")


def rows_of(needed, the_date, ask):
    """FROM, JOIN and WHERE: these tables with all the details the request uses."""
    sources = {name: DIMENSIONS[name]["from"] for name in used_dimensions(ask)}
    needed = needed.union(*(tables_in(source) for source in sources.values())) - {"dim_date"}
    start, rows = joined(needed, the_date if uses_calendar(ask) or the_date in DAYS else None,
                         any("the_fact" in source for source in sources.values()))
    tests = [condition(item, with_fact(sources[item["field"]], start))
             for item in ask["filters"] if item["field"] in DIMENSIONS]
    if the_date in DAYS:
        tests.append("dim_date.calendar_date IN (SELECT the_day FROM last_days)" if DAYS[the_date] == "last"
                     else f"dim_date.calendar_date <= {LAST_DAY}")
    return start, "\n".join([rows] + (["  WHERE " + "\n    AND ".join(tests)] if tests else []))


def joined(needed, the_date, needs_fact=False):
    """Start at the coarsest table that reaches all of them, and join each one in one step.

    Every join goes from many rows to one, never the other way. So no amount is ever repeated.
    """
    if the_date:
        needed, needs_fact = needed | (set(tables_in(the_date)) - {"dim_date"}), True
    fit = [one for one in TABLES if needed <= reach(one) and (not needs_fact or len(reach(one)) > 1)]
    if not fit:
        raise Refused("These details do not belong to one thing: a payment is for the whole order, not for one product or seller.", "Ask for them one after the other.")
    start = min(fit, key=lambda one: len(reach(one)))
    lines = [f"  FROM {in_star(start)}"]
    for table, keys in TABLES[start].get("belongs_to", {}).items():
        if table in needed:
            same = [f"{table}.{key} = {start}.{key}" for key in ([keys] if isinstance(keys, str) else keys)]
            lines.append(f"  JOIN {in_star(table)} ON {' AND '.join(same)}")
    if the_date:     # a claim without that day is not on the calendar
        test = the_date if the_date in DAYS else f"dim_date.calendar_date = {with_fact(the_date, start)}"
        lines.append(f"  JOIN {in_star('dim_date')} ON {test}")
    return start, "\n".join(lines)


def reach(table):
    """The table itself and every table it belongs to."""
    return {table, *TABLES[table].get("belongs_to", {})}


def in_star(table):
    """The table as it is in the star, or our own version of it from metrics.yml."""
    return table if "sql" in TABLES[table] else f"{STAR}.{table}"


def own_tables(text):
    """The SQL of our own versions that the text uses, and of what they are built from."""
    needed = tables_in(text)
    needed += [one for name in needed for one in TABLES[name].get("built_from", [])]
    return [f"{name} AS (     -- one row is {TABLES[name]['one_row_is']}\n  "
            + TABLES[name]["sql"].strip().replace("\n", "\n  ") + "\n)"
            for name in TABLES if name in needed and "sql" in TABLES[name]]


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


def with_fact(text, start):
    return text.replace("the_fact.", f"{start}.")


def dates_in_use(ask):
    """The day or days that put this request on the calendar."""
    return list({the_date: 1 for table, the_date, last_state in batches(ask)}) or [USUAL_DATE]


def splits_in_sql(ask):
    return [f"{split_source(name, ask)} AS {name}" for name in ask["group_by"]]


def split_source(name, ask):
    """The column of a detail, or the band its number falls into."""
    source, limits = DIMENSIONS[name]["from"], ask["bands"].get(name)
    if not limits:
        return source
    called = band_names(limits)
    tests = " ".join(f"WHEN {source} <= {in_sql(limit)} THEN '{band}'" for limit, band in zip(limits, called))
    return f"CASE WHEN {source} IS NULL THEN NULL {tests} ELSE '{called[-1]}' END"


def parts_of(names):
    """The metrics to add up. A formula such as total_loss / total_premium has two."""
    parts = [part for name in names for part in METRICS[name].get("formula", name).split()]
    return [part for part in dict.fromkeys(parts) if part in METRICS]


def formula(name):
    """The metric itself, or how it is worked out from two others."""
    if "formula" not in METRICS[name]:
        return name
    left, sign, right = METRICS[name]["formula"].split()
    if sign == "/":
        right = f"NULLIF({right}, 0)"     # divided by zero is empty, not an error
    return f"{left} {sign} {right}"


def condition(item, source):
    """One filter in SQL."""
    tests = [f"{source} {OPERATORS[item['operator']][0]} {literal}" for literal in item["literals"]]
    both = " AND " if item["operator"] == "not in" else " OR "
    return f"({both.join(tests)})" if len(tests) > 1 else tests[0]


def in_sql(value):
    """A checked value, written so that it cannot end early and become SQL."""
    if isinstance(value, datetime.date):
        return f"DATE '{value.isoformat()}'"
    if isinstance(value, str):
        # A quote or a backslash never stands inside the quotes. It is written as its number.
        parts = [f"CHR({ord(part)})" if part in ("'", "\\") else f"'{part}'"
                 for part in re.split(r"(['\\])", value) if part]
        return f"CONCAT({', '.join(parts)})" if len(parts) > 1 else "".join(parts) or "''"
    return str(value) if abs(value) < 10 ** 15 else repr(float(value))
