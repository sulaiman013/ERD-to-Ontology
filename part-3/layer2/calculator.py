"""A calculator on top of the semantic layer: arithmetic on rows the layer has returned.

    python calculator.py '{"metrics": ["total_loss"], "group_by": ["year"],
                           "then": "SELECT MAX(total_loss) - MIN(total_loss) AS gap FROM result"}'

The layer answers first. "then" is one SELECT on that answer. It never sees the data itself.
"""
import json
import math
import sys
import threading
from pathlib import Path

import duckdb

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "layer"))
import engine as layer
from engine import DIMENSIONS, METRICS, Refused

SECONDS = 5
MOST_ROWS = 10_000

# An empty database in memory: no files, no network, and no way to change these settings.
EMPTY_ROOM = {
    "enable_external_access": "false",
    "python_enable_replacements": "false",
    "autoload_known_extensions": "false",
    "autoinstall_known_extensions": "false",
    "temp_directory": "",
    "memory_limit": "200MB",
    "ieee_floating_point_ops": "false",         # divided by zero is empty, as in the layer
    "disabled_optimizers": "common_subplan",    # a fault in DuckDB 1.5.5, see layer/NOTES.md
    "lock_configuration": "true",
}


def answer(request):
    """The layer decides first. Only when it has said yes, we look at then."""
    then = None
    if isinstance(request, dict):
        then = request.get("then")
        request = {part: value for part, value in request.items() if part != "then"}
    found = layer.answer(request)
    columns, rows, note = found["columns"], found["rows"], None
    if then is not None:
        columns, rows = calculate(then, found["columns"], found["rows"])
        note = write_note(request, found["rows"])
    return {"sql": found["sql"], "layer_columns": found["columns"], "layer_rows": found["rows"],
            "then": then, "columns": columns, "rows": rows, "note": note}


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


def write_note(request, rows):
    """Where adding up these rows goes wrong. The right totals come from the layer itself."""
    metrics, groups = request.get("metrics") or [], request.get("group_by") or []
    if not groups:
        return None
    filters = request.get("filters") or []
    whole = {"metrics": metrics, "group_by": groups,
             "filters": [one for one in filters if one["field"] in DIMENSIONS]}
    notes, every_row = [], rows
    if request.get("limit") or len(whole["filters"]) < len(filters):
        every_row = layer.answer(whole)["rows"]
    if len(rows) < len(every_row):
        notes.append(f"result holds {len(rows)} of {len(every_row)} rows. For a share or an average "
                     "of everything, move the limit and the filter on a metric into then.")
    totals = grand_totals(whole) if metrics else []
    for place, (name, total) in enumerate(zip(metrics, totals), start=len(groups)):
        added_up = sum(row[place] or 0 for row in every_row)
        if not math.isclose(added_up, total or 0, rel_tol=1e-9, abs_tol=1e-6):
            rule = METRICS[name]
            is_average = "AVG" in rule.get("value", "") or "/" in rule.get("formula", "")
            notes.append(f"{name} cannot be added up{' or averaged' if is_average else ''} over "
                         f"these rows. For all {len(every_row)} together it is {round(total, 4):,}.")
    return " ".join(notes) or None


def grand_totals(whole):
    """The same request without group_by. It has passed all the checks already."""
    ask = layer.read_request({**whole, "group_by": []})
    with layer.open_database() as database:
        values = layer.check_values(ask, database)
        row = database.execute(layer.write_sql(ask, values), values).fetchone()
    return [layer.plain(value) for value in row]


def plain(value):
    """Only what fits in JSON. Anything unusual becomes text."""
    value = layer.plain(value)
    return value if value is None or isinstance(value, (int, float, str)) else str(value)


if __name__ == "__main__":
    try:
        done = answer(json.loads(sys.argv[-1]))
    except Refused as refused:
        sys.exit(f"Refused: {refused.reason}\nInstead: {refused.instead or '(nothing)'}")
    for row in [done["columns"], *done["rows"]]:
        print("  ".join("(empty)" if value is None else str(value) for value in row))
    if done["note"]:
        print("Note:", done["note"])
