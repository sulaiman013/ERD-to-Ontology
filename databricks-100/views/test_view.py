"""Asks the three metric views every number by every detail and compares it with our own layer.

    python test_view.py              the plain views, every number by every detail, then all totals of both kinds

Our layer runs on the star in DuckDB (proved equal to Databricks by ../layer/test_layer.py), the views in Databricks.
One query for each detail asks all numbers of a view at once: 118 queries and a few.
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OURS = HERE.parent
sys.path[:0] = [str(OURS), str(OURS / "layer"), str(OURS.parent / "part-7" / "data")]
import calculator
import dbx
import engine
import local
from make_view import SCHEMAS, VIEWS, details, numbers

star = local.Local()
PARTS = ("year", "quarter", "month", "year_month")


def close(a, b):
    return a == b or a is not None and b is not None and not isinstance(a, str) and not isinstance(b, str) and abs(a - b) <= 2e-6 * max(1, abs(b))


def in_layer(name, metric):
    """The detail of our layer that says the same, or None when there is none for this number."""
    own = engine.METRICS[metric].get("date")
    if name in engine.DIMENSIONS:
        return None if "only_with" in engine.DIMENSIONS[name] else name
    kind, part = name.split("_", 1)
    assert part in PARTS, name
    return part if kind == (own or "coverage") else None


def layer(metric, detail):
    try:
        return {r[0]: r[1] for r in calculator.answer({"metrics": [metric], "group_by": [detail]}, lambda s: star.run(s, 10_000))["rows"]}
    except calculator.Refused:
        return None


def judge(metric, detail, theirs, mine):
    if mine is None:
        return "only our layer refuses"
    wrong = [k for k in set(theirs) & set(mine) if not close(theirs[k], mine[k]) and not (theirs[k] is None and mine[k] == 0)]
    if wrong or set(theirs) - set(mine) - {None}:
        return "DIFFERENT"
    if any(mine[k] not in (0, None) for k in set(mine) - set(theirs)):
        return "DIFFERENT, a group is missing"
    notes = [", empty where we say 0"] if any(theirs[k] is None and mine[k] == 0 for k in set(theirs) & set(mine)) else []
    notes += [", groups with nothing are left out"] if set(mine) - set(theirs) else []
    notes += [", plus one empty group"] if set(theirs) - set(mine) else []
    return "equal" + "".join(notes)


def one(job):
    view, detail = job
    names = [n[0] for n in numbers(view)]
    rows = dbx.run(f"SELECT {detail}, {', '.join(f'MEASURE({m}) AS {m}_' for m in names)} FROM {SCHEMAS['plain']}.{view} GROUP BY {detail}")["rows"]
    out = {}
    for n, metric in enumerate(names, 1):
        same = in_layer(detail, metric)
        if same:
            out[view, metric, detail] = judge(metric, detail, {r[0]: r[n] for r in rows}, layer(metric, same)), [(r[0], r[n]) for r in rows]
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    jobs, outcome, wrong = [(v, d[0]) for v in VIEWS for d in details(v)], {}, []
    with ThreadPoolExecutor(4) as pool:
        for found in pool.map(one, jobs):
            outcome.update(found)
    kinds = {}
    for job, (word, _) in outcome.items():
        kinds.setdefault(word, []).append(job)
    for word, found in sorted(kinds.items(), key=lambda x: -len(x[1])):
        print(f"{len(found):4} {word}" + ("" if word.startswith("equal") else f"   for example {found[:4]}"))
        if word.startswith("DIFFERENT") and {m for _, m, _ in found} == {"total_coverage_limit"}:      # the known gap of a rule that goes by the year
            print("     expected, as on Snowflake: our layer shows what still held on the last day of a group, the view the last year of it. By:", [d for _, _, d in found])
        elif word.startswith("DIFFERENT"):
            wrong.append((word, found))
    for kind, schema in SCHEMAS.items():
        for view in VIEWS:
            names = [n[0] for n in numbers(view)]
            total = calculator.answer({"metrics": names}, lambda s: star.run(s, 10_000))["rows"][0]
            row = dbx.run(f"SELECT {', '.join(f'MEASURE({m}) AS {m}_' for m in names)} FROM {schema}.{view}")["rows"][0]
            good = all(map(close, row, total))
            print(f"{schema}.{view}: {len(names)} grand totals {'equal' if good else 'DIFFERENT: ' + str([(m, a, b) for m, a, b in zip(names, row, total) if not close(a, b)])}")
            if not good:
                wrong.append((schema, view))
    rows = dbx.run(f"SELECT reported_date, MEASURE(claim_count) AS n FROM {SCHEMAS['plain']}.claims GROUP BY reported_date")["rows"]
    print("claims by reported_date:", rows)
    if rows != [[None, 2397]]:
        wrong.append("reported_date")
    print("All checks passed" if not wrong else f"FAILED: {json.dumps(wrong, default=str)[:3000]}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
