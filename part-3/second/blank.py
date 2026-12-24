"""The third run: an empty result goes back to the AI once, with how far the data reaches.

    python second/blank.py --show          the two lists of dates, read from the model and from the database
    python second/blank.py                 the second look for every answer of the first run that came back empty
"""
import concurrent.futures as cf
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
FIRST = HERE.parent
sys.path.insert(0, str(HERE))
sys.argv, asked = sys.argv[:1], sys.argv[1:]
from run2 import load  # noqa: E402

r = load("part3_run_again", FIRST / "run.py")
t = load("part3_tally", FIRST / "tally.py")


def reach_powerbi(engine):
    """First and last value of every visible date and year in the model."""
    model = json.loads((FIRST.parent / "part-2/context/model.json").read_text(encoding="utf-8"))
    lines = []
    for table in model["tables"]:
        for c in table["columns"]:
            if not c["hidden"] and (c["type"] == "Date" or c["name"].endswith("Year")):
                name = f"'{table['name']}'[{c['name']}]"
                low, high = engine.run(f"EVALUATE ROW(\"a\", MIN({name}), \"b\", MAX({name}))")["rows"][0]
                if low is not None:
                    lines.append(f"- {name}: {str(low)[:10]} to {str(high)[:10]}")
    return "\n".join(lines)


def reach_sql(engine):
    """First and last value of every date in the database."""
    lines = []
    for table, column in engine.run("SELECT table_name, column_name FROM information_schema.columns WHERE data_type LIKE 'DATE%' OR data_type LIKE 'TIMESTAMP%' ORDER BY table_name, ordinal_position")["rows"]:
        low, high = engine.run(f'SELECT MIN("{column}"), MAX("{column}") FROM "{table}"')["rows"][0]
        if low is not None:
            lines.append(f"- {table}.{column}: {str(low)[:10]} to {str(high)[:10]}")
    return "\n".join(lines)


def main():
    out = HERE / "blank"
    runner = r.Runner({}, out, {"claude": 6.0, "openrouter": 0.4}, ("sql", "powerbi"))
    runner.ledger.used = {"openrouter": 0.0, "claude": 0.0}
    reach = {"sql": reach_sql(runner.engine["sql"]), "powerbi": reach_powerbi(runner.engine["powerbi"])}
    if asked == ["--show"]:
        return print(reach["powerbi"], "\n\n" + reach["sql"])

    def again(path):
        rel = path.relative_to(FIRST)
        to = out / rel
        if to.exists():
            return "kept"
        a = json.loads(path.read_text(encoding="utf-8"))
        s = a["setup"]
        text = (f"{a['question']}\n\nYour query was:\n{a['sent']}\n\nIt came back empty, or with an empty column. That can mean that the data does not reach that far. First and last date in the data:\n{reach[s]}\n\n"
                "Reply again in the same JSON form. You may send another query, ask one question back, or say that you cannot and pass the reason on.")
        raw, cost, ms, _ = runner.ask(a["model"], s, text)
        try:
            d = r.part2.parse(raw, r.ACTION[s])
        except Exception:
            d = {"action": "error", "message": "not the JSON that was asked for"}
        result = runner.execute(s, d) if d["action"] == r.ACTION[s] else {k: None for k in ("sent", "sql", "columns", "rows", "row_count", "query_ms", "error", "refused")}
        new = {**a, "first_empty": {k: a.get(k) for k in ("sent", "message", "columns", "rows")}, "raw_blank": raw, "cost_usd": a["cost_usd"] + cost, "ms": a["ms"] + ms, "action": d["action"], "message": d.get("message"), **result}
        to.parent.mkdir(parents=True, exist_ok=True)
        to.write_text(json.dumps(new, ensure_ascii=False), encoding="utf-8")
        return "done"

    todo = []
    for path, a in ((p, json.loads(p.read_text(encoding="utf-8"))) for p in sorted(FIRST.glob("runs-[12]/*/*/*.json"))):
        if a["setup"] in ("sql", "powerbi") and a["action"] not in ("ask", "cannot", "error") and not a.get("error") and t.blank(a.get("rows")):
            todo.append(path)
    print(len(todo), "answers came back empty")
    with cf.ThreadPoolExecutor(10) as pool:
        print(list(pool.map(again, todo)))


if __name__ == "__main__":
    main()
