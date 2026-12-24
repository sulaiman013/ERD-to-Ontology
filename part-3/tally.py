"""Counts the verdicts of the judges, by setup, model and kind of question. Writes summary.md and results.csv.

    python tally.py --checklist 1       for a judge: is every code there, is every verdict spelled right? Tells nothing else
    python tally.py                     the count, after all judges are done
    python tally.py --ten               the ten old questions (check-*/): scored by Part 2's scorer, no judge needed

From SEALED.json this reads only the id and the kind (hard, messy, trap).
"""
import argparse
import csv
import importlib.util
import json
import pathlib
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
VERDICTS, FINE = ("good", "asked", "refused", "misleading", "useless"), ("good", "asked", "refused")
SETUPS, KINDS = ("sql", "powerbi", "layer"), ("hard", "messy", "trap")
SHORT = {"deepseek_deepseek-v4.1-flash-1214": "DeepSeek V4.1 Flash", "claude-haiku-5-5": "Haiku 5.5", "claude-opus-5-6": "Opus 5.6"}
load = lambda p: json.loads(pathlib.Path(p).read_text(encoding="utf-8"))


def verdicts(home, label):
    """{code: verdict} of one judge, complete and spelled right, or a list of what is wrong."""
    wanted, wrong = [x["code"] for q in load(home / "judge" / f"packet-{label}.json") for x in q["answers"]], []
    given = load(home / "judge" / f"verdicts-{label}.json")
    count = Counter(v.get("code") for v in given)
    wrong += [f"{c}: no verdict" for c in wanted if not count[c]] + [f"{c}: {n} verdicts" for c, n in count.items() if n > 1] + [f"{c}: not in this packet" for c in count if c not in set(wanted)]
    wrong += [f"{v.get('code')}: '{v.get('verdict')}' is not one of {', '.join(VERDICTS)}" for v in given if v.get("verdict") not in VERDICTS]
    wrong += [f"{v.get('code')}: no 'why'" for v in given if not str(v.get("why") or "").strip()]
    return {v.get("code"): v for v in given}, wrong


def blank(rows):
    """No rows at all, or a column without a single value: what the person asked for is not there."""
    return rows is not None and (not rows or any(all(c is None for c in column) for column in zip(*rows)))


def table(head, rows):
    return "\n".join("| " + " | ".join(map(str, r)) + " |" for r in [head, ["---"] * len(head), *rows])


def rows_of(home):
    """One line for every judged answer."""
    questions = load(home / "questions/SEALED.json")
    kind = {str(q["id"]): q["kind"] for q in (questions if isinstance(questions, list) else questions["questions"])}
    out = []
    for m in sorted((home / "judge-map").glob("*.json")):
        way_back, (given, wrong) = load(m), verdicts(home, m.stem)
        if wrong:
            raise SystemExit(f"verdicts-{m.stem}.json is not ready: " + "; ".join(wrong[:10]))
        for code, path in way_back.items():
            a, v, first = load(home / path), given[code], None
            first = a.get("first") or {}
            out.append({"judge": m.stem, "code": code, "path": path, "round": path.split("/")[0].removeprefix("runs-"), "model": path.split("/")[1], "setup": a["setup"], "kind": kind[a["question_id"]], "question_id": a["question_id"], "run": a["run"],
                        "verdict": v["verdict"], "half": bool(v.get("half")), "why": v["why"], "action": a["action"], "first": "refused" if first.get("refused") else "error" if first.get("error") else "",
                        "end": "refused by the engine" if a.get("refused") else "error" if a.get("error") else "unusable" if a["action"] == "error" else a["action"] if a["action"] in ("ask", "cannot") else "blank" if blank(a.get("rows")) else "rows",
                        "cost_usd": a.get("cost_usd") or 0, "ms": a.get("ms") or 0, "query_ms": a.get("query_ms") or 0, "question": a["question"], "message": a.get("message") or ""})
    return out


