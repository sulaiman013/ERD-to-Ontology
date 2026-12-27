"""The same three floors in DuckDB on this PC, built from the same SQL files. For proofs and for trying out, without Snowflake."""
import datetime
import decimal
import re
import threading
from pathlib import Path

import duckdb

HERE = Path(__file__).resolve().parent
CSV = HERE.parent.parent / "data" / "csv"


def build(schemas=("acme_star",)):
    """raw, clean, and the star under each of the names given."""
    base = duckdb.connect(":memory:", config={"disabled_optimizers": "common_subplan"})      # a fault in DuckDB 1.5.5, as in Part 3
    for schema in ("acme_raw", "acme_clean", *schemas):
        base.execute(f"CREATE SCHEMA {schema}")
    for file in CSV.glob("*.csv"):
        base.execute(f"CREATE TABLE acme_raw.{file.stem} AS SELECT * FROM read_csv('{file.as_posix()}', all_varchar = true, header = true)")
    base.execute(notes_out((HERE / "2_clean.sql").read_text(encoding="utf-8")))
    star = notes_out((HERE / "3_star.sql").read_text(encoding="utf-8"))
    # DuckDB checks foreign keys while it loads and wants the column named. Primary keys and NOT NULL stay and are checked here.
    star = re.sub(r",\s*CONSTRAINT \w+ FOREIGN KEY \(\w+\) REFERENCES [\w.]+", "", star)
    for schema in schemas:
        base.execute(star.replace("acme_star.", f"{schema}."))
    return base


def notes_out(text):
    return re.sub(r"--.*", "", text)


def plain(value):
    if isinstance(value, decimal.Decimal):
        return int(value) if value == value.to_integral_value() and value.as_tuple().exponent >= 0 else float(value)
    return value.isoformat() if isinstance(value, datetime.date) else value


class Local:
    """Behaves like snow.run: {"columns", "rows"}, and one statement at a time."""

    def __init__(self, base=None):
        self.base, self.lock = base or build(), threading.Lock()

    def run(self, statement, most=None):
        with self.lock:
            found = self.base.execute(statement)
            rows = found.fetchall()
            return {"columns": [c[0] for c in found.description], "rows": [[plain(v) for v in row] for row in rows[:most]], "more": most is not None and len(rows) > most, "ms": 0}
