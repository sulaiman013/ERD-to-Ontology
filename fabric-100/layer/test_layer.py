"""Checks the layer against the layer of Part 6, number by number.

    python test_layer.py                 both layers on the same star in DuckDB, no warehouse
    python test_layer.py --fabric        the same checks, then a choice of the SQL as T-SQL on the real star (tsql.py), compared with DuckDB

1. Every number, alone, by each allowed detail, by pairs, with filters, order and limit: the same as in Part 6.
2. What Part 6 refuses is refused with the same words.
3. The one number that changed, total_coverage_limit, is worked out here in a second way.
4. The empty reporting date answers with its sentence, and never with a crash.
"""
import importlib
import json
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OURS, PILOT = HERE.parent, HERE.parent.parent


def load(folder):
    for name in ("engine", "calculator", "describe"):
        sys.modules.pop(name, None)
    sys.path.insert(0, str(folder))
    found = importlib.import_module("engine"), importlib.import_module("calculator")
    sys.path.remove(str(folder))
    return found


old_engine, old = load(PILOT / "part-6" / "layer")
engine, new = load(HERE)
sys.path[:0] = [str(PILOT / "part-7" / "data"), str(OURS)]
import local        # the star of Part 7 in DuckDB

assert old_engine.__file__ != engine.__file__
star, wrong, count = local.Local(), [], {"same": 0, "refused": 0, "limit": 0}
CHANGED = "total_coverage_limit"
sent, ours = {}, set()


def on_star(statement):
    if statement not in sent:
        sent[statement] = star.run(statement, 10_000)
    return sent[statement]


def ask(layer, request, run=on_star):
    try:
        return layer.answer(json.loads(json.dumps(request)), run if layer is old else lambda s: ours.add(s) or run(s))
    except Exception as error:
        if type(error).__name__ != "Refused":
            raise
        return f"Refused: {error}"


def same(one, other):
    if isinstance(one, float) or isinstance(other, float):
        return one is not None and other is not None and abs(one - other) <= 1e-6 * max(1, abs(one))
    return one == other


def equal(a, b):
    return len(a) == len(b) and all(len(x) == len(y) and all(map(same, x, y)) for x, y in zip(a, b))


def compare(request):
    mine, theirs = ask(new, request), ask(old, request)
    if isinstance(mine, str) or isinstance(theirs, str):
        good = mine == theirs
        count["refused"] += 1
    else:
        good = mine["columns"] == theirs["columns"] and equal(mine["rows"], theirs["rows"]) and mine["note"] == theirs["note"]
        count["same"] += 1
    if not good:
        wrong.append((request, str(mine)[:300], str(theirs)[:300]))


def check(good, what):
    if not good:
        wrong.append(what)


metrics = [m for m in engine.METRICS if m != CHANGED]
details = [d for d in engine.DIMENSIONS if d != "reported_date"]
heavy = {"policy_number", "claim_number", "policy_holder", "policy_holder_person_id", "policy_holder_birth_date", "policy_holder_first_name", "policy_holder_last_name"}
check(list(engine.METRICS) == list(old_engine.METRICS) and details == list(old_engine.DIMENSIONS), "names differ from Part 6")
for m in metrics:
    compare({"metrics": [m]})
    for d in details:
        compare({"metrics": [m], "group_by": [d]})
dice = random.Random(7)
values = {}
for d in details:
    found = ask(new, {"metrics": [], "group_by": [d] if "only_with" not in engine.DIMENSIONS[d] else [engine.DIMENSIONS[d]["only_with"], d]})
    values[d] = [row[-1] for row in found["rows"] if row[-1] is not None]
for _ in range(700):
    groups = dice.sample([d for d in details if d not in heavy], dice.randint(0, 2))
    request = {"metrics": dice.sample(metrics, dice.randint(1, 3)), "group_by": groups, "filters": []}
    for d in dice.sample(details, dice.randint(0, 2)):
        text = engine.DIMENSIONS[d].get("type", "text") == "text"
        sign = dice.choice(["=", "!=", "in", "not in"] + ([] if text else [">", "<=", ">=", "<"]))
        request["filters"].append({"field": d, "operator": sign, "value": dice.sample(values[d], min(2, len(values[d]))) if "in" in sign else dice.choice(values[d])})
    if dice.random() < .4:
        request["order"] = [{"field": request["metrics"][0], "direction": dice.choice(["asc", "desc"])}]
        request["limit"] = dice.randint(1, 9)
    if groups and dice.random() < .2:
        request["then"] = f"SELECT COUNT(*) AS n, SUM({request['metrics'][0]}) AS s FROM result"
    compare(request)