def summary(all_rows):
    second = {r["path"]: r for r in all_rows if r["judge"] == "second"}
    R = [r for r in all_rows if r["judge"] != "second"]
    pick = lambda **want: [r for r in R if all(r[k] == v for k, v in want.items())]
    setups, models, rounds = [s for s in SETUPS if pick(setup=s)], sorted({r["model"] for r in R}, key=lambda m: list(SHORT).index(m) if m in SHORT else 9), sorted({r["round"] for r in R})
    label = lambda m: SHORT.get(m, m)
    count = lambda rows: [sum(r["verdict"] == v for r in rows) for v in VERDICTS]
    fine = lambda rows: sum(r["verdict"] in FINE for r in rows)
    of = lambda rows: f"{fine(rows)} of {len(rows)}" + (f" ({100 * fine(rows) / len(rows):.0f}%)" if rows else "")
    out = ["# Part 3: the count", "", f"Written by `tally.py` from {len(R)} judged answers. Do not edit by hand. Fine = good + asked + refused with a good reason.", ""]
    out += ["## By setup", "", table(["Setup", *VERDICTS, "fine", "halves among the useless"], [[f"**{s}**", *count(pick(setup=s)), of(pick(setup=s)), sum(r["half"] for r in pick(setup=s))] for s in setups]), ""]
    out += ["## By model and round: fine, and misleading", "", table(["Model", "Round", *(f"{s}: {w}" for s in setups for w in ("fine", "misleading"))],
            [[label(m), n, *(x for s in setups for mine in [pick(model=m, round=n, setup=s)] for x in (of(mine), sum(r["verdict"] == "misleading" for r in mine)))] for m in models for n in rounds if pick(model=m, round=n)]), ""]
    out += ["## By kind of question", "", table(["Kind", "Setup", *VERDICTS, "fine"], [[k, s, *count(pick(kind=k, setup=s)), of(pick(kind=k, setup=s))] for k in KINDS for s in setups if pick(kind=k, setup=s)]), ""]
    out += ["## By kind and model: fine", "", table(["Kind", "Model", *setups], [[k, label(m), *(of(pick(kind=k, model=m, setup=s)) for s in setups)] for k in KINDS for m in models if pick(kind=k, model=m)]), ""]
    ids = sorted({(KINDS.index(r["kind"]), r["question_id"], r["question"]) for r in R})
    say = lambda rows: ", ".join(f"{n} {v}" for v, n in zip(VERDICTS, count(rows)) if n)
    out += ["## By question", "", table(["Question", *setups], [[f"{q}. {text}".replace("|", "/"), *(say(pick(question_id=q, setup=s)) for s in setups)] for _, q, text in ids]), ""]

    ends = ("rows", "blank", "ask", "cannot", "refused by the engine", "error", "unusable")
    out += ["## How the answers ended", "", table(["Setup", *ends], [[s, *(sum(r["end"] == e for r in pick(setup=s)) for e in ends)] for s in setups]), ""]
    again = [r for r in pick(setup="layer") if r["first"] == "refused"]
    out += ["## What the no was worth", "", f"The layer refused the first request in {len(again)} of {len(pick(setup='layer'))} answers. What the person got in the end:", "", table(["Kind", *VERDICTS], [[k, *count([r for r in again if r["kind"] == k])] for k in KINDS]), "",
            f"Without the retry after a refusal, {sum(r['verdict'] == 'good' for r in again)} of the {sum(r['verdict'] == 'good' for r in pick(setup='layer'))} good answers of the layer would not be there. The other setups get a retry only after an error: " + ", ".join(f"{s} {sum(r['first'] == 'error' for r in pick(setup=s))}" for s in setups) + ".", ""]
    noes = {s: [r for r in pick(setup=s) if r["end"] in ("cannot", "refused by the engine")] for s in setups}
    out += ["Answers that ended in a no, and how many of those were a no to something that has an answer (useless) or a wrong reason (misleading): " + ", ".join(f"{s} {sum(r['verdict'] not in FINE for r in v)} of {len(v)}" for s, v in noes.items()) + ".", ""]
    mean = lambda rows, k: sum(r[k] for r in rows) / max(1, len(rows))
    out += ["## Cost and time per answer", "", table(["Model", "Setup", "answers", "dollars", "seconds for the AI", "milliseconds for the query"], [[label(m), s, len(mine), f"{mean(mine, 'cost_usd'):.5f}", f"{mean(mine, 'ms') / 1000:.1f}", f"{mean([r for r in mine if r['query_ms']], 'query_ms'):.0f}"] for m in models for s in setups for mine in [pick(model=m, setup=s)] if mine]), "", f"All of it: ${sum(r['cost_usd'] for r in R):.2f} (Claude at list price).", ""]
    if second:
        both = [(r["verdict"], second[r["path"]]["verdict"], r) for r in R if r["path"] in second]
        same, side = sum(a == b for a, b, _ in both), sum((a in FINE) == (b in FINE) for a, b, _ in both)
        out += ["## Two judges on the same answer", "", f"{same} of {len(both)} times the same verdict, {side} of {len(both)} times the same side of the line (fine or not). The first judge counts. Where they differ:", ""]
        out += [f"- `{r['path']}`: {a}, and the second judge {b}. {r['why']} / {second[r['path']]['why']}" for a, b, r in both if a != b] + [""]
    out += ["## Every answer that was not fine", ""]
    for s in setups:
        out += [f"### {s}", ""] + [f"- `{r['path']}` **{r['verdict']}** {r['question']!r}: {r['why']}" for r in sorted(pick(setup=s), key=lambda r: (r["verdict"], r["question_id"])) if r["verdict"] not in FINE] + [""]
    return "\n".join(out)


