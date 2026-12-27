"""Reads from Databricks what the prompts need: names, keys, comments and the definitions of the metric views. Writes context.json.

    python build_context.py
"""
import re
import sys

from common import CLEAN, OURS, PILOT, PLACES, RAW, STAR, VIEW_NOTE, VIEWS, save

sys.path[:0] = [str(OURS), str(OURS / "descriptions"), str(OURS / "data"), str(OURS / "views")]
import apply
import dbx
import make_view
from build import REPORTED


def main():
    tables = {RAW: {}, CLEAN: {}, STAR: {}}
    for row in dbx.sql("SELECT table_schema AS s, table_name AS t, column_name AS c, data_type AS d FROM acme.information_schema.columns WHERE table_schema IN ('acme_raw', 'acme_clean', 'acme_star') ORDER BY table_schema, LOWER(table_name), ordinal_position"):
        about = tables[row["s"]].setdefault(row["t"].lower(), {"name": row["t"].lower(), "columns": [], "dates": [], "primary": [], "foreign": []})
        about["columns"].append(row["c"])
        if row["d"] == "DATE" or row["s"] == RAW and re.search(r"(^|_)date$", row["c"].lower()):      # raw is all text, there a date is known by its name
            about["dates"].append(row["c"].lower())
    for path in (PILOT / "data" / "csv").glob("*.csv"):      # Unity Catalog keeps names of tables in small letters. The AI reads them as they stand in the files
        with open(path, encoding="utf-8") as f:
            assert f.readline().strip().split(",") == tables[RAW][path.stem.lower()]["columns"], path.stem
        tables[RAW][path.stem.lower()]["name"] = path.stem
    for row in dbx.sql("""SELECT c.constraint_type AS kind, k.table_name AS t, k.column_name AS c, u.table_name AS to_table, u.column_name AS to_column
FROM acme.information_schema.table_constraints c JOIN acme.information_schema.key_column_usage k USING (constraint_schema, constraint_name)
LEFT JOIN acme.information_schema.constraint_column_usage u ON c.constraint_type = 'FOREIGN KEY' AND u.constraint_schema = c.constraint_schema AND u.constraint_name = c.constraint_name
WHERE c.constraint_schema = 'acme_star'"""):
        if row["kind"] == "PRIMARY KEY":
            tables[STAR][row["t"]]["primary"].append(row["c"])
        else:
            tables[STAR][row["t"]]["foreign"].append({"column": row["c"], "table": row["to_table"], "to": row["to_column"]})
    for about in tables[STAR].values():
        about["foreign"].sort(key=lambda k: k["column"])
    comments = apply.read_back()
    if comments["fact_claim"]["columns"]["reported_date"] != REPORTED:
        raise SystemExit("The sentence on reported_date is not in Unity Catalog.")
    kinds = {schema: kind for kind, schema in make_view.SCHEMAS.items()}
    views = {schema: {view: make_view.read_back(view, kinds[schema], dbx.run) for view in make_view.VIEWS} for schema in VIEWS}
    if dbx.sql(f"SHOW SCHEMAS IN acme LIKE '{VIEW_NOTE}'"):        # made only after the twelve setups have been asked
        views[VIEW_NOTE] = {view: make_view.read_back(view, "note", dbx.run, VIEW_NOTE) for view in make_view.VIEWS}
    save(PLACES["context"], {"tables": tables, "comments": comments, "reported_date": REPORTED, "views": views})
    print(f"{len(tables[RAW])} raw tables, {len(tables[CLEAN])} cleaned, {len(tables[STAR])} in the star, {sum(len(t['foreign']) for t in tables[STAR].values())} foreign keys, definitions of {', '.join(f'{sum(map(len, v.values())):,}' for v in views.values())} characters")


if __name__ == "__main__":
    main()
