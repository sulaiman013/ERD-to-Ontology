"""What will the real run cost? Worked out from the tryout with the open questions here, and from three totals of Databricks that the task gave.
No answer to a question that counts is read, on no platform.

    python estimate.py
"""
import json
import statistics
import sys

from common import DEEPSEEK, PLACES, ROUND_4, RUNS, SETUPS, load

GIVEN = {"answers, dollars": 4.55, "second judge, dollars": 1.20, "queries asked": 10_000}        # the same 4,800 answers on Databricks
NODE = 4 * 0.538                # CU of one node: 4 cores, 0.538 CU each (learn.microsoft.com/fabric/enterprise/fabric-operations). Measured: 1 of 24 nodes in use, no pressure
DAX_MOST = 0.5 * 8              # CU-seconds for one DAX query at most: a query takes 1.07 s, of which 0.96 s is the way there and back, and one core counts as 8 CU
DAY = 16 * 24                   # CU-hours of one day: put the size of your own capacity here


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    seen = {}
    for path in sorted((PLACES["home"] / "runs-open").glob(f"{DEEPSEEK.split('/')[-1]}/*/*.json")):
        a = load(path)
        seen.setdefault(a["setup"], []).append(a)
    if not seen:
        raise SystemExit("There is no tryout yet.")
    mean = {s: statistics.mean(a["cost_usd"] for a in found) for s, found in seen.items()}
    asked = sum(len(s.get("statements") or []) for found in seen.values() for a in found for s in a["steps"])
    print(f"tryout: {sum(map(len, seen.values()))} answers, {sum(a['cost_usd'] for f in seen.values() for a in f):.3f} dollars, {asked} queries asked")
    base = {"raw_ontology": "raw", "star_ontology": "star_described", "layer_ontology": "layer", "view_from_ontology": "view_from_extras"}
    times = 100 * RUNS[DEEPSEEK]
    low = sum(times * mean.get(s, 2 * mean[base[s]] if s in base else 0) for s in SETUPS)
    extra = sum(times * mean.get(s, 0) for s in ROUND_4)
    judge_extra = GIVEN["second judge, dollars"] * (len(ROUND_4) * 400) / (len(SETUPS) * 400)
    print(f"DeepSeek, 3,600 answers: {low:.2f} dollars after the tryout, {GIVEN['answers, dollars']:.2f} on Databricks")
    print(f"the second judge: {GIVEN['second judge, dollars']:.2f}. The extra round: {extra:.2f} for 900 answers, {judge_extra:.2f} for its second judge")
    totals = [x + GIVEN["second judge, dollars"] + extra + judge_extra for x in (min(low, GIVEN["answers, dollars"]), max(low, GIVEN["answers, dollars"]))]
    print(f"together {totals[0]:.2f} to {totals[1]:.2f} dollars")
    hours = 2.5        # 3,600 answers with 8 at once took 1.5 s each in the tryout, so an hour and a half, Opus beside it an hour and a quarter. The ontology adds steps. Half an hour for the extra round
    tables = [NODE * hours, 2 * NODE * hours]
    dax = [0, GIVEN["queries asked"] * (3 / 12 + 0.05) * DAX_MOST / 3600]
    for name, (a, b) in {"T-SQL, one or two nodes awake for 2.5 hours": tables, "DAX, about 3,000 queries, at most": dax}.items():
        print(f"{name}: {a:.1f} to {b:.1f} CU-hours")
    a, b = tables[0] + dax[0], tables[1] + dax[1]
    print(f"together {a:.0f} to {b:.0f} CU-hours, {100 * a / DAY:.0f} to {100 * b / DAY:.0f} percent of a day of the capacity. The ontology costs nothing in the run: its words were read before, and the Eventhouse that came with it is deleted")


if __name__ == "__main__":
    main()
