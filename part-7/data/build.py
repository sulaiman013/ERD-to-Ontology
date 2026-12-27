"""Builds the three floors in Snowflake from zero: raw, clean, star.

    python build.py              builds everything, then runs the tests
    python build.py --again      the same when the star is already there

It drops and creates the schemas acme_raw, acme_clean and acme_star in the database ACME and touches nothing else.
"""
import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import snow

FILES = sorted((HERE.parent.parent / "data" / "csv").glob("*.csv"))
SCHEMAS = ("acme_raw", "acme_clean", "acme_star")
# The one comment that every setup from the star upwards gets, word for word. The layer and the views use the same sentence.
REPORTED = "The day the claim was reported to us. It was never recorded: the column is empty in every row. The day a claim was opened is not the day it was reported."


def main():
    if "--again" not in sys.argv and snow.sql("SHOW SCHEMAS LIKE 'ACME_STAR' IN DATABASE ACME"):
        sys.exit("Stopped: the star is already there, and views and agents build on it. Run with --again to build it again.")
    for schema in SCHEMAS:
        snow.run(f"CREATE OR REPLACE SCHEMA {schema}")
    snow.run("CREATE OR REPLACE STAGE acme_raw.files")
    snow.run(f"PUT 'file://{FILES[0].parent.as_posix()}/*.csv' @acme_raw.files AUTO_COMPRESS = TRUE OVERWRITE = TRUE")
    pattern = snow.without_comments((HERE / "1_raw.sql").read_text(encoding="utf-8"))
    for file in FILES:
        with open(file, encoding="utf-8", newline="") as opened:
            columns = next(csv.reader(opened))
        snow.script(pattern.replace("{table}", file.stem).replace("{columns}", ", ".join(f"{c} VARCHAR" for c in columns)))
    print(f"raw: {len(FILES)} tables")
    print("clean:", snow.script((HERE / "2_clean.sql").read_text(encoding="utf-8")), "statements")
    print("star:", snow.script((HERE / "3_star.sql").read_text(encoding="utf-8")), "statements")
    snow.run(f"COMMENT ON COLUMN acme_star.fact_claim.reported_date IS '{REPORTED}'")
    sys.exit(subprocess.call([sys.executable, str(HERE / "test_star.py")]))


if __name__ == "__main__":
    main()
