"""Reads from Snowflake what the prompts need: names, keys, comments and the view definitions. Writes context.json.

    python build_context.py
"""
import re
import sys

from common import PART7, CLEAN, PLACES, RAW, STAR, VIEWS, save

sys.path[:0] = [str(PART7), str(PART7 / "descriptions"), str(PART7 / "data")]
import apply
import snow
from build import REPORTED


def main():
    tables, first_row = {}, {}
    for path in (PART7.parent / "data" / "csv").glob("*.csv"):
        with open(path, encoding="utf-8") as f:
            first_row[path.stem.lower()] = (path.stem, f.readline().strip().split(","))
    keys = {"primary": snow.sql(f"SHOW PRIMARY KEYS IN SCHEMA ACME.{STAR}"), "foreign": snow.sql(f"SHOW IMPORTED KEYS IN SCHEMA ACME.{STAR}")}
    for schema in (RAW, STAR, CLEAN):        # the clean tables carry no keys: how things connect is what the star adds
        found = {}
        for row in snow.sql("SELECT table_name AS t, column_name AS c, data_type AS d FROM information_schema.columns WHERE table_schema = %s ORDER BY table_name, ordinal_position", (schema.upper(),)):
            table, column = row["t"].lower(), row["c"].lower()
            about = found.setdefault(table, {"name": table, "columns": [], "dates": [], "primary": [], "foreign": []})
            about["columns"].append(column)
            if row["d"] == "DATE" or schema == RAW and re.search(r"(^|_)date$", column):      # raw is all text, there a date is known by its name
                about["dates"].append(column)
        tables[schema] = found
    for table, about in tables[RAW].items():      # Snowflake keeps names in capitals. The AI reads them as they stand in the files
        about["name"], names = first_row[table]
        assert [n.lower() for n in names] == about["columns"], table
        about["columns"] = names
    for row in keys["primary"]:
        tables[STAR][row["table_name"].lower()]["primary"].append(row["column_name"].lower())
    for row in keys["foreign"]:
        tables[STAR][row["fk_table_name"].lower()]["foreign"].append({"column": row["fk_column_name"].lower(), "table": row["pk_table_name"].lower(), "to": row["pk_column_name"].lower()})
    for about in tables[STAR].values():
        about["foreign"].sort(key=lambda k: k["column"])
    comments = apply.read_back()
    if comments["fact_claim"]["columns"]["reported_date"] != REPORTED:
        raise SystemExit("The sentence on reported_date is not in Snowflake.")
    views = {v: snow.run(f"SELECT GET_DDL('SEMANTIC_VIEW', '{v}', TRUE)")["rows"][0][0] for v in VIEWS}
    save(PLACES["context"], {"tables": tables, "comments": comments, "reported_date": REPORTED, "views": views})
    print(f"{len(tables[RAW])} raw tables, {len(tables[CLEAN])} clean ones, {len(tables[STAR])} in the star, {sum(len(t['foreign']) for t in tables[STAR].values())} foreign keys, views of {', '.join(f'{len(v):,}' for v in views.values())} characters")


if __name__ == "__main__":
    main()
