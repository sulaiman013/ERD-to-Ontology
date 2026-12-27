"""Builds everything in the lakehouse from zero: raw, clean, star, the descriptions, and the helper tables of the semantic model and of the ontology.

    python data/build.py --print     writes the SQL that Spark will run to a temporary folder, sends nothing
    python data/build.py             uploads the files, runs ONE Spark notebook (about five minutes, below 1 CU-hour), sets the keys, then runs the tests
    python data/build.py --things    only the eight helper tables of the ontology (schema acme_things, their SQL stands in ../ontology-design/model.yml)
    python data/build.py --after     only what comes after Spark: the capitals of the raw tables, and the keys

A lakehouse can be written by Spark only, its SQL analytics endpoint reads. So the notebook `acme_build` runs the shared files 2_clean.sql and
3_star.sql in Fabric. They are those of Part 7, letter for letter. Two things are done to the text on its way, by program:
- the keys are taken out of CREATE TABLE and set afterwards in T-SQL (Fabric has them there, NOT ENFORCED)
- the sentences of ../descriptions/descriptions.json are written behind the tables and columns of the star, as real comments
"""
import base64
import csv
import importlib
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import yaml

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OURS = HERE.parent
sys.path[:0] = [str(OURS), str(HERE)]
import fabric

parts = importlib.import_module("4_parts")
FILES = sorted((OURS.parent / "data" / "csv").glob("*.csv"))
SCHEMAS = ("acme_raw", "acme_clean", "acme_star", "acme_parts", "acme_things")
BOX, NOTEBOOK = "Files/acme_build", "acme_build"
# The one comment that every setup from the star upwards gets, word for word, as in Part 7.
REPORTED = "The day the claim was reported to us. It was never recorded: the column is empty in every row. The day a claim was opened is not the day it was reported."
WORDS = json.loads((OURS / "descriptions" / "descriptions.json").read_text(encoding="utf-8"))
KEY = re.compile(r",\s*CONSTRAINT (\w+) (PRIMARY|FOREIGN) KEY \((\w+)\)(?: REFERENCES ([\w.]+))?")


def text_of(name):
    return re.sub(r"\s--\s.*", "", re.sub(r"^\s*--.*\n?", "", (HERE / name).read_text(encoding="utf-8"), flags=re.M))


def cut(text):
    return [s.strip() for s in re.split(r";\s*(?:\n|$)", text) if s.strip()]


def quoted(said):
    return "'" + said.replace("\\", "\\\\").replace("'", "\\'") + "'"


def raw():
    pattern, out = text_of("1_raw.sql"), []
    for file in FILES:
        with open(file, encoding="utf-8", newline="") as opened:
            columns = next(csv.reader(opened))
        out += cut(pattern.format(table=file.stem, columns=", ".join(columns)))
    return out


def star():
    """3_star.sql without keys, with comments."""
    out = []
    for statement in cut(text_of("3_star.sql")):
        head = re.match(r"CREATE OR REPLACE TABLE acme_star\.(\w+) \(", statement)
        if head:
            about = WORDS[head[1]]
            statement = KEY.sub("", statement)
            body, seen = statement[head.end():].rstrip(") \n"), []

            def one(m):
                seen.append(m[1])
                return f"{m[0]} COMMENT {quoted(about['columns'][m[1]])}"
            body = re.sub(r"\b(\w+) (?:BIGINT|STRING|DATE|INT|BOOLEAN|DECIMAL\(\d+,\s*\d+\)?)(?: NOT NULL)?", one, body + (")" if body.count("(") > body.count(")") else ""))
            assert seen == list(about["columns"]), (head[1], seen)
            statement = f"{head[0]}{body}) USING DELTA COMMENT {quoted(about['description'])}"
        out.append(statement)
    return out


