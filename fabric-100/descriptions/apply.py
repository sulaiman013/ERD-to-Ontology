"""Are the sentences of descriptions.json real comments on the tables and columns of the star? They are written while the star is built
(../data/build.py). This program reads them back from the log that Delta keeps beside every table in OneLake, without a query.

    python apply.py --check
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent))
import fabric

WANTED = json.loads((HERE / "descriptions.json").read_text(encoding="utf-8"))


def read_back():
    """{table: {"description", "columns": {column: comment}}} as it stands in the lakehouse."""
    out = {}
    for table, is_folder in sorted(fabric.folder("Tables/acme_star")):
        if not is_folder:
            continue
        about = None
        for name, _ in sorted(fabric.folder(f"Tables/acme_star/{table}/_delta_log")):
            if name.endswith(".json"):
                for line in fabric.download(f"Tables/acme_star/{table}/_delta_log/{name}").decode("utf-8").splitlines():
                    about = json.loads(line).get("metaData") or about        # the last one counts
        out[table] = {"description": about.get("description"), "columns": {f["name"]: f["metadata"].get("comment") for f in json.loads(about["schemaString"])["fields"]}}
    return out


if __name__ == "__main__":
    there = read_back()
    same = there == WANTED
    print(f"{len(WANTED)} tables and {sum(len(t['columns']) for t in WANTED.values())} columns: the comments in the lakehouse are {'word for word ours' if same else 'NOT the same'}")
    if not same:
        print([(t, c) for t in WANTED for c, w in WANTED[t]["columns"].items() if there.get(t, {}).get("columns", {}).get(c) != w][:5], set(there) ^ set(WANTED))
    sys.exit(0 if same else 1)
