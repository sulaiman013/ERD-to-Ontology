"""Writes descriptions.json as real comments on the tables and columns of the star, and reads them back.

    python apply.py             writes, then compares
    python apply.py --check     only compares
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import snow

WANTED = json.loads((HERE / "descriptions.json").read_text(encoding="utf-8"))


def text(words):
    return "'" + words.replace("\\", "\\\\").replace("'", "''") + "'"


def read_back():
    """{table: {"description", "columns": {column: comment}}} as it stands in Snowflake."""
    out = {t["t"].lower(): {"description": t["c"], "columns": {}} for t in snow.sql("SELECT table_name AS t, comment AS c FROM information_schema.tables WHERE table_schema = 'ACME_STAR' ORDER BY 1")}
    for row in snow.sql("SELECT table_name AS t, column_name AS n, comment AS c FROM information_schema.columns WHERE table_schema = 'ACME_STAR' ORDER BY table_name, ordinal_position"):
        out[row["t"].lower()]["columns"][row["n"].lower()] = row["c"]
    return out


if __name__ == "__main__":
    if "--check" not in sys.argv:
        for table, about in WANTED.items():
            snow.run(f"COMMENT ON TABLE acme_star.{table} IS {text(about['description'])}")
            columns = ", ".join(f"COLUMN {name} COMMENT {text(words)}" for name, words in about["columns"].items())
            snow.run(f"ALTER TABLE acme_star.{table} ALTER {columns}")
    there = read_back()
    same = there == WANTED
    print(f"{len(WANTED)} tables and {sum(len(t['columns']) for t in WANTED.values())} columns: the comments in Snowflake are {'word for word ours' if same else 'NOT the same'}")
    if not same:
        print([(t, c) for t in WANTED for c, w in WANTED[t]["columns"].items() if there.get(t, {}).get("columns", {}).get(c) != w][:5], set(there) ^ set(WANTED))
    sys.exit(0 if same else 1)
