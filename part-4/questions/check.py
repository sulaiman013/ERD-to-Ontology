"""Run every query in the question files again and compare the numbers and the names.

    python check.py            from any folder; needs duckdb, no internet, no AI model
    python check.py --write    the same, and writes questions.sha256 when all is well

It prints ids and results only, never a question or an answer, so its output is
safe to share with somebody who must not see the sealed set.

The numbers and names of every accepted answer were worked out from the CSV files in
plain Python (writer-SEALED/csvdata.py). Here the SQL is run on the database. So when
this check passes, two ways that share no code agree.

What is compared, for every accepted answer and every typical wrong answer:
  - each stored number must come out of its query, in the same order, and so must each name
  - a query that returns one row must return exactly the stored numbers and names
  - "rows", where given, must be the number of rows of the query
It also checks the shape of the files: how many of each kind, the fields, at most six
numbers, no long dashes, that a wrong answer differs from an accepted one (they may be
equal only when "must_say" tells them apart), that asking back is allowed when more than
one answer is accepted, and that a question that needs no data has no query.
"""
import hashlib
import json
import os
import sys

import duckdb

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "..", "..", "data", "pilot.duckdb")
FILES = {"open.json": 2, "SEALED.json": 7}
KINDS = {"number": "N", "link": "L", "people": "P", "rule": "R"}
FIELDS = ["id", "kind", "question", "meaning", "accept", "needs_data", "ask_ok", "refuse_ok", "must_say", "bad"]
ANSWER = ["what", "numbers", "names", "rows", "sql"]


def is_number(v):
    return not isinstance(v, bool) and (isinstance(v, (int, float)) or hasattr(v, "quantize"))


def same(got, stored):
    """Stored numbers are rounded: 4 decimals below ten, otherwise 2."""
    return abs(got - stored) <= (0.00006 if abs(stored) < 10 else 0.006)


def in_order(cells, stored, equal):
    rest = iter(cells)
    return all(any(equal(c, s) for c in rest) for s in stored)


def compare(con, entry):
    if entry["sql"] is None:
        return "numbers, names or rows without a query" if entry["numbers"] or entry["names"] or entry["rows"] else None
    result = con.execute(entry["sql"]).fetchall()
    numbers = [float(v) for row in result for v in row if is_number(v)]
    names = [v for row in result for v in row if isinstance(v, str)]
    if not entry["numbers"] and not entry["names"]:
        return "a query, but nothing stored"
    if len(result) == 1 and (len(numbers) != len(entry["numbers"]) or len(names) != len(entry["names"])):
        return "the query returns other values than the ones stored"
    if not in_order(numbers, entry["numbers"], same):
        return "a stored number does not come out of the query"
    if not in_order(names, entry["names"], str.__eq__):
        return "a stored name does not come out of the query"
    if entry["rows"] is not None and entry["rows"] != len(result):
        return "wrong number of rows"
    return None


def main():
    con = duckdb.connect(DB, read_only=True)
    problems, queries, ids, prints = [], 0, [], []
    for name, each in FILES.items():
        raw = open(os.path.join(HERE, name), "rb").read()
        text = raw.decode("utf-8")
        questions = json.loads(text)
        if any(c in text for c in ("\u2014", "\u2013", "\\u2014", "\\u2013")):
            problems.append((name, "has a long dash"))
        kinds = {k: sum(q["kind"] == k for q in questions) for k in KINDS}
        if set(kinds.values()) != {each} or len(questions) != each * len(KINDS):
            problems.append((name, f"has {kinds}, expected {each} of each"))
        for q in questions:
            ids.append(q["id"])
            if list(q) != FIELDS or any(list(e) != ANSWER for e in q["accept"] + q["bad"]):
                problems.append((q["id"], "wrong fields"))
                continue
            if q["id"][0] != KINDS.get(q["kind"]):
                problems.append((q["id"], "id and kind do not fit"))
            if not q["accept"] and not q["refuse_ok"]:
                problems.append((q["id"], "nothing is accepted"))
            if len(q["accept"]) > 1 and not q["ask_ok"]:
                problems.append((q["id"], "two answers accepted, but asking is not"))
            if q["refuse_ok"] and not q["must_say"]:
                problems.append((q["id"], "may be refused, but no reason is asked for"))
            if not q["needs_data"] and any(e["sql"] for e in q["accept"]):
                problems.append((q["id"], "needs no data, but has a query"))
            before = len(problems)
            for part in ("accept", "bad"):
                for i, entry in enumerate(q[part], 1):
                    if len(entry["numbers"]) > 6:
                        problems.append((q["id"], f"{part} {i}: more than six numbers"))
                    wrong = compare(con, entry)
                    queries += entry["sql"] is not None
                    if wrong:
                        problems.append((q["id"], f"{part} {i}: {wrong}"))
            for i, b in enumerate(q["bad"], 1):
                if q["must_say"] is None and b["sql"] and any((b["numbers"], b["names"]) == (a["numbers"], a["names"]) for a in q["accept"]):
                    problems.append((q["id"], f"bad {i} equals an accepted answer"))
            print(f"  {q['id']}: {len(q['accept'])} accepted, {len(q['bad'])} wrong, {'ok' if len(problems) == before else 'PROBLEM'}")
        digest = hashlib.sha256(raw).hexdigest()
        prints.append(f"{digest} *{name}")
        print(f"{name}: {kinds}, sha256 {digest}")
    if len(set(ids)) != len(ids):
        problems.append(("ids", "not unique"))
    print(f"{queries} queries run, {len(problems)} problems")
    for where, what in problems:
        print("  PROBLEM", where, what)
    stored = os.path.join(HERE, "questions.sha256")
    if "--write" in sys.argv and not problems:
        open(stored, "w", newline="\n").write("\n".join(prints) + "\n")
    elif os.path.exists(stored):
        print("fingerprint", "same as stored" if open(stored).read().split("\n")[:-1] == prints else "NOT the same as stored")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
