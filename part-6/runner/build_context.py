"""Reads names of tables, columns and keys from the catalog and writes context/schema.json. Needs no warehouse.

    python build_context.py
"""
import re

import databricks
from common import CATALOG, PART6, PLACES, RAW, STAR, read, save


def main():
    call, out = databricks.dbx().get, {}
    for schema in (RAW, STAR):
        found = call("/api/2.1/unity-catalog/tables", catalog_name=CATALOG, schema_name=schema, max_results=50).get("tables", [])
        tables = {}
        for t in sorted(found, key=lambda t: t["name"]):
            if schema == STAR and not re.match(r"(dim|fact)_", t["name"]):
                continue
            entry = {"columns": [c["name"] for c in sorted(t["columns"], key=lambda c: c["position"])], "dates": [c["name"] for c in t["columns"] if c["type_name"] in ("DATE", "TIMESTAMP")], "primary": [], "foreign": []}
            if schema == RAW:        # everything is text there. A column counts as a date by its name
                entry["dates"] = [c for c in entry["columns"] if re.search(r"(^|_)date$", c, re.I)]
            else:
                for one in call(f"/api/2.1/unity-catalog/tables/{CATALOG}.{schema}.{t['name']}").get("table_constraints") or []:
                    if key := one.get("primary_key_constraint"):
                        entry["primary"] = key["child_columns"]
                    if key := one.get("foreign_key_constraint"):
                        entry["foreign"].append({"columns": key["child_columns"], "table": key["parent_table"].split(".")[-1], "to": key["parent_columns"]})
                entry["foreign"].sort(key=lambda k: k["columns"])
            tables[t["name"]] = entry
        out[schema] = tables
        print(schema, len(tables), "tables,", sum(len(t["columns"]) for t in tables.values()), "columns,", sum(len(t["foreign"]) for t in tables.values()), "foreign keys")
    wanted = set(re.findall(r"TABLE acme_star\.(\w+)", read(PART6 / "data/3_star.sql")))
    if len(out[RAW]) != 22 or set(out[STAR]) != wanted or not any(t["foreign"] for t in out[STAR].values()):
        raise SystemExit("The tables are not complete yet. Nothing was written.")
    save(PLACES["schema"], out)


if __name__ == "__main__":
    main()
