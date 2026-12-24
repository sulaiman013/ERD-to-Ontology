"""Run every query in the question files again and compare the numbers.

    python check.py          from any folder; needs duckdb, no internet, no AI model

It prints ids and results only, never a question or an answer, so its output is
safe to share with somebody who must not see the sealed set.

What is compared, for every accepted answer and every typical wrong answer:
  - each stored number must come out of its query, in the same order
  - a query that returns one row must return exactly the stored numbers
  - "rows", where given, must be the number of rows of the query
It also checks the shape of the files: how many of each kind, the fields, at most
six numbers, no long dashes, and that a wrong answer differs from an accepted one
(they may be equal only when "must_say" tells them apart).
"""
import hashlib
import json
import os
import sys

import duckdb

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..", "..", "data", "pilot.duckdb")
FILES = {"open.json": {"hard": 3, "messy": 2, "trap": 3},
         "SEALED.json": {"hard": 10, "messy": 8, "trap": 8}}
FIELDS = ["id", "kind", "question", "meaning", "accept", "ask_ok", "refuse_ok", "must_say", "bad"]


def is_number(v):
    return not isinstance(v, bool) and (isinstance(v, (int, float)) or hasattr(v, "quantize"))


def same(got, stored):
    """Stored numbers are rounded: 4 decimals below ten, otherwise 2."""
    return abs(got - stored) <= (0.00006 if abs(stored) < 10 else 0.006)


def compare(con, entry):
    if entry["sql"] is None:
        return None if entry["numbers"] == [] else "numbers without a query"
    result = con.execute(entry["sql"]).fetchall()
    cells = [float(v) for row in result for v in row if is_number(v)]
    if len(result) == 1 and len(cells) != len(entry["numbers"]):
        return "the query returns other numbers than the ones stored"
    rest = iter(cells)
    if not entry["numbers"] or not all(any(same(c, n) for c in rest) for n in entry["numbers"]):
        return "a stored number does not come out of the query"
    if entry.get("rows") is not None and entry["rows"] != len(result):
        return "wrong number of rows"
    return None


def main():
    con = duckdb.connect(DB, read_only=True)
    problems, queries, ids = [], 0, []
    for name, expected in FILES.items():
        path = os.path.join(HERE, name)
        raw = open(path, "rb").read()
        questions = json.loads(raw.decode("utf-8"))
        if "\u2014" in raw.decode("utf-8") or "\u2013" in raw.decode("utf-8"):
            problems.append((name, "has a long dash"))
        kinds = {k: sum(q["kind"] == k for q in questions) for k in expected}
        if kinds != expected or len(questions) != sum(expected.values()):
            problems.append((name, f"has {kinds}, expected {expected}"))
        for q in questions:
            ids.append(q["id"])
            if list(q) != FIELDS:
                problems.append((q["id"], "wrong fields"))
            if not q["accept"] and not q["refuse_ok"]:
                problems.append((q["id"], "nothing is accepted"))
            for part in ("accept", "bad"):
                for i, entry in enumerate(q[part], 1):
                    if len(entry["numbers"]) > 6:
                        problems.append((q["id"], f"{part} {i}: more than six numbers"))
                    wrong = compare(con, entry)
                    queries += entry["sql"] is not None
                    if wrong:
                        problems.append((q["id"], f"{part} {i}: {wrong}"))
            for i, b in enumerate(q["bad"], 1):
                if q["must_say"] is None and any(b["numbers"] == a["numbers"] for a in q["accept"]):
                    problems.append((q["id"], f"bad {i} equals an accepted answer"))
        print(f"{name}: {kinds}, sha256 {hashlib.sha256(raw).hexdigest()}")
    if len(set(ids)) != len(ids):
        problems.append(("ids", "not unique"))
    print(f"{queries} queries run, {len(problems)} problems")
    for where, what in problems:
        print("  PROBLEM", where, what)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
