"""Builds shop.duckdb, the tables of test 4, from the raw files of Olist (licence CC BY-NC-SA 4.0). The raw files are not here, see ../README.md.
   python build.py <folder with the raw CSV files> [<where to write shop.duckdb>]        needs duckdb (1.5.5 was used)"""
import sys
from pathlib import Path

import duckdb

HERE, RAW = Path(__file__).resolve().parent, Path(sys.argv[1])
target = Path(sys.argv[2]) if sys.argv[2:] else HERE / "shop.duckdb"
target.unlink(missing_ok=True)
base = duckdb.connect(str(target))
base.execute("CREATE SCHEMA raw")
for name in ("customers", "order_items", "order_payments", "order_reviews", "orders", "products", "sellers"):
    base.execute(f"CREATE TABLE raw.{name} AS SELECT * FROM read_csv('{(RAW / f'olist_{name}_dataset.csv').as_posix()}', all_varchar = true, header = true, quote = '\"', escape = '\"')")
base.execute(f"CREATE TABLE raw.category_names AS SELECT * FROM read_csv('{(RAW / 'product_category_name_translation.csv').as_posix()}', all_varchar = true, header = true, names = ['portuguese', 'english'])")
base.execute((HERE / "star.sql").read_text(encoding="utf-8"))
base.execute("DROP SCHEMA raw CASCADE")
base.execute("CHECKPOINT")
for (table,) in base.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'shop_star' ORDER BY 1").fetchall():
    print(table, base.execute(f"SELECT COUNT(*) FROM shop_star.{table}").fetchone()[0], [c[0] for c in base.execute(f"DESCRIBE shop_star.{table}").fetchall()])
