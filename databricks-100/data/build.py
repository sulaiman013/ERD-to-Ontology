"""Builds the three floors in Databricks from zero: raw, clean, star. In the catalog `acme`, beside Part 6 and without touching it.

    python build.py              builds everything, then runs the tests
    python build.py --again      the same when the star is already there

2_clean.sql and 3_star.sql are the files of Part 7, letter for letter: the same SQL runs in DuckDB, Snowflake and Databricks.
"""
import csv
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import dbx

FILES = sorted((HERE.parent.parent / "data" / "csv").glob("*.csv"))
SCHEMAS = ("acme_raw", "acme_clean", "acme_star")
VOLUME = f"/Volumes/{dbx.CATALOG}/acme_raw/files"
# The one comment that every setup from the star upwards gets, word for word, as in Part 7.
REPORTED = "The day the claim was reported to us. It was never recorded: the column is empty in every row. The day a claim was opened is not the day it was reported."


def text_of(name):
    return (HERE / name).read_text(encoding="utf-8")


def raw_script():
    pattern, parts = dbx.without_comments(text_of("1_raw.sql")), []
    for file in FILES:
        with open(file, encoding="utf-8", newline="") as opened:
            columns = next(csv.reader(opened))
        parts.append(pattern.format(table=file.stem, columns=", ".join(columns), schema=", ".join(f"{c} STRING" for c in columns)))
    return "\n".join(parts)


def main():
    dbx.run(f"CREATE CATALOG IF NOT EXISTS {dbx.CATALOG}")
    if "--again" not in sys.argv and dbx.sql(f"SHOW SCHEMAS IN {dbx.CATALOG} LIKE 'acme_star'"):
        sys.exit("Stopped: the star is already there, and other floors build on it. Run with --again to build it again.")
    dbx.script("".join(f"DROP SCHEMA IF EXISTS {s} CASCADE; CREATE SCHEMA {s};\n" for s in SCHEMAS) + "CREATE VOLUME acme_raw.files;")
    with ThreadPoolExecutor(6) as pool:
        sent = sum(pool.map(lambda file: dbx.upload(file, f"{VOLUME}/{file.name}"), FILES))
    print(f"files: {len(FILES)}, {sent:,} bytes")
    for name, text in (("raw", raw_script()), ("clean", text_of("2_clean.sql")), ("star", text_of("3_star.sql"))):
        dbx.script(text)
        print(f"{name}: built")
    dbx.run(f"COMMENT ON COLUMN acme_star.fact_claim.reported_date IS '{REPORTED}'")
    sys.exit(subprocess.call([sys.executable, str(HERE / "test_star.py")]))


if __name__ == "__main__":
    main()
