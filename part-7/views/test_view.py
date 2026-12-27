"""Asks the semantic view every number by every detail and compares it with our own layer. Then the splits that our layer refuses.

    python test_view.py              prints the comparison and writes what-a-view-does-not-stop.md

Our layer runs on the star in DuckDB (proved equal to Snowflake by ../layer/test_layer.py), the view in Snowflake.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
PART_7 = HERE.parent
sys.path[:0] = [str(PART_7), str(PART_7 / "layer"), str(PART_7 / "data")]
import calculator
import engine
import local
import snow
from make_view import VIEWS

star = local.Local()
wrong = []
CALENDAR = {"year": "{}_year", "quarter": "{}_quarter", "month": "{}_month", "year_month": "{}_year_month"}
details = [d for d, about in engine.DIMENSIONS.items() if "only_with" not in about and d != "date"]


def view(metrics, detail=None, where="", name=VIEWS["plain"]):
    return snow.run(f"SELECT * FROM SEMANTIC_VIEW({name} {f'DIMENSIONS {detail} ' if detail else ''}METRICS {', '.join(metrics)} {where})")["rows"]


def close(a, b):
    return a == b or a is not None and b is not None and not isinstance(a, str) and abs(a - b) <= 2e-6 * max(1, abs(b))


def one(job):
    """Equal, or in what way not."""
    metric, detail = job
    rule = engine.METRICS[metric]
    in_view = CALENDAR.get(detail, detail).format({"event": "event", "opened": "opened", "closed": "closed"}.get(rule.get("date"), "coverage"))
    try:
        mine = {r[0]: r[1] for r in calculator.answer({"metrics": [metric], "group_by": [detail]}, lambda s: star.run(s, 10_000))["rows"]}
    except calculator.Refused:
        mine = None
    try:
        theirs = {r[0]: r[1] for r in view([metric], in_view)}
    except snow.SnowError as error:
        return "refused by both" if mine is None else f"only Snowflake refuses: {str(error)[:90]}"
    if mine is None:
        return "only our layer refuses"
    extra = None in theirs and None not in mine      # the view also shows the group that has no such claim
    if extra:
        del theirs[None]
    mixed = None in theirs and None in mine and rule["table" if "table" in rule else "formula"] in ("fact_coverage_year",) and detail in ("reported_date", "closed_date")
    if mixed:      # in the view the empty group also holds what has no claim at all, so the two cannot be compared
        del theirs[None], mine[None]
    if any(not close(theirs[k], mine[k]) and not (theirs[k] is None and mine[k] == 0) for k in theirs if k in mine) or set(theirs) - set(mine):
        return "DIFFERENT"
    if any(mine[k] not in (0, None) for k in set(mine) - set(theirs)):
        return "DIFFERENT, a group is missing"
    zero = any(theirs.get(k) is None and mine[k] == 0 for k in mine if k in theirs)
    return "equal" + (", empty where we say 0" if zero else "") + (", groups with nothing are left out" if set(mine) - set(theirs) else "") + (", plus one empty group" if extra else ", but the empty group is another one" if mixed else "")


jobs = [(m, d) for m in engine.METRICS for d in details]
with ThreadPoolExecutor(8) as pool:
    outcome = dict(zip(jobs, pool.map(one, jobs)))
kinds = {}
for job, word in outcome.items():
    kinds.setdefault(word, []).append(job)
for word, found in sorted(kinds.items(), key=lambda x: -len(x[1])):
    print(f"{len(found):4} {word}" + ("" if word.startswith("equal") else f"   for example {found[:4]}"))
    if word.startswith("DIFFERENT") and {m for m, _ in found} == {"total_coverage_limit"}:      # the known gap of NON ADDITIVE BY, see TEST-DESIGN.md
        print("     expected: our layer shows what still held on the last day of a group, the view the last year of it")
    elif word.startswith("DIFFERENT"):
        wrong.append((word, found))

names = list(engine.METRICS)
total = calculator.answer({"metrics": names}, lambda s: star.run(s, 10_000))["rows"][0]
for kind, name in VIEWS.items():
    row = view(names, name=name)[0]
    good = all(map(close, row, total))
    print(f"{kind}: all {len(names)} grand totals {'equal' if good else 'DIFFERENT'}")
    limit = view(["total_coverage_limit"], where="WHERE location.city = 'New Orleans'", name=name)
    print(f"{kind}: cover limit of New Orleans {limit[0][0]:,.0f}")
    if not good or limit != [[46200000.0]]:
        wrong.append(kind)
rows = view(["claim_count"], "reported_date")
print("claims by reported_date:", rows)
if rows != [[None, 2397]]:
    wrong.append("reported_date")

# What the view answers although our layer says no: is it a number that means something?
fire = view(["total_loss", "total_premium", "loss_ratio"], "catastrophe")
lines = ["# What a semantic view does not stop", "", "Written by `test_view.py` on the real view. Our layer refuses these splits, because a premium is paid for a year of cover and not for a fire.",
         f"The view answers {len(kinds.get('only our layer refuses', []))} of them. It takes the coverage years that have such a claim and leaves out all years without one.", "",
         "| Kind of catastrophe | Total loss | \"Premium\" | \"Loss ratio\" |", "|---|---|---|---|", *[f"| {r[0]} | {r[1]:,.0f} | {r[2]:,.0f} | {r[3]:.2f} |" for r in sorted((r for r in fire if r[0]), key=lambda r: r[0])],
         f"| **All, the true numbers** | {total[names.index('total_loss')]:,.0f} | {total[names.index('total_premium')]:,.0f} | {total[names.index('loss_ratio')]:.2f} |", ""]
(HERE / "what-a-view-does-not-stop.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
print("\n".join(lines[4:]))
print("All checks passed" if not wrong else f"FAILED: {wrong}"[:3000])
sys.exit(1 if wrong else 0)
