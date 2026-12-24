"""Proves score.py: the same answers must get the same verdicts as in Part 1, now read from saved rows.

    python test_score.py

1. Every test of Part 1 (the ten right answers, the 55 wrong versions, changes of form, rounding) is run again.
   The result of its SQL is saved the way a DAX result is saved: dates as text, no decimals type. Once more with every number as 42.0.
2. All 540 real answers of Part 1 go the same way and must get the verdict that Part 1 published.
3. What only exists in Part 2: which measures a query used, the numbers of Part 0, and answers without rows.
"""
import csv
import datetime
import importlib.util
import json
import pathlib
import sys
import tempfile
from decimal import Decimal

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
PART1 = HERE / "../part-1"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mine = load("part2_score", HERE / "score.py")
sys.modules.pop("score", None)
print("Part 1's own tests first:")
theirs = load("part1_tests", PART1 / "test_score.py")        # runs all of them and stops if one fails
key, part1 = theirs.KEY, mine.part1
box, bad, done = pathlib.Path(tempfile.mkdtemp(prefix="score2-test-")), [], {}
MEASURES = [{"name": n, "table": t} for n, t in (("Total Loss", "Claims"), ("Loss Ratio", "Claims"), ("Premium", "Coverage Years"), ("Policies", "_Measures"))]


def as_dax(v, floats):
    """A value the way engine.py hands it over."""
    if isinstance(v, Decimal) or (floats and isinstance(v, int) and not isinstance(v, bool)):
        return float(v)
    return v.isoformat() if isinstance(v, (datetime.date, datetime.datetime)) else v


def save(where, qid, n, **answer):
    folder = box / where / "test-model" / "model"
    folder.mkdir(parents=True, exist_ok=True)
    body = {"model": "test-model", "context": "model", "question_id": qid, "run": n, "action": "dax", "dax": "EVALUATE X", "message": "", "first_error": None, "cost_usd": 0, "ms": 0}
    (folder / f"{qid}-{n}.json").write_text(json.dumps(body | answer), encoding="utf-8")


def compare(label, where, wanted):
    """wanted: (question, run) to the row Part 1 gave."""
    _, results = mine.score_all(box / where, MEASURES, key)
    for r in results:
        old = wanted[(r["question_id"], r["run"])]
        for k in ("verdict", "cause", "matched_version", "result_rows", "note"):
            if str(r[k]) != str(old[k]):
                bad.append(f"{label} {r['question_id']}-{r['run']}: {k} was '{old[k]}', now '{r[k]}'. {r['detail'][:150]}")
    if len(results) != len(wanted):
        bad.append(f"{label}: {len(results)} scored, {len(wanted)} wanted")
    done[label] = len(results)


# ---------------------------------------------------------------- 1 and 2. the same answers, the same verdicts
con = part1.open_database()


def replay(where, qid, n, a, floats=False):
    if a["action"] != "sql" or not a.get("sql"):
        return save(where, qid, n, action=a["action"], message=a.get("message"), first_error=a.get("first_error"))
    rows, problem = part1.run_sql(con, a["sql"])
    if rows is None:
        return save(where, qid, n, dax=a["sql"], rows=None, error=problem, first_error=a.get("first_error"))
    save(where, qid, n, dax=a["sql"], rows=[[as_dax(v, floats) for v in r] for r in rows], row_count=len(rows), first_error=a.get("first_error"))


for floats in (False, True):
    where = "tests-floats" if floats else "tests"
    for label, qid, n, *_ in theirs.tests:
        replay(where, qid, n, json.loads((pathlib.Path(theirs.folder) / f"{qid}-{n}.json").read_text(encoding="utf-8")), floats)
    compare("Part 1's tests" + (", every number as 42.0" if floats else ""), where, theirs.got)
