"""What the full run will use, worked out from a tryout.

    python estimate.py            reads runs-open/ and usage.jsonl
"""
import json
import sys
from collections import defaultdict

from common import DEEPSEEK, MODELS, OPUS, PLACES, SETUPS, load

QUESTIONS, RUNS = 36, {DEEPSEEK: 3, OPUS: 2}
SLEEPS_AFTER = 600        # seconds until the warehouse stops by itself


def awake(lines):
    """Minutes the warehouse was up for these statements, with the wait before it stops."""
    total, end = 0.0, None
    for at, ms in sorted((x["at"] - x["ms"] / 1000, x["ms"]) for x in lines):
        stop = at + ms / 1000 + SLEEPS_AFTER
        total += stop - at if end is None or at > end else max(0, stop - end)
        end = stop if end is None else max(end, stop)
    return total / 60


def main():
    home, by = PLACES["home"], defaultdict(list)
    for p in (home / "runs-open").glob("*/*/*.json"):
        a = load(p)
        by[a["model"], a["setup"]].append(a)
    if not by:
        raise SystemExit("No tryout yet.")
    mean = lambda rows, f: sum(f(a) for a in rows) / len(rows)
    fresh = lambda a: [x for s in a["steps"] for x in s.get("statements") or [] if not x["kept"]]
    calls = lambda a: sum(s.get("action") in ("search_ontology", "open_page") and s.get("kept") is False for s in a["steps"])
    print("model | setup | answers tried | steps | tokens read | from cache | tokens written | $ | seconds | new statements | their seconds | ontology calls")
    total = defaultdict(float)
    for m in MODELS.values():
        for s in SETUPS:
            rows = by.get((m, s))
            if not rows:
                print(f"{m.split('/')[-1]} | {s} | 0")
                continue
            n = QUESTIONS * RUNS[m]
            one = {"in": mean(rows, lambda a: a["tokens_in"]), "cached": mean(rows, lambda a: a["tokens_cached"]), "out": mean(rows, lambda a: a["tokens_out"]), "cost": mean(rows, lambda a: a["cost_usd"]), "seconds": mean(rows, lambda a: a["seconds"]),
                   "statements": mean(rows, lambda a: len(fresh(a))), "sql_s": mean(rows, lambda a: sum(x["ms"] for x in fresh(a)) / 1000), "calls": mean(rows, calls)}
            print(f"{m.split('/')[-1]} | {s} | {len(rows)} | {mean(rows, lambda a: len(a['steps'])):.1f} | {one['in']:,.0f} | {one['cached']:,.0f} | {one['out']:,.0f} | {one['cost']:.4f} | {one['seconds']:.0f} | {one['statements']:.1f} | {one['sql_s']:.1f} | {one['calls']:.1f}")
            for k, v in one.items():
                total[m, k] += v * n
    for m in MODELS.values():
        if total[m, "in"]:
            print(f"\nFull run {m.split('/')[-1]}: {total[m, 'in'] / 1e6:.1f} M tokens read ({total[m, 'cached'] / 1e6:.1f} M from cache), {total[m, 'out'] / 1e6:.2f} M written, ${total[m, 'cost']:.2f}{' at list price, paid by the plan' if m == OPUS else ''}, "
                  f"{total[m, 'seconds'] / 3600:.1f} hours one after the other")
    print(f"Databricks, both models at most: {sum(total[m, 'statements'] for m in MODELS.values()):,.0f} statements, {sum(total[m, 'sql_s'] for m in MODELS.values()) / 60:.0f} minutes of queries, {sum(total[m, 'calls'] for m in MODELS.values()):,.0f} ontology calls")
    path = home / "usage.jsonl"
    if path.exists():
        lines = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]
        sql = [x for x in lines if x["kind"] == "sql"]
        print(f"Used so far, checks included: {len(sql)} statements, {sum(x['ms'] for x in sql) / 60000:.1f} minutes, warehouse awake about {awake(sql):.0f} minutes, {sum(x['kind'] == 'ontology' for x in lines)} ontology calls")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
