"""Builds the three floors in Databricks from zero: raw, clean, star.

    python build.py            builds everything, then runs the tests
    python build.py --again    the same when the star is already there

It drops and creates the schemas acme_raw, acme_clean and acme_star and touches nothing else.
A rebuild wipes the descriptions of later floors, and for a minute or two the star is gone.
"""
import csv
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import dbx

FILES = sorted((HERE.parent.parent / "data" / "csv").glob("*.csv"))
VOLUME = "/Volumes/workspace/acme_raw/files"


def without_comments(text):
    """The workspace learns from the queries it sees, so our notes stay in the files."""
    return re.sub(r"^\s*--.*\n?", "", text, flags=re.M).strip()


def as_one(text):
    """Many statements sent as one script, so a floor costs one call."""
    return "BEGIN\n" + without_comments(text) + "\nEND"


def raw_script():
    pattern = without_comments((HERE / "1_raw.sql").read_text(encoding="utf-8"))
    parts = []
    for file in FILES:
        with open(file, encoding="utf-8", newline="") as opened:
            columns = next(csv.reader(opened))
        parts.append(pattern.format(table=file.stem, columns=", ".join(columns),
                                    schema=", ".join(f"{c} STRING" for c in columns)))
    return "\n".join(parts)


def main():
    if "--again" not in sys.argv and dbx.sql("SHOW SCHEMAS IN workspace LIKE 'acme_star'"):
        sys.exit("Stopped: the star is already there, and other floors build on it. "
                 "Run with --again to throw it away and build it again.")
    dbx.sql(as_one("".join(f"DROP SCHEMA IF EXISTS {s} CASCADE; CREATE SCHEMA {s};\n"
                           for s in ("acme_raw", "acme_clean", "acme_star"))
                   + "CREATE VOLUME acme_raw.files;"))
    with ThreadPoolExecutor(6) as pool:
        sent = sum(pool.map(lambda file: dbx.upload(file, f"{VOLUME}/{file.name}"), FILES))
    print(f"files: {len(FILES)}, {sent:,} bytes")
    for name, text in [("raw", raw_script()),
                       ("clean", (HERE / "2_clean.sql").read_text(encoding="utf-8")),
                       ("star", (HERE / "3_star.sql").read_text(encoding="utf-8"))]:
        dbx.sql(as_one(text))
        print(f"{name}: built")
    sys.exit(subprocess.call([sys.executable, str(HERE / "test_star.py")]))


if __name__ == "__main__":
    main()