def keys():
    """The keys of 3_star.sql in T-SQL."""
    out, primary = [], {}
    for statement in cut(text_of("3_star.sql")):
        head = re.match(r"CREATE OR REPLACE TABLE (acme_star\.\w+) \(", statement)
        for name, kind, column, other in KEY.findall(statement) if head else []:
            if kind == "PRIMARY":
                primary[head[1]] = column
                out.append(f"ALTER TABLE {head[1]} ADD CONSTRAINT {name} PRIMARY KEY NONCLUSTERED ({column}) NOT ENFORCED")
            else:
                out.append(f"ALTER TABLE {head[1]} ADD CONSTRAINT {name} FOREIGN KEY ({column}) REFERENCES {other} ({primary[other]}) NOT ENFORCED")
    return sorted(out, key=lambda s: "FOREIGN" in s)


CODE = '''import json, re, time, traceback
BOX = "Files/acme_build"
out = {"spark": spark.version, "seconds": {}, "loose": []}
read = lambda name: json.loads(spark.read.text(f"{BOX}/{name}", wholetext=True).collect()[0][0])

def run(statement):
    try:
        spark.sql(statement)
    except Exception as error:          # days between two dates into a whole number: Databricks allows it, open Spark only with the older rule
        if "INTERVAL" not in str(error):
            raise
        spark.conf.set("spark.sql.storeAssignmentPolicy", "LEGACY")
        spark.sql(statement)
        spark.conf.set("spark.sql.storeAssignmentPolicy", "ANSI")
        out["loose"].append(statement[:60])

try:
    plan = read("plan.json")
    for schema in plan["schemas"]:
        spark.sql(f"CREATE SCHEMA IF NOT EXISTS {schema}")
    for name in plan["files"]:
        spark.read.option("header", True).option("escape", '"').option("multiLine", True).csv(f"{BOX}/csv/{name}.csv").createOrReplaceTempView(f"{name}_csv")
    for step in plan["steps"]:
        start = time.time()
        for statement in plan[step]:
            run(statement)
        out["seconds"][step] = round(time.time() - start, 1)
    out["rows"] = {f"{s}.{t.name}": spark.table(f"{s}.{t.name}").count() for s in plan["count"] for t in spark.catalog.listTables(s) if not t.isTemporary}
    out["good"] = True
except Exception as error:
    out["good"], out["error"] = False, (str(error)[:3000] + "\\n" + traceback.format_exc()[-1500:])
notebookutils.fs.put(f"{BOX}/result.json", json.dumps(out), True)
notebookutils.notebook.exit("good" if out["good"] else "NOT good")
'''


def notebook():
    """The definition of the notebook. The ids of workspace and lakehouse go in while it is sent and are saved nowhere here."""
    home = {"default_lakehouse": fabric.item(fabric.LAKEHOUSE, "Lakehouse"), "default_lakehouse_name": fabric.LAKEHOUSE, "default_lakehouse_workspace_id": fabric.workspace()}
    book = {"nbformat": 4, "nbformat_minor": 5, "metadata": {"kernel_info": {"name": "synapse_pyspark"}, "language_info": {"name": "python"}, "dependencies": {"lakehouse": home}},
            "cells": [{"cell_type": "code", "id": "build", "metadata": {}, "outputs": [], "execution_count": None, "source": CODE.splitlines(keepends=True)}]}
    return {"format": "ipynb", "parts": [{"path": "notebook-content.ipynb", "payloadType": "InlineBase64", "payload": base64.b64encode(json.dumps(book).encode()).decode()}]}


def run_notebook():
    where, there = f"{fabric.FABRIC}workspaces/{fabric.workspace()}/", fabric.item(NOTEBOOK, "Notebook")
    if there:
        fabric.operation(fabric.call("POST", f"{where}notebooks/{there}/updateDefinition", {"definition": notebook()}))
    else:
        fabric.operation(fabric.call("POST", f"{where}notebooks", {"displayName": NOTEBOOK, "description": "Made-up insurance data: raw, clean, star.", "definition": notebook()}))
    start = time.time()
    job = {k.lower(): v for k, v in fabric.call("POST", f"{where}items/{fabric.item(NOTEBOOK, 'Notebook')}/jobs/instances?jobType=RunNotebook", {}, tries=(None,))[1].items()}["location"]
    while True:
        time.sleep(10)
        state = fabric.call("GET", job)[0]
        if state["status"] not in ("NotStarted", "InProgress"):
            return state["status"], round(time.time() - start), state.get("failureReason")
        if time.time() - start > 1500:
            fabric.call("POST", job + "/cancel", {})
            return "stopped by us after 25 minutes", 1500, None