# 3. The cover limit, worked out a second way in Python: the rows of each group that still held on its last first day.
plain_details = [d for d in details if engine.DIMENSIONS[d]["group"] not in ("claim", "claim amount") and "only_with" not in engine.DIMENSIONS[d]]
day = [{"field": "coverage_start_date", "operator": "<=", "value": "2022-06-30"}, {"field": "coverage_end_date", "operator": ">=", "value": "2022-06-30"}]
for d in plain_details:
    for extra in ([], [{"field": "coverage_year", "operator": "<=", "value": 2021}], [{"field": "state", "operator": "=", "value": "Louisiana"}], day):
        one = [x for x in ("coverage_start_date", "coverage_end_date") if x != d]
        rows = ask(old, {"metrics": [CHANGED], "group_by": [d, "policy_number"] + one if d != "policy_number" else ["policy_number"] + one, "filters": extra})["rows"]
        groups = {}
        for row in rows:
            named = dict(zip([d] + (["policy_number"] if d != "policy_number" else []) + one + [CHANGED], row))
            groups.setdefault(named[d], []).append((named["coverage_start_date"], named["coverage_end_date"], named[CHANGED]))
        right = {k: sum(a for _, end, a in v if end >= max(s for s, _, _ in v)) for k, v in groups.items()}
        mine = {r[0]: r[1] for r in ask(new, {"metrics": [CHANGED], "group_by": [d], "filters": extra})["rows"]}
        count["limit"] += len(right)
        check(mine == right, f"{CHANGED} by {d} with {extra}: {[(k, mine.get(k), right[k]) for k in right if mine.get(k) != right[k]][:3]}")
on_day = lambda layer: ask(layer, {"metrics": [CHANGED], "filters": day})["rows"][0][0]
check(on_day(new) == on_day(old) and on_day(new) > 0, f"cover on 30 June 2022: {on_day(new)} against {on_day(old)}")
city = lambda **more: ask(new, {"metrics": [CHANGED], "filters": [{"field": "city", "operator": "=", "value": "New Orleans"}], **more})["rows"]
check(city() == [[46200000]], f"New Orleans gives {city()}")
check(ask(new, {"metrics": [CHANGED]})["rows"] == [[656200000]], "the whole company is not 656.2 million")
note = ask(new, {"metrics": [CHANGED], "group_by": ["coverage_year"], "then": f"SELECT SUM({CHANGED}) AS s FROM result"})["note"]
check(note and "cannot be added up" in note, f"no warning when the limit is added up over years: {note}")

# 4. The empty date.
for request in ({"metrics": ["claim_count"], "filters": [{"field": "reported_date", "operator": s, "value": "2023-01-01"}]} for s in ("=", ">=", "<")):
    check("never recorded" in ask(new, request), f"reported_date: {ask(new, request)}")
check(ask(new, {"metrics": ["claim_count"], "group_by": ["reported_date"]})["rows"] == [[None, 2397]], "claims by reported_date")

print(f"{count['same']} answers and {count['refused']} refusals the same as in Part 6, {count['limit']} cover limits worked out twice, {len(ours)} different queries")
if "--fabric" in sys.argv:
    import fabric
    from concurrent.futures import ThreadPoolExecutor
    sys.path.insert(0, str(HERE))
    from tsql import translate, typed
    # The same choice as in Part 7: 15 with the last-state rule, 105 others. And every form that sorts or cuts by a calculation, because T-SQL writes those in another way.
    chosen = [s for s in sorted(ours) if " OVER (" in s][::20][:15] + dice.sample([s for s in sorted(ours) if " OVER (" not in s], 105)
    chosen += [s for s in sorted(ours) if ("LIMIT" in s or "POSITION" in s) and s not in chosen][:30]

    def twice(statement):
        try:
            there = typed(fabric.run(translate(statement), most=10_000, types=None))["rows"]
        except fabric.FabricError as error:
            return False, f"{error}\n{translate(statement)}"
        here = sent[statement]["rows"]
        if "ORDER BY" not in statement.rsplit(")", 1)[-1] and "NULLS LAST" not in statement:
            there, here = (sorted(x, key=lambda r: [str(v) for v in r]) for x in (there, here))
        return equal(there, here), statement
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(twice, chosen))
    print(f"Fabric: {sum(good for good, _ in results)} of {len(results)} queries give the same rows as DuckDB")
    wrong += [f"Fabric differs: {s}" for good, s in results if not good]
for one in wrong[:8]:
    print("WRONG", one)
print("All checks passed" if not wrong else f"FAILED: {len(wrong)}")
sys.exit(1 if wrong else 0)
