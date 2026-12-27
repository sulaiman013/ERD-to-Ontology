"""Writes descriptions.json as real comments on the tables and columns of the star in Unity Catalog, and reads them back.

    python apply.py             writes, then compares
    python apply.py --check     only compares
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import dbx

WANTED = json.loads((HERE / "descriptions.json").read_text(encoding="utf-8"))


def text(words):
    return "'" + words.replace("\\", "\\\\").replace("'", "\\'") + "'"


def read_back():
    """{table: {"description", "columns": {column: comment}}} as it stands in Unity Catalog."""
    out = {t["t"]: {"description": t["c"], "columns": {}} for t in dbx.sql("SELECT table_name AS t, comment AS c FROM acme.information_schema.tables WHERE table_schema = 'acme_star' ORDER BY 1")}
    for row in dbx.sql("SELECT table_name AS t, column_name AS n, comment AS c FROM acme.information_schema.columns WHERE table_schema = 'acme_star' ORDER BY table_name, ordinal_position"):
        out[row["t"]]["columns"][row["n"]] = row["c"]
    return out


if __name__ == "__main__":
    if "--check" not in sys.argv:
        lines = []
        for table, about in WANTED.items():
            lines.append(f"COMMENT ON TABLE acme_star.{table} IS {text(about['description'])};")
            lines += [f"COMMENT ON COLUMN acme_star.{table}.{name} IS {text(words)};" for name, words in about["columns"].items()]
        dbx.script("\n".join(lines))
    there = read_back()
    same = there == WANTED
    print(f"{len(WANTED)} tables and {sum(len(t['columns']) for t in WANTED.values())} columns: the comments in Unity Catalog are {'word for word ours' if same else 'NOT the same'}")
    if not same:
        print([(t, c) for t in WANTED for c, w in WANTED[t]["columns"].items() if there.get(t, {}).get("columns", {}).get(c) != w][:5], set(there) ^ set(WANTED))
    sys.exit(0 if same else 1)