def plan():
    return {"schemas": SCHEMAS, "count": SCHEMAS, "steps": ["raw", "clean", "star", "parts", "things"], "files": [f.stem for f in FILES], "raw": raw(), "clean": cut(text_of("2_clean.sql")), "star": star(), "parts": parts.statements(), "things": things()}


def things():
    """The eight tables that the ontology is bound to, beside the star."""
    model = yaml.safe_load((OURS / "ontology-design" / "model.yml").read_text(encoding="utf-8"))
    return [f"CREATE OR REPLACE TABLE {h['name']} USING DELTA AS\n{h['sql']}" for h in model["helper_tables"]]


def capitals():
    """Spark writes every name of a table in small letters. T-SQL minds capitals here, and the chatbot reads the names as they stand in the files, as on
    every platform. So the folders of the raw tables get their names back. In two steps, because only the capitals differ."""
    there, done = {n for n, is_folder in fabric.folder("Tables/acme_raw") if is_folder}, 0
    for file in FILES:
        if file.stem not in there and file.stem.lower() in there:
            fabric.rename(f"Tables/acme_raw/{file.stem.lower()}", f"Tables/acme_raw/{file.stem}__")
            fabric.rename(f"Tables/acme_raw/{file.stem}__", f"Tables/acme_raw/{file.stem}")
            done += 1
    print(f"{done} raw tables have their capitals back")


def sync():
    """T-SQL sees the tables only after its endpoint has looked at OneLake again. Once a single table failed because another look was under way, so it is asked up to four times."""
    for _ in range(4):
        found = fabric.refresh_endpoint()["value"]
        bad = [t["tableName"] for t in found if t["status"] not in ("Success", "NotRun")]
        if not bad:
            return
        time.sleep(20)
    sys.exit(f"these tables do not show in T-SQL: {bad}")


def set_keys():
    sync()
    for statement in keys():
        try:
            fabric.run(statement)
        except fabric.FabricError as error:
            if "already" not in str(error):
                raise
    print(f"{len(keys())} keys are set")


def main():
    if "--print" in sys.argv:
        path = Path(tempfile.mkdtemp()) / "plan.sql"
        path.write_text("\n".join(f"-- {k}\n" + ";\n\n".join(v) + ";\n" for k, v in plan().items() if k in ("raw", "clean", "star", "parts", "things")) + ";\n".join(keys()), encoding="utf-8")
        return print(path)
    if "--things" in sys.argv:
        spark({**plan(), "schemas": ["acme_things"], "count": ["acme_things"], "steps": ["things"], "files": []})
        return sync()
    if "--after" in sys.argv:
        capitals()
        return set_keys()
    for name in {n for n, _ in fabric.folder("Tables/acme_raw")} & {f.stem for f in FILES} if "acme_raw" in dict(fabric.folder("Tables")) else ():        # a second build: Spark looks for small letters
        fabric.rename(f"Tables/acme_raw/{name}", f"Tables/acme_raw/{name}__")
        fabric.rename(f"Tables/acme_raw/{name}__", f"Tables/acme_raw/{name.lower()}")
    sent = sum(fabric.upload(f.read_bytes(), f"{BOX}/csv/{f.name}") for f in FILES)
    print(f"{len(FILES)} files, {sent:,} bytes", flush=True)
    spark(plan())
    capitals()
    set_keys()
    sys.exit(subprocess.call([sys.executable, str(HERE / "test_star.py")]))


def spark(what):
    fabric.upload(json.dumps(what), f"{BOX}/plan.json")
    word, seconds, why = run_notebook()
    print(f"notebook: {word} after {seconds} s", why or "", flush=True)
    result = json.loads(fabric.download(f"{BOX}/result.json"))
    print(json.dumps(result, indent=1)[:4000], flush=True)
    if not result["good"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
