"""Asks the semantic model every number by every detail and compares it with our own layer.

    python test_model.py              the plain model, every number by every detail, pairs of details and filters, then all totals of the three models

Our layer runs on the star in DuckDB (proved equal to Fabric by ../layer/test_layer.py), the model in Fabric.
One query for each detail asks all numbers at once: 52 queries, 60 mixed ones and a few.
"""
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OURS = HERE.parent
sys.path[:0] = [str(OURS), str(OURS / "layer"), str(OURS.parent / "part-7" / "data")]
import calculator
import engine
import fabric
import local
from make_model import DAYS, MODELS, details, numbers

star = local.Local()
NUMBERS, DETAILS = [n[1] for n in numbers()], {n: (t, kind) for t, n, kind, *_ in details()}
PARTS = ("year", "quarter", "month", "year_month")


def close(a, b):
    return a == b or a is not None and b is not None and not isinstance(a, str) and not isinstance(b, str) and abs(a - b) <= 2e-6 * max(1, abs(b))


def in_layer(name, metric):
    """The detail of our layer that says the same, or None when there is none for this number."""
    own = engine.METRICS[metric].get("date")
    if name in engine.DIMENSIONS:
        return None if "only_with" in engine.DIMENSIONS[name] else name
    kind, part = name.split("_", 1)
    assert part in PARTS and kind in DAYS, name
    return part if kind == (own or "coverage") else None


def layer(metric, groups, filters=()):
    try:
        return {tuple(r[:-1]): r[-1] for r in calculator.answer({"metrics": [metric], "group_by": groups, "filters": [dict(f) for f in filters]}, lambda s: star.run(s, 10_000))["rows"]}
    except calculator.Refused:
        return None


def judge(theirs, mine):
    if mine is None:
        return "only our layer refuses"
    wrong = [k for k in set(theirs) & set(mine) if not close(theirs[k], mine[k]) and not (theirs[k] is None and mine[k] == 0)]
    more = [k for k in set(theirs) - set(mine) if theirs[k] is not None]        # all numbers are asked at once, so a row can be there because of another number. Then this one is empty in it
    if wrong or more:
        return f"DIFFERENT, for example {[(k, theirs[k], mine.get(k)) for k in wrong + more][:2]}"
    if any(mine[k] not in (0, None) for k in set(mine) - set(theirs)):
        return "DIFFERENT, a group is missing"
    notes = [", empty where we say 0"] if any(theirs[k] is None and mine[k] == 0 for k in set(theirs) & set(mine)) else []
    notes += [", groups with nothing are left out"] if set(mine) - set(theirs) else []
    return "equal" + "".join(notes)


def column(name):
    return f"{DETAILS[name][0]}[{name}]"


def literal(name, value):
    if DETAILS[name][1] == "dateTime":
        return "DATE({}, {}, {})".format(*map(int, value.split("-")))
    return str(value) if DETAILS[name][1] == "int64" else '"' + value.replace('"', '""') + '"'


def ask(groups, filters=(), wanted=None):
    # NOT ISBLANK: in DAX an empty value is smaller than every other one, in SQL it is left out (weak-points.md)
    parts = [column(g) for g in groups] + [f"FILTER(ALL({column(f['field'])}), {column(f['field'])} {f['operator']} {literal(f['field'], f['value'])} && NOT ISBLANK({column(f['field'])}))" for f in filters]
    wanted = wanted or NUMBERS
    got = fabric.dax("EVALUATE SUMMARIZECOLUMNS(" + ", ".join(parts + [f'"{m}_", [{m}]' for m in wanted]) + ")", MODELS["plain"])
    if not got["more"]:
        return got["rows"]
    if len(wanted) == 1:
        return None
    # Too long for one answer: number by number. A number that cannot be split by these details repeats itself and can still be too long, our layer refuses those.
    rows = {}
    for n, m in enumerate(wanted):
        for row in ask(groups, filters, [m]) or []:
            rows.setdefault(tuple(row[:-1]), [None] * len(wanted))[n] = row[-1]
    return [[*k, *v] for k, v in rows.items()]


def one(detail):
    rows, out = ask([detail]), {}
    for n, metric in enumerate(NUMBERS, 1):
        same = in_layer(detail, metric)
        if same:
            out[metric, detail] = judge({(r[0],): r[n] for r in rows}, layer(metric, [same]))
    return out


def mixed(job):
    groups, filters = job
    rows, out = ask(groups, filters), {}
    for n, metric in enumerate(NUMBERS, len(groups)):
        out[metric, json.dumps(job)] = judge({tuple(r[:len(groups)]): r[n] for r in rows}, layer(metric, groups, filters))
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    outcome, wrong = {}, []
    free = [d for d in DETAILS if d in engine.DIMENSIONS and "only_with" not in engine.DIMENSIONS[d] and d not in ("policy_number", "claim_number", "policy_holder", "policy_holder_person_id", "policy_holder_birth_date", "reported_date")]
    dice, values = random.Random(7), {}
    for d in free:
        got = star.run(engine.list_values(d, engine.USUAL_DATE), 10_000)["rows"]
        values[d] = sorted(r[0] for r in got if r[0] is not None)
    jobs = []
    for _ in range(60):
        filters = []
        for d in dice.sample([d for d in free if values[d]], dice.randint(1, 2)):
            filters.append({"field": d, "operator": "=" if DETAILS[d][1] == "string" else dice.choice(["=", ">=", "<="]), "value": dice.choice(values[d])})
        jobs.append((dice.sample(free, dice.randint(0, 2)), filters))
    fabric.dax('EVALUATE ROW("n", [claim_count])', MODELS["plain"])
    with ThreadPoolExecutor(4) as pool:
        for found in list(pool.map(one, DETAILS)) + list(pool.map(mixed, jobs)):
            outcome.update(found)
    kinds = {}
    for job, word in outcome.items():
        kinds.setdefault("DIFFERENT" if word.startswith("DIFFERENT") else word, []).append((job, word))
    for word, found in sorted(kinds.items(), key=lambda x: -len(x[1])):
        print(f"{len(found):5} {word}")
        if word == "DIFFERENT":
            for job, said in found[:12]:
                print("      ", job, said[:260])
            wrong.append((word, len(found), sorted({m for (m, _), _ in found})))
    total = calculator.answer({"metrics": NUMBERS}, lambda s: star.run(s, 10_000))["rows"][0]
    for model in MODELS.values():
        row = fabric.dax("EVALUATE ROW(" + ", ".join(f'"{m}_", [{m}]' for m in NUMBERS) + ")", model)["rows"][0]
        good = all(map(close, row, total))
        print(f"{model}: {len(NUMBERS)} grand totals {'equal' if good else 'DIFFERENT: ' + str([(m, a, b) for m, a, b in zip(NUMBERS, row, total) if not close(a, b)])}")
        if not good:
            wrong.append(model)
    rows = ask(["reported_date"], wanted=["claim_count"])
    if rows != [[None, 2397]]:
        wrong.append(("reported_date", rows))
    print("All checks passed" if not wrong else f"FAILED: {json.dumps(wrong, default=str)[:2000]}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
