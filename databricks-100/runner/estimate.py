"""What the run that counts will use. Asks nobody. Reads only money, time, tokens and counts out of saved answers, no question and no reply.

    python estimate.py

The yardstick is Snowflake's own run of the same 100 questions, because the loop and nine of the twelve prompts are the same there. The prompts of the
three setups with metric views are longer here, so their cost is raised by the tokens that both tryouts read in these setups.
The workspace gives no number for its quota and none for what is left.
"""
import json
import statistics
import sys
from collections import defaultdict

from common import DEEPSEEK, OPUS, PILOT, PLACES, ROUND_2, RUNS, SETUPS, load, questions

THEIRS = PILOT / "part-7" / "runner"
BEFORE = {"view": "view_from", "view_extras": "view_from_extras", "view_ontology": "view_from_ontology"}        # the names in our first tryout


def numbers(path):
    a = load(path)
    said = [x for s in a["steps"] for x in s.get("statements") or []]
    calls = [s for s in a["steps"] if s.get("action") in ("search_ontology", "open_entry") and s.get("kept") is not None]
    return (a["model"], a["setup"]), {"asked": len(said), "new": sum(not x["kept"] for x in said), "calls": len(calls), "new calls": sum(not s["kept"] for s in calls), "in": a["tokens_in"], "cost": a["cost_usd"], "seconds": a["seconds"]}


def means(folder, names=None):
    by = defaultdict(list)
    for p in folder.glob("*/*/*.json"):
        (model, setup), n = numbers(p)
        by[model, (names or {}).get(setup, setup)].append(n)
    return {k: {f: statistics.fmean(n[f] for n in rows) for f in rows[0]} | {"answers": len(rows)} for k, rows in by.items()}


def main():
    many, total = len(questions("hundred")), defaultdict(float)
    real, ours, theirs = means(THEIRS / "runs-hundred"), means(PLACES["home"] / "runs-open", BEFORE), means(THEIRS / "runs-open")
    print("setup | model | answers on Snowflake | statements, asked and new | ontology calls, asked and new | $ there | $ expected here | our tryout | seconds")
    for s in SETUPS:
        for m in (DEEPSEEK, OPUS):
            if (m, s) not in real:
                raise SystemExit(f"Snowflake has no answer yet for {s} with {m}.")
            one = dict(real[m, s])
            there = one["cost"]
            if s in ROUND_2:
                one["cost"] *= max(1, ours[DEEPSEEK, s]["in"] / theirs[DEEPSEEK, s]["in"])
            for k, v in one.items():
                total[m, k] += v * many * RUNS[m]
            tryout = f"{ours[m, s]['cost']:.5f}" if (m, s) in ours else ""
            print(f"{s} | {m.split('/')[-1]} | {one['answers']} | {one['asked']:.1f}, {one['new']:.1f} | {one['calls']:.1f}, {one['new calls']:.1f} | {there:.5f} | {one['cost']:.5f} | {tryout} | {one['seconds']:.0f}")
    both = lambda k: sum(total[m, k] for m in RUNS)
    used = [json.loads(x) for x in (PLACES["home"] / "usage.jsonl").read_text(encoding="utf-8").splitlines()]
    each = statistics.fmean(x["ms"] for x in used if x["kind"] == "sql") / 1000
    print(f"\n{many} questions x {len(SETUPS)} setups x {sum(RUNS.values())} answers = {many * len(SETUPS) * sum(RUNS.values()):,}")
    print(f"Databricks: {both('asked'):,.0f} statements asked, {both('new'):,.0f} really sent. {both('calls'):,.0f} ontology calls asked, {both('new calls'):,.0f} really sent")
    print(f"Time of the statements: {both('new') * 0.86 / 60:.0f} minutes at the 0.86 s that Databricks measured in Part 6, {both('new') * each / 60:.0f} minutes at the {each:.1f} s we waited for each here, four at once")
    print(f"DeepSeek: ${total[DEEPSEEK, 'cost']:.2f}, {total[DEEPSEEK, 'seconds'] / 8 / 60:.0f} minutes with 8 at once. Opus: {total[OPUS, 'seconds'] / 4 / 60:.0f} minutes with 4 at once, ${total[OPUS, 'cost']:.0f} at list price, paid by the plan")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
