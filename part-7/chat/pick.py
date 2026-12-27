"""Which of the three runs is shown. The same rule as in Part 6, for every question and every setup:
the verdict that most of the three runs got, and of those runs the one with the lowest number. Nobody picks by hand.
The verdict is the one of the first judge of the round. Second looks (judges "second" and "again") are only noted beside it.
"""
import collections
import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
PART7 = HERE.parent
MODEL = "deepseek-v4.1-flash-1214"
RULE = "Of the three runs, the verdict that most of them got, and of those runs the one with the lowest number."
load = lambda p: json.loads(p.read_text(encoding="utf-8"))

FIRST, AGAIN = collections.defaultdict(dict), {}
with open(PART7 / "runner/results/results.csv", encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        if MODEL not in r["path"]:
            continue
        key, run = (r["question_id"], r["setup"]), int(r["run"])
        if r["judge"] in ("second", "again"):
            AGAIN[(*key, run)] = r["verdict"]
        else:
            assert run not in FIRST[key], (key, run)
            FIRST[key][run] = r


def typical_run(q, setup):
    runs = {n: r["verdict"] for n, r in sorted(FIRST[q, setup].items())}
    assert len(runs) == 3, (q, setup)
    count = collections.Counter(runs.values())
    top = max(count.values())
    if list(count.values()).count(top) > 1:
        raise ValueError(f"{q} {setup}: no most frequent verdict {runs}")
    return next(n for n, v in runs.items() if count[v] == top)


def answer(q, setup, run=None):
    """The saved run and what the judge said. Without a number: the typical one."""
    usual = typical_run(q, setup)
    run = run or usual
    r, verdicts = FIRST[q, setup][run], [FIRST[q, setup][n]["verdict"] for n in (1, 2, 3)]
    d = load(PART7 / "runner" / r["path"])
    assert (d["question_id"], d["setup"], d["run"]) == (q, setup, run) and d["message"].split() == r["message"].split(), (q, setup, run)
    return d, {"run": run, "typical": run == usual, "round": int(r["round"]), "file": "runner/" + r["path"], "verdict": r["verdict"], "judge_said": r["why"], "second_look": AGAIN.get((q, setup, run)),
               "verdicts_of_all_runs": verdicts, "runs_with_this_verdict": f"{verdicts.count(r['verdict'])} of 3"}


QUESTIONS = {q["id"]: q for q in load(PART7 / "questions-SEALED/questions.json")}