def ten(home):
    """The old questions have an answer key and a scorer. Only the reading of the new records is added here."""
    sys.path.insert(0, str(HERE.parent / "part-2"))
    spec = importlib.util.spec_from_file_location("part2_score", HERE.parent / "part-2/score.py")
    score = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(score)
    key, got = score.part1.Key(), Counter()
    for p in sorted(home.glob("check-*/*/*/*.json")):
        a = load(p)
        if a["action"] in ("ask", "cannot"):
            v = {"verdict": "asked" if a["action"] == "ask" else "cannot"}
        elif a.get("rows") is None or not a["rows"]:
            v = {"verdict": "error" if a.get("rows") is None else "wrong", "cause": (a.get("refused") or {}).get("reason") or a.get("error") or "no rows"}
        else:
            v = score.part1.judge(key, a["question_id"], score.read_rows(a["rows"]), a["sent"] if a["setup"] == "sql" else a["sql"] if a["setup"] == "layer" else score.as_part1_text(a["sent"]))
        got[a["setup"], v["verdict"]] += 1
        if v["verdict"] != "right":
            print(f"{p.relative_to(home).as_posix()}: {v['verdict']} {str(v.get('cause') or v.get('detail') or a.get('message') or '')[:160]}")
    for s in SETUPS:
        n = sum(c for (x, _), c in got.items() if x == s)
        if n:
            print(f"{s}: {got[s, 'right']} of {n} right")


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--checklist", default="")
    a.add_argument("--ten", action="store_true")
    a.add_argument("--home", default=str(HERE))
    a = a.parse_args(argv)
    home = pathlib.Path(a.home)
    if a.ten:
        return ten(home)
    if a.checklist:
        given, wrong = verdicts(home, a.checklist)
        print("\n".join(wrong[:40]) or f"Complete: {len(given)} verdicts.")
        raise SystemExit(1 if wrong else 0)
    R = rows_of(home)
    if not R:
        raise SystemExit("Nothing is judged yet.")
    text = summary(R)
    (home / "summary.md").write_text(text, encoding="utf-8", newline="\n")
    with open(home / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(R[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(R)
    print(text.split("## By question")[0])


if __name__ == "__main__":
    main()
