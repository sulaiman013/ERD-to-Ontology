"""Turns the SQL that the semantic layer writes into T-SQL. The layer itself (engine.py, metrics.yml) stays letter for letter the one of all platforms.

    from tsql import translate, typed        translate(statement), typed(result)

The layer always writes the same few forms, so this is a list of fixed rules and no general translator. What it does not know, it does not touch,
and test_layer.py compares the rows of every form with DuckDB.

  LIMIT 5, ORDER BY x NULLS LAST        TOP (5), and "is it empty" as the first thing to sort by. The last SELECT goes into brackets,
                                        because T-SQL cannot sort by a calculation on a name that was made in the same SELECT
  DATE '2022-06-30', AS STRING, CHR     CAST('2022-06-30' AS date), AS varchar(100), CHAR
  a / b, AVG(whole numbers)             in decimals: T-SQL cuts 7 / 2 to 3
  COUNT_IF, true and false              COUNT(CASE WHEN ...), = 1 and = 0
  POSITION(x IN y), ON TRUE             CHARINDEX(x, y), ON 1 = 1
  GROUP BY ALL without a group          left out: one total needs none
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import DIMENSIONS, METRICS

FLAG = "fact_claim.is_outside_coverage_dates"
TEXT = re.compile(r"('(?:[^']|'')*')")


def outside_quotes(text, change):
    """Changes only what does not stand between quotes."""
    return "".join(part if n % 2 else change(part) for n, part in enumerate(TEXT.split(text)))


def translate(statement):
    text = re.sub(r"--[^\n]*", "", statement)        # the notes of the layer. No value it writes holds two dashes and an open quote
    text = re.sub(r"\bDATE ('\d{4}-\d\d-\d\d')", r"CAST(\1 AS date)", text)
    text = re.sub(rf"COUNT_IF\({re.escape(FLAG)}\)", f"COUNT(CASE WHEN {FLAG} = 1 THEN 1 END)", text)
    text = re.sub(r"COUNT_IF\(([^()]*)\)", r"COUNT(CASE WHEN \1 THEN 1 END)", text)
    text = text.replace(f"WHEN {FLAG} THEN", f"WHEN {FLAG} = 1 THEN").replace(f"WHEN NOT {FLAG} THEN", f"WHEN {FLAG} = 0 THEN")
    text = re.sub(r"POSITION\((LEFT\(\w+, 3\)) IN ('\w+')\)", r"CHARINDEX(\1, \2)", text)

    def words(part):
        part = re.sub(r"\bAS STRING\b", "AS varchar(100)", part)
        part = re.sub(r"\bCHR\(", "CHAR(", part)
        part = re.sub(r"\bON TRUE\b", "ON 1 = 1", part)
        return re.sub(r"\bAVG\(([\w.]+)\)", r"AVG(CAST(\1 AS float))", part)
    text = outside_quotes(text, words)
    text = re.sub(r"\b(\w+) / NULLIF\((\w+), 0\)", r"CAST(\1 AS float) / NULLIF(CAST(\2 AS float), 0)", text)
    text = no_empty_grouping(text)
    return last_select(text)


def no_empty_grouping(text):
    """SELECT SUM(x) ... GROUP BY ALL without anything to group by."""
    out = []
    for step in re.split(r"(?<=\n\)),\n", text):
        body = step[step.index("AS (") + 4:] if "AS (" in step else step
        if step.count("GROUP BY ALL") == 1 and re.match(r"\s*SELECT (SUM|COUNT|AVG)\(", body):
            step = step.replace("GROUP BY ALL", "")
        out.append(step)
    return ",\n".join(out)


def last_select(text):
    head, found, tail = text.rpartition("\nFROM together")
    start = head.rfind("\nSELECT ") + 1
    if not found or not start:
        return text
    limit = re.search(r"\nLIMIT (\d+)\s*$", tail)
    tail = tail[:limit.start()] if limit else tail
    tests, _, order = tail.partition("\nORDER BY ")
    if not order:
        return text
    keys = []
    for one in re.split(r" NULLS LAST(?:, )?", order.strip()):
        if one:
            name, way = one.rsplit(" ", 1)
            keys.append(f"CASE WHEN {name} IS NULL THEN 1 ELSE 0 END, {name} {way}")
    names = [re.sub(r"^.* AS ", "", c) for c in re.split(r", (?![^(]*\))", head[start + len("SELECT "):])]
    seen, unique = set(), []        # T-SQL does not sort by the same thing twice
    for key in keys:
        what = key.split(" THEN 1 ELSE 0 END, ")[1].rsplit(" ", 1)[0]
        if what not in seen:
            unique.append(key)
            seen.add(what)
    return f"{head[:start]}SELECT {f'TOP ({limit[1]}) ' if limit else ''}{', '.join(names)}\nFROM (\n{head[start:]}\nFROM together{tests}\n) AS answer\nORDER BY {', '.join(unique)}"


def typed(found):
    """The answers of the T-SQL service are text. The layer knows what each of its columns is."""
    kinds = ["number" if name in METRICS else DIMENSIONS[name].get("type", "text") if name in DIMENSIONS else None for name in found["columns"]]

    def one(kind, value):
        if value is None or kind is None:
            return value
        if kind in ("text", "date"):
            return str(value)
        return float(value) if re.search(r"[.eE]", str(value)) else int(value)
    return {**found, "rows": [[one(k, v) for k, v in zip(kinds, row)] for row in found["rows"]]}
