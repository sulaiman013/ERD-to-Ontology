"""Which of the three runs is shown. The rule was fixed before any answer was chosen, and it is the same for all sides:
the verdict that most of the three runs got, and of those runs the one with the lowest number. Nobody picks by hand.
"""
import collections
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
PART6 = HERE.parent
MODEL = "deepseek-v4.1-flash-1214"
load = lambda p: json.loads(p.read_text(encoding="utf-8"))


def verdicts(packets=range(1, 7)):
    out = collections.defaultdict(dict)
    for n in packets:
        given = {v["code"]: v for v in load(PART6 / f"runner/judge/verdicts-{n}.json")}
        for code, path in load(PART6 / f"runner/judge-map/{n}.json").items():
            _, model, setup, name = path.split("/")
            if model == MODEL:
                q, run = name.removesuffix(".json").rsplit("-", 1)
                out[q, setup][int(run)] = given[code]
    return out


FIRST, SECOND = verdicts(), verdicts(["second"])


def typical(q, setup):
    runs = {r: v["verdict"] for r, v in sorted(FIRST[q, setup].items())}
    count = collections.Counter(runs.values())
    top = max(count.values())
    if list(count.values()).count(top) > 1:
        raise ValueError(f"{q} {setup}: no most frequent verdict {runs}")
    run = next(r for r, v in runs.items() if count[v] == top)
    path = PART6 / f"runner/runs-sealed/{MODEL}/{setup}/{q}-{run}.json"
    second = SECOND.get((q, setup), {}).get(run)
    return load(path), {"run": run, "file": path.relative_to(PART6).as_posix(), "verdict": runs[run], "judge_said": FIRST[q, setup][run]["why"],
                        "second_judge": second and second["verdict"], "verdicts_of_all_runs": list(runs.values()), "runs_with_this_verdict": f"{top} of {len(runs)}"}


QUESTIONS = {q["id"]: q for q in load(PART6 / "questions-SEALED/questions.json")}