for name, runs, results in (("round 1", "runs", "results.csv"), ("round 2", "runs-2", "round-2/results.csv"), ("round 3", "runs-3", "round-3/results.csv")):
    with open(PART1 / results, newline="", encoding="utf-8") as f:
        published = list(csv.DictReader(f))
    wanted = {}
    for i, r in enumerate(published):        # one folder, so every answer gets its own run number
        n = 1000 + i
        wanted[(r["question_id"], n)] = r
        replay(name, r["question_id"], n, json.loads((PART1 / runs / r["model"] / r["context"] / f"{r['question_id']}-{r['run']}.json").read_text(encoding="utf-8")))
    compare(f"real answers, {name}", name, wanted)
con.close()


# ---------------------------------------------------------------- 3a. a measure of the model, or its own sum
def uses(dax, used, how):
    got = mine.measures_used(dax, MEASURES)
    if got != used or mine.how(dax, got) != how:
        bad.append(f"measures used: wanted {used} {how}, got {got} {mine.how(dax, got)}\n      {dax}")
    done["queries read for measures"] = done.get("queries read for measures", 0) + 1


uses('EVALUATE ROW("x", [Loss Ratio])', ["Loss Ratio"], "measure")
uses('EVALUATE SUMMARIZECOLUMNS(Policy[No], "Loss Ratio", [Loss Ratio]) ORDER BY [Loss Ratio]', ["Loss Ratio"], "measure")
uses('EVALUATE SUMMARIZECOLUMNS(Policy[No], "loss ratio", DIVIDE([total loss], [Premium]))', ["Premium", "Total Loss"], "measure")
uses('EVALUATE ROW("Total Loss", SUM(Claims[Amount]))', [], "own sum")
uses('EVALUATE VAR t = ADDCOLUMNS(VALUES(Policy[No]), "Total Loss", SUMX(Claims, Claims[Amount])) RETURN FILTER(t, [Total Loss] > 0)', [], "own sum")
uses('EVALUATE ROW("Total Loss", CALCULATE([Total Loss], Policy[Year] = 2022))', ["Total Loss"], "measure")
uses("DEFINE MEASURE Claims[Total Loss] = SUM(Claims[Amount]) EVALUATE ROW(\"Total Loss\", [Total Loss])", [], "own sum")
uses("DEFINE MEASURE 'Claims'[My Ratio] = DIVIDE([Total Loss], SUM('Coverage Years'[Premium Paid])) EVALUATE ROW(\"x\", [My Ratio])", ["Total Loss"], "measure and own sum")
uses("EVALUATE ROW(\"x\", SUM('Coverage Years Raw'[Premium]))", [], "own sum")
uses("EVALUATE ROW(\"x\", 'Claims'[Total Loss] + Claims[Loss Ratio])", ["Loss Ratio", "Total Loss"], "measure")
uses('EVALUATE ROW("x", AVERAGEX(VALUES(Policy[No]), [Premium])) // [Total Loss]', ["Premium"], "measure and own sum")
uses('EVALUATE ROW("the [Total Loss] is", 1)', [], "neither")
uses("EVALUATE VAR a = [Policies] RETURN {a}", ["Policies"], "measure")
uses("EVALUATE DISTINCT(Agent[Name])", [], "neither")

# ---------------------------------------------------------------- 3b. the numbers of Part 0
stored = {q["id"]: q for q in theirs.STORED}["Q5"]
files = {"right": stored["right_file"]} | {w["name"]: w["file"] for w in stored["wrong_versions"]}
for shown, name in mine.PART_0.items():
    head, rows = theirs.stored(files[name])
    typed = [(number, int(agent), float(ratio)) for number, agent, ratio in rows]
    for label, version in {"fraction": typed, "percent, one decimal": [(a, b, round(c * 100, 1)) for a, b, c in typed], "id of the policy": [({v: k for k, v in key.policy_id.items()}[a], b, c) for a, b, c in typed], "number, not text": [(int(a), b, c) for a, b, c in typed]}.items():
        got = mine.original_policy(key, version)
        done["numbers of Part 0"] = done.get("numbers of Part 0", 0) + 1
        if got != shown:
            bad.append(f"original policy, {name}, {label}: wanted {shown}, got {got}")
