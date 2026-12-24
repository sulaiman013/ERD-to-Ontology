"""The same ten requests through the Power BI model and through our own layer, on this PC. No AI model takes part.

    python speed.py --check      do both sides give the same rows for every request? Nothing is timed
    python speed.py              checks first, then 20 times each. Writes speed.json and speed.md

speed-requests.json holds the ten: made from the open questions only, each written once for the layer and once for Power BI.
Power BI gets its request the way 'measures only' of Part 2 did: a choice of measures and columns, which translate.py turns into DAX.
So both clocks run from "a request goes in" to "all rows are here".

What is timed next to it, because it can explain the difference:
- the smallest possible query on both sides: what it costs just to ask
- the SQL of our engine sent straight to DuckDB: how much of our time is the database, and how much is our own code
Every request runs three times before the clock starts, so both sides have it warm. Power BI also keeps results in a cache, and we do not empty it.
"""
import argparse
import importlib.util
import json
import pathlib
import platform
import random
import re
import statistics
import sys
import time

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run, packets = load("part3_run", HERE / "run.py"), load("part3_packets", HERE / "packets.py")
from translate import Translator  # noqa: E402    Part 2's


def difference(a, b):
    """'' when both results hold the same rows, in any order. Text, dates and numbers are compared cell by cell."""
    rows = [[[packets.value(run.plain(v)) for v in r] for r in x["rows"]] for x in (a, b)]
    if len(rows[0]) != len(rows[1]):
        return f"{len(rows[0])} rows against {len(rows[1])}"
    if rows[0] and len(rows[0][0]) != len(rows[1][0]):
        return f"{len(rows[0][0])} columns against {len(rows[1][0])}"
    number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    order = lambda r: [(1, "", round(v, 4)) if number(v) else (0, str(v), 0) for v in r]
    for x, y in zip(sorted(rows[0], key=order), sorted(rows[1], key=order)):
        for v, w in zip(x, y):
            if not (abs(v - w) <= 1e-6 * max(1, abs(v), abs(w)) if number(v) and number(w) else str(v) == str(w)):
                return f"{x} against {y}"
    return ""


def values_in(sql):
    """The engine writes each value in a comment on top, such as: -- $value_1 is "2024". Here they become values again."""
    out = {}
    for name, text in re.findall(r"^-- \$(\w+) is (.+)$", sql, re.M):
        text = json.loads(text)
        out[name] = float(text) if re.fullmatch(r"-?\d+(\.\d+)?", text) else text
    return out


def stats(times):
    return {"median_ms": round(statistics.median(times), 2), "slowest_ms": round(max(times), 2), "fastest_ms": round(min(times), 2), "times_ms": [round(t, 2) for t in times]}


def clock(f):
    t = time.perf_counter()
    f()
    return (time.perf_counter() - t) * 1000


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--check", action="store_true")
    a.add_argument("--times", type=int, default=20)
    a.add_argument("--warm", type=int, default=3)
    a.add_argument("--requests", default=str(HERE / "speed-requests.json"))
    a.add_argument("--out", default=str(HERE))
    a = a.parse_args(argv)
    ten = json.loads(pathlib.Path(a.requests).read_text(encoding="utf-8"))
    layer, power, sql = run.Layer(), run.PowerBI(), run.Sql()
    translator = Translator(run.part2.load_model(run.PLACES["powerbi"] / "context/model.json"))
    ways = {"powerbi": lambda r: power.run(translator.translate(r["powerbi"])["dax"]), "layer": lambda r: layer.run(r["layer"])}

    bad, straight = 0, {}
    for r in ten:
        ours, theirs = ways["layer"](r), ways["powerbi"](r)
        wrong = difference(ours, theirs)
        bad += bool(wrong)
        print(f"{r['id']:5}{len(ours['rows']):6} rows  {'DIFFERENT: ' + wrong[:200] if wrong else 'the same'}  {r['ask']}")
        # our SQL straight to DuckDB. Kept only when it gives the same rows
        try:
            con, text, values = sql.duckdb.connect(str(sql.copy), read_only=True), ours["sql"], values_in(ours["sql"])
            if not difference({"rows": con.execute(text, values).fetchall() if values else con.execute(text).fetchall()}, ours):
                straight[r["id"]] = lambda con=con, text=text, values=values: (con.execute(text, values) if values else con.execute(text)).fetchall()
        except Exception:
            pass
    if bad:
        raise SystemExit(f"{bad} of {len(ten)} are not the same request. Nothing is timed.")
    if a.check:
        return
    times = {(r["id"], w): [] for r in ten for w in ways} | {(i, "duckdb alone"): [] for i in straight} | {("nothing", w): [] for w in ("powerbi", "duckdb alone")}
    jobs = {(r["id"], w): (lambda r=r, w=w: ways[w](r)) for r in ten for w in ways} | {(i, "duckdb alone"): f for i, f in straight.items()}
    jobs |= {("nothing", "powerbi"): power.ready, ("nothing", "duckdb alone"): (lambda c=sql.duckdb.connect(str(sql.copy), read_only=True): c.execute("SELECT 1").fetchall())}
    for f in jobs.values():
        for _ in range(a.warm):
            f()
    dice = random.Random(7)
    for _ in range(a.times):        # mixed order, so that a slow moment of the PC hits both
        for k in dice.sample(sorted(jobs), len(jobs)):
            times[k].append(clock(jobs[k]))
    every = {w: [t for (i, way), v in times.items() if way == w and i != "nothing" for t in v] for w in ("powerbi", "layer", "duckdb alone")}
    out = {"times": a.times, "duckdb": sql.duckdb.__version__, "python": platform.python_version(), "pc": platform.processor(), "all": {w: stats(v) | {"times_ms": None} for w, v in every.items() if v},
           "requests": [{**r, **{w: stats(times[r["id"], w]) for w in ("powerbi", "layer", "duckdb alone") if (r["id"], w) in times}} for r in ten], "nothing": {w: stats(times["nothing", w]) for w in ("powerbi", "duckdb alone")}}
    cell = lambda s: f"{s['median_ms']:.1f} / {s['slowest_ms']:.1f}" if s else "not measured"
    text = ["# Speed: the same ten requests", "", f"Median / slowest of {a.times}, in milliseconds. Written by `speed.py`. The database under our layer is DuckDB {out['duckdb']}. Under Power BI it is the engine inside Power BI Desktop.", "", "| Request | Power BI | Own layer | The same SQL straight to DuckDB |", "|---|---|---|---|"]
    text += [f"| {r['ask']} | {cell(r['powerbi'])} | {cell(r['layer'])} | {cell(r.get('duckdb alone'))} |" for r in out["requests"]]
    text += [f"| **All of them** | {cell(out['all']['powerbi'])} | {cell(out['all']['layer'])} | {cell(out['all'].get('duckdb alone'))} |", f"| A query that asks for nothing | {cell(out['nothing']['powerbi'])} | | {cell(out['nothing']['duckdb alone'])} |", ""]
    folder = pathlib.Path(a.out)
    (folder / "speed.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    (folder / "speed.md").write_text("\n".join(text), encoding="utf-8", newline="\n")
    print("\n" + "\n".join(text))


if __name__ == "__main__":
    main()
