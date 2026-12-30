"""The door to the semantic layer: a request goes in, rows come out.

    answer(request, run_sql)

The layer answers first, see engine.py. A request can have one more part, "then": one SELECT
on the rows of that answer. It runs here, in an empty database in memory. It never sees the data.
"""
import datetime
import decimal
import math
import sys
import threading
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine as layer
from engine import DIMENSIONS, METRICS, MOST_ROWS, Refused

SECONDS = 5

# An empty database in memory: no files, no network, and no way to change these settings.
EMPTY_ROOM = {
    "enable_external_access": "false",
    "python_enable_replacements": "false",
    "autoload_known_extensions": "false",
    "autoinstall_known_extensions": "false",
    "temp_directory": "",
    "memory_limit": "200MB",
    "ieee_floating_point_ops": "false",         # divided by zero is empty, as in the layer
    "disabled_optimizers": "common_subplan",    # a fault in DuckDB 1.5.5, two equal subqueries get mixed up
    "lock_configuration": "true",
}


def answer(request, run_sql):
    """The layer decides first. Only when it has said yes, we look at then."""
    then = None
    if isinstance(request, dict):
        then = request.get("then")
        request = {part: value for part, value in request.items() if part != "then"}
    found = layer.answer(request, run_sql)
    columns, rows, note = found["columns"], found["rows"], None
    if then is not None:
        columns, rows = calculate(then, found["columns"], found["rows"])
        note = write_note(request, found["rows"], run_sql)
    return {"columns": columns, "rows": rows, "note": note, "sql": found["sql"]}


def calculate(then, columns, rows):
    """Run one SELECT in a database that holds nothing but the table result."""
    one_select = Refused("Under then there has to be one SELECT, and it has to read from result.",
                         "Write it like this: SELECT ... FROM result")
    if not isinstance(then, str):
        raise one_select
    with duckdb.connect(":memory:", config=EMPTY_ROOM) as room:
        fill(room, columns, rows)
        alarm = threading.Timer(SECONDS, room.interrupt)
        alarm.start()
        try:
            kinds = [one.type for one in room.extract_statements(then)]
            if kinds != [duckdb.StatementType.SELECT]:
                raise one_select
            if "result" not in [name.lower() for name in room.get_table_names(then)]:
                raise one_select
            done = room.execute(then)
            names = [column[0] for column in done.description]
            values = done.fetchmany(MOST_ROWS + 1)
        except duckdb.InterruptException:
            raise Refused(f"The calculation took longer than {SECONDS} seconds.") from None
        except duckdb.PermissionException:
            raise Refused("The calculation can only read result, no files and no web.") from None
        except (duckdb.Error, TypeError) as error:
            problem = str(error).splitlines()[0].rstrip(".!")
            raise Refused(f"The calculation did not work. {problem}.",
                          f"The columns of result are: {', '.join(columns)}.") from None
        finally:
            alarm.cancel()
    if len(values) > MOST_ROWS:
        raise Refused(f"The calculation gives more than {MOST_ROWS:,} rows.")
    return names, [[plain(value) for value in row] for row in values]


def fill(room, columns, rows):
    """Put the rows of the layer in the table result, dates as dates and numbers as numbers."""
    parts, lists = [], []
    for place, name in enumerate(columns):
        values = [row[place] for row in rows]
        kind = DIMENSIONS[name].get("type", "text") if name in DIMENSIONS else "number"
        if any(isinstance(value, float) for value in values):
            kind = "decimal number"
        sql_type = {"text": "VARCHAR", "date": "DATE", "number": "BIGINT"}.get(kind, "DOUBLE")
        parts.append(f"UNNEST(?::{sql_type}[]) AS {name}")
        lists.append(values)
    room.execute(f"CREATE TABLE result AS SELECT {', '.join(parts)}", lists)


def write_note(request, rows, run_sql):
    """Where adding up these rows goes wrong. The right totals come from the layer itself."""
    metrics, groups = request.get("metrics") or [], request.get("group_by") or []
    if not groups:
        return None
    filters = request.get("filters") or []
    whole = {"metrics": metrics, "group_by": groups,
             "filters": [one for one in filters if one["field"] in DIMENSIONS]}
    notes, every_row = [], rows
    if request.get("limit") or len(whole["filters"]) < len(filters):
        every_row = layer.answer(whole, run_sql)["rows"]
    if len(rows) < len(every_row):
        notes.append(f"result holds {len(rows)} of {len(every_row)} rows. For a share or an average "
                     "of everything, move the limit and the filter on a metric into then.")
    totals = grand_totals(whole, run_sql) if metrics else []
    for place, (name, total) in enumerate(zip(metrics, totals), start=len(groups)):
        added_up = sum(row[place] or 0 for row in every_row)
        if not math.isclose(added_up, total or 0, rel_tol=1e-9, abs_tol=1e-6):
            rule = METRICS[name]
            is_average = rule.get("value", "").startswith(layer.EMPTY_IF_NOTHING) or "/" in rule.get("formula", "")
            notes.append(f"{name} cannot be added up{' or averaged' if is_average else ''} over "
                         f"these rows. For all {len(every_row)} together it is {round(total, 4):,}.")
    return " ".join(notes) or None


def grand_totals(whole, run_sql):
    """The same request without group_by. It has passed all the checks already."""
    ask = layer.read_request({**whole, "group_by": []})
    layer.check_values(ask, run_sql)
    return run_sql(layer.write_sql(ask))["rows"][0]


def plain(value):
    """Only what fits in JSON. A decimal becomes a number, a date and anything unusual a text."""
    if isinstance(value, decimal.Decimal):
        return float(value)
    if isinstance(value, datetime.date):
        return value.isoformat()
    return value if value is None or isinstance(value, (int, float, str)) else str(value)
