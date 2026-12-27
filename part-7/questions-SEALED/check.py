"""Runs every stored query again and compares it with the stored answer. Usage: python check.py"""
import datetime, decimal, json, sys
from collections import Counter
from pathlib import Path
import duckdb

HERE = Path(__file__).resolve().parent
con = duckdb.connect(str(HERE.parents[1] / "data" / "pilot.duckdb"), read_only=True)

def plain(v):
    if isinstance(v, (int, float, decimal.Decimal)) and not isinstance(v, bool):
        return round(float(v), 4)
    if isinstance(v, (datetime.date, datetime.datetime)):
        return str(v)[:10]
    return v

def run(sql):
    return [[plain(v) for v in row] for row in con.execute(sql).fetchall()]

bad = queries = 0
def compare(where, got, want):
    global bad
    if got != want:
        bad += 1
        print("DIFFERENT", where, "| now:", got, "| stored:", want)

for name, path, size in (("sealed", HERE / "questions.json", 36), ("open", HERE.parent / "questions-open" / "questions.json", 8)):
    text = path.read_text(encoding="utf8")
    qs = json.loads(text)
    compare(name + " number of questions", len(qs), size)
    compare(name + " ids are unique", len({q["id"] for q in qs}), size)
    compare(name + " long dashes", text.count("\u2013") + text.count("\u2014"), 0)
    if name == "sealed":
        compare("questions per person", sorted(Counter(q["person"] for q in qs).values()), [6] * 6)
        compare("questions per kind", dict(Counter(q["kind"] for q in qs)), {"number": 10, "word": 8, "connection": 4, "limit": 14})
        compare("reasons are all different", len({q["limit_reason"] for q in qs if q["kind"] == "limit"}), 14)
    for q in qs:
        compare(q["id"] + " has a reading", len(q["readings"]) > 0, True)
        for r in q["readings"]:
            one, two = run(r["query_1"]), run(r["query_2"])
            queries += 2
            compare(q["id"] + " query 1, " + r["reading"], one, r["result_1"])
            compare(q["id"] + " query 2, " + r["reading"], two, r["result_2"])
            compare(q["id"] + " the two ways, " + r["reading"], one, two)
            compare(q["id"] + " numbers", [v for row in one for v in row if isinstance(v, float)], r["numbers"])
            compare(q["id"] + " names", list(dict.fromkeys(v for row in one for v in row if isinstance(v, str))), r["names"])
        for w in q["known_wrong_results"]:
            queries += 1
            compare(q["id"] + " wrong result, " + w["what"], run(w["query"]), w["result"])
            compare(q["id"] + " a wrong result is not a right one, " + w["what"], any(w["result"] == r["result_1"] for r in q["readings"]), False)
    print(name, len(qs), "questions", dict(Counter(q["person"] for q in qs)), dict(Counter(q["kind"] for q in qs)))
print(queries, "queries run,", bad, "differences")
sys.exit(1 if bad else 0)