for rows, want in (([("31003000336", 2, 0.5)], "other"), ([("31003000337", 2, 0.158)], "policy not shown"), ([("31003000336", 0.158), ("31003000336", 0.68)], "15.8 and 68.0")):
    if (got := mine.original_policy(key, rows)) != want:
        bad.append(f"original policy: wanted {want}, got {got}")

# ---------------------------------------------------------------- 3c. answers that are not rows, and queries in DAX
CASES = [("asked", "", dict(action="ask", message="Which year?")), ("cannot", "", dict(action="cannot", message="No.")), ("error", "not a usable reply", dict(action="error")),
         ("error", "query failed", dict(rows=None, error="Column not found")), ("error", "query failed", dict(action="query", dax=None, rows=None, error="There is no measure called \"X\" in the list.", first_error="x", first_error_from="translator")),
         ("wrong", "too many rows", dict(rows=[[1]] * 5, row_count=200_001)), ("wrong", "no rows", dict(rows=[], row_count=0)), ("wrong", "unmatched", dict(rows=[[None]], row_count=1)),
         ("right", "", dict(rows=[[3000]], row_count=1)), ("right", "", dict(rows=[[3000.0]], row_count=1)), ("right", "", dict(action="query", dax='EVALUATE SUMMARIZECOLUMNS("@Policies", [Policies])', rows=[["3,000"]], row_count=1)),
         ("wrong", "guessed a code", dict(dax="EVALUATE ROW(\"x\", COUNTROWS(FILTER('Party Role', 'Party Role'[Party Role Code] = \"AGENT\")))", rows=[[None]], row_count=1)),
         ("wrong", "guessed a code", dict(dax="EVALUATE ROW(\"x\", CALCULATE([Policies], 'Party Role'[Party Role Code] IN {\"AGENT\"}))", rows=[[None]], row_count=1))]
for i, (_, _, answer) in enumerate(CASES):
    save("cases", "Q1", i + 1, **answer)
_, results = mine.score_all(box / "cases", MEASURES, key)
for (verdict, cause, _), r in zip(CASES, results):
    if (r["verdict"], r["cause"]) != (verdict, cause):
        bad.append(f"case {r['run']}: wanted {verdict} [{cause}], got {r['verdict']} [{r['cause']}] {r['detail']}")
if results[10]["how"] != "measure" or results[4]["first_error_from"] != "translator":
    bad.append("a choice must count as using its measures, and keep who refused it")
done["other answers"] = len(CASES)

# ---------------------------------------------------------------- 3d. the summary has every level, in the order of the design
for level in mine.LEVELS:
    folder = box / "levels" / "test-model" / level
    folder.mkdir(parents=True)
    (folder / "Q1-1.json").write_text(json.dumps({"action": "query" if level == "measures_only" else "dax", "dax": "EVALUATE ROW(\"x\", COUNTROWS(Policy))", "rows": [[3000]], "row_count": 1}), encoding="utf-8")
_, results = mine.score_all(box / "levels", MEASURES, key)
text = mine.summary(key, results)
if [r["context"] for r in results] != ["model", "model_page", "model_measures", "measures_only"] or "| Question | model | model_page | model_measures | measures_only |" not in text:
    bad.append("the summary must show the four levels in order")
if [h for h in ("model", "model_page", "model_measures", "measures_only") if f"## `{h}`: a measure of the model, or its own sum" in text] != ["model", "model_page", "model_measures"]:
    bad.append("the three levels that write DAX need the count of measures and own sums")
done["levels in the summary"] = len(results)

print("\nPart 2, from saved rows:")
for label, k in done.items():
    print(f"  {label}: {k}")
if bad:
    raise SystemExit(f"{len(bad)} FAILED\n  " + "\n  ".join(bad[:40]))
print("all passed")
