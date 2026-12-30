"""No AI is asked.   python test_bot.py"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
import bot, old_bot
from bot import Bot, guard, prompts, run_sql, system
seen = []
def fake(script):
    it = iter(script)
    def ask(name, messages, budget, effort=None, json_only=True):
        seen.append((name, effort, messages)); return {"text": next(it), "usd": .001, "seconds": 1, "out": 1, "trouble": []}
    return ask
A = lambda **k: json.dumps(k)
# 1. in the setup that exists already, the new program asks word for word what the old one asks: good request, broken one twice, empty one, end
first = sorted(m for m in prompts.layer_module("calculator").layer.METRICS)[0] if hasattr(prompts.layer_module("calculator").layer, "METRICS") else None
for script in ([A(action="ask_layer", request={"metrics": ["policy_count"]}), A(action="answer", message="x")], ["", "{bad", A(action="answer", message="x")], [A(action="ask_layer", request={"metrics": ["nothing_like_it"]})] * 2 + [A(action="ask_layer", request={"metrics": ["policy_count"]}), A(action="cannot", message="y")],
               [A(action="ask_layer", request={"metrics": ["policy_count"], "filters": [{"field": "coverage_year", "operator": "=", "value": 1900}]}), A(action="ask", message="z")], [A(action="fly")] * 8, ["plain words"]):
    seen.clear(); old_bot.openrouter.ask = fake(script); a = old_bot.OldBot("deepseek", None, "max").turn("how many policies"); one = list(seen)
    seen.clear(); bot.openrouter.ask = fake(script); b = Bot("layer_text", "deepseek", None, "max").turn("how many policies"); assert one == seen, script; assert a == b, script
print("same as the old agent: 6 scripts, steps", len(b["steps"]))
# 2. the instructions
for s in bot.SETUPS:
    t = system(s); print(f"{s:15} {len(t):7,} characters", "| definitions" if "What the words mean in this company" in t else "", "| own SQL" if "DuckDB SQL" in t else "| layer")
# 3. every schema answers, and only its own
for s, table in (("raw", None), ("clean", None), ("star_described", "fct_coverage")):
    place = prompts.PLACE[s]; tables = list(prompts.context()["tables"][place]); n = 0
    for t in tables: n += run_sql(guard.check(f"SELECT COUNT(*) FROM {t if False else place + '.' + t}", place))["rows"][0][0]
    names = {c for t in tables for c in prompts.context()["tables"][place][t]["columns"]}; have = {r[0].lower() for r in run_sql(f"SELECT column_name FROM information_schema.columns WHERE table_schema = '{place}'")["rows"]}
    print(place, len(tables), "tables", f"{n:,} rows", "| columns of the instruction that are missing:", sorted(x for x in names if x.lower() not in have)[:5]); print(bot.dates(s)[:160].replace("\n", " "))
for bad in ("SELECT * FROM acme_star.dim_agent", "SELECT * FROM read_csv('x.csv')", "SELECT * FROM 'x.csv'", "DROP TABLE acme_raw.x", "SELECT 1; SELECT 2", "SELECT * FROM information_schema.tables"):
    try: guard.check(bad, "acme_raw"); raise SystemExit("LET THROUGH " + bad)
    except guard.NotAllowed: pass
assert run_sql(guard.check("SELECT 7 // 2 AS x", "acme_raw"))["rows"] == [[3]]
for bad in ("SELECT * FROM read_text('C:/Windows/win.ini')", "COPY (SELECT 1) TO 'D:/x.csv'"):
    try: run_sql(bad); raise SystemExit("FILE ACCESS")
    except Exception as e: assert "disabled" in str(e) or "Permission" in type(e).__name__, e
# 4. a name without its schema: does the instruction promise it?
seen.clear(); t = list(prompts.context()["tables"]["acme_clean"])[0]
bot.openrouter.ask = fake([A(action="sql", sql=f"SELECT COUNT(*) FROM {t}"), A(action="sql", sql=f"SELECT COUNT(*) FROM acme_clean.{t}"), A(action="answer", message="ok")]); r = Bot("clean", "deepseek", None, "max").turn("q"); assert r["steps"][0]["back"] == r["steps"][1]["back"] and "row" in r["steps"][0]["back"], r["steps"]; print("names work without the schema")
