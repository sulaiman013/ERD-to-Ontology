"""The star in DuckDB, built by the scripts of Part 7, once, and kept in the scratchpad."""
import sys, duckdb
from pathlib import Path
sys.dont_write_bytecode = True
P = Path(__file__).resolve().parents[3]
F = Path(__file__).parent / "star.duckdb"
def star():
    if not F.exists():
        sys.path.insert(0, str(P / "part-7/data"))
        import local
        base = local.build()
        base.execute(f"ATTACH '{F.as_posix()}' AS keep")
        for s, t in base.execute("select table_schema, table_name from information_schema.tables where table_schema like 'acme%'").fetchall():
            base.execute(f"CREATE SCHEMA IF NOT EXISTS keep.{s}")
            base.execute(f"CREATE TABLE keep.{s}.{t} AS SELECT * FROM {s}.{t}")
        base.execute("DETACH keep"); base.close()
    return duckdb.connect(str(F), read_only=True)
