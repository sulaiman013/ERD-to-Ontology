"""Reads from Fabric what the prompts need: names, keys, comments and the definitions of the semantic models. Writes context.json.

    python build_context.py
"""
import re

from common import CLEAN, OURS, PLACES, RAW, STAR, VIEWS, save

import sys
sys.path[:0] = [str(OURS), str(OURS / "descriptions"), str(OURS / "data"), str(OURS / "model")]
import apply
import fabric
import make_model
from build import REPORTED


def main():
    tables = {RAW: {}, CLEAN: {}, STAR: {}}
    for row in fabric.sql("SELECT TABLE_SCHEMA AS s, TABLE_NAME AS t, COLUMN_NAME AS c, DATA_TYPE AS d FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA IN ('acme_raw', 'acme_clean', 'acme_star') ORDER BY TABLE_SCHEMA, LOWER(TABLE_NAME), ORDINAL_POSITION"):
        about = tables[row["s"]].setdefault(row["t"].lower(), {"name": row["t"], "columns": [], "dates": [], "primary": [], "foreign": []})
        about["columns"].append(row["c"])
        if row["d"] == "date" or row["s"] == RAW and re.search(r"(^|_)date$", row["c"].lower()):      # raw is all text, there a date is known by its name
            about["dates"].append(row["c"].lower())
    for row in fabric.sql("""SELECT 'PRIMARY KEY' AS kind, t.name AS t, c.name AS c, NULL AS to_table, NULL AS to_column
FROM sys.key_constraints k JOIN sys.tables t ON t.object_id = k.parent_object_id JOIN sys.index_columns i ON i.object_id = k.parent_object_id AND i.index_id = k.unique_index_id
JOIN sys.columns c ON c.object_id = i.object_id AND c.column_id = i.column_id WHERE SCHEMA_NAME(t.schema_id) = 'acme_star'
UNION ALL
SELECT 'FOREIGN KEY', t.name, c.name, o.name, oc.name
FROM sys.foreign_key_columns f JOIN sys.tables t ON t.object_id = f.parent_object_id JOIN sys.columns c ON c.object_id = f.parent_object_id AND c.column_id = f.parent_column_id
JOIN sys.tables o ON o.object_id = f.referenced_object_id JOIN sys.columns oc ON oc.object_id = f.referenced_object_id AND oc.column_id = f.referenced_column_id WHERE SCHEMA_NAME(t.schema_id) = 'acme_star'"""):
        if row["kind"] == "PRIMARY KEY":
            tables[STAR][row["t"]]["primary"].append(row["c"])
        else:
            tables[STAR][row["t"]]["foreign"].append({"column": row["c"], "table": row["to_table"], "to": row["to_column"]})
    for about in tables[STAR].values():
        about["foreign"].sort(key=lambda k: k["column"])
    comments = apply.read_back()
    if comments["fact_claim"]["columns"]["reported_date"] != REPORTED:
        raise SystemExit("The sentence on reported_date is not in the lakehouse.")
    views = {name: make_model.read_back(kind) for kind, name in make_model.MODELS.items()}
    assert set(views) == set(VIEWS)
    save(PLACES["context"], {"tables": tables, "comments": comments, "reported_date": REPORTED, "views": views})
    print(f"{len(tables[RAW])} raw tables, {len(tables[CLEAN])} cleaned, {len(tables[STAR])} in the star, {sum(len(t['foreign']) for t in tables[STAR].values())} foreign keys, definitions of {', '.join(f'{len(v):,}' for v in views.values())} characters")


if __name__ == "__main__":
    main()
