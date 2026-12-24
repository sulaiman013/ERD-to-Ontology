"""Write context/model.json from the live Insurance model.

    python describe_model.py

The file is made from what the engine reports, so it always matches the open model. Never edit it by hand.
"""
import json
import os
import sys

from engine import run_dax

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "context", "model.json")
ARROW = {"OneDirection": "single", "BothDirections": "both"}


def info(view, fields):
    """Rows of one INFO.VIEW function as dictionaries, with only the fields asked for."""
    picked = ", ".join(f'"{name}", [{source}]' for name, source in fields.items())
    result = run_dax(f"EVALUATE SELECTCOLUMNS(INFO.VIEW.{view}(), {picked})")
    return [dict(zip(fields, row)) for row in result["rows"]]


def text(value):
    return value or ""


def describe():
    tables = info("TABLES", {"name": "Name", "description": "Description", "hidden": "IsHidden"})
    columns = info("COLUMNS", {"table": "Table", "name": "Name", "type": "DataType", "description": "Description", "hidden": "IsHidden"})
    relationships = info("RELATIONSHIPS", {
        "from_table": "FromTable", "from_column": "FromColumn", "from_many": "FromCardinality",
        "to_table": "ToTable", "to_column": "ToColumn", "to_many": "ToCardinality",
        "direction": "CrossFilteringBehavior", "active": "IsActive"})
    measures = info("MEASURES", {"name": "Name", "table": "Table", "description": "Description",
                                 "format": "FormatString", "hidden": "IsHidden", "expression": "Expression"})
    return {
        "tables": [{
            "name": t["name"], "description": text(t["description"]), "hidden": bool(t["hidden"]),
            "columns": [{"name": c["name"], "type": c["type"], "description": text(c["description"]), "hidden": bool(c["hidden"])}
                        for c in columns if c["table"] == t["name"] and not c["name"].startswith("RowNumber-")],
        } for t in tables],
        "relationships": [{
            "from_table": r["from_table"], "from_column": r["from_column"],
            "to_table": r["to_table"], "to_column": r["to_column"],
            "cardinality": f"{r['from_many']} to {r['to_many']}".lower(),
            "cross_filter_direction": ARROW.get(r["direction"], r["direction"]), "active": bool(r["active"]),
        } for r in relationships],
        "measures": [{
            "name": m["name"], "table": m["table"], "description": text(m["description"]),
            "format": text(m["format"]), "hidden": bool(m["hidden"]), "expression": text(m["expression"]).strip(),
        } for m in measures],
    }


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    model = describe()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(model, f, ensure_ascii=False, indent=2)
        f.write("\n")
    columns = sum(len(t["columns"]) for t in model["tables"])
    print(f"{OUT}: {len(model['tables'])} tables, {columns} columns, "
          f"{len(model['relationships'])} relationships, {len(model['measures'])} measures")
    missing = [t["name"] for t in model["tables"] if not t["hidden"] and not t["description"]]
    missing += [f"{t['name']}[{c['name']}]" for t in model["tables"] for c in t["columns"] if not c["hidden"] and not c["description"]]
    missing += [f"[{m['name']}]" for m in model["measures"] if not m["hidden"] and not m["description"]]
    print("Visible and without a description:", ", ".join(missing) or "none")


if __name__ == "__main__":
    main()
