"""The loop agent of ../order-slip/ai/old_bot.py for any setup of Study 1 that needs no search, on the local copy in DuckDB.

The loop is the same line for line. Only the instruction (prompts.system_prompt of Part 7) and the way a step gets its data depend on the setup.
Own SQL goes through the guard of Part 7. Two changes in it, because the database is DuckDB: // is a division and not a comment, and unnest, range and
generate_series may stand after FROM."""
import json, re, sys, threading
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
P = HERE.parent
sys.path[:0] = [str(P / "order-slip/ai"), str(P / "part-7/runner")]
import common                       # original pages and original metrics: the folders of Part 7
import old_bot
import guard
from old_bot import EMPTY, NO_MORE, ONE_MORE, blank, openrouter, parse, plain, prompts
guard.TOKEN = re.compile(guard.TOKEN.pattern.replace(r"|//[^\n]*", "").replace("(?P<sign><>", "(?P<sign>//|<>"), re.X | re.S)
guard.TABLE_FUNCTIONS |= {"unnest", "range", "generate_series"}
SETUPS, SECONDS, MOST = ("raw", "clean", "star_described", "layer", "layer_text"), 90, 10_000
BASE = old_bot.STAR.base
BASE.execute("SET enable_external_access = false"); BASE.execute("SET lock_configuration = true")


def system(setup):
    text = prompts.system_prompt(setup)
    if "sql" in prompts.ACTIONS[setup]:
        assert text.count("Snowflake") == 1, setup
        text = text.replace("one Snowflake SQL statement", "one DuckDB SQL statement")
    assert "Snowflake" not in text, setup
    return text


def run_sql(statement, schema="main"):
    """An own cursor for every statement, in the schema of the setup (names work without it, as at the vendors), stopped after 90 seconds."""
    at = BASE.cursor(); at.execute(f"USE {schema}"); clock = threading.Timer(SECONDS, at.interrupt); clock.start()
    try:
        found = at.execute(statement); rows = found.fetchmany(MOST + 1)
        return {"columns": [c[0] for c in found.description], "rows": [[old_bot.local.plain(v) for v in row] for row in rows[:MOST]], "more": len(rows) > MOST}
    except Exception as e:
        if "nterrupt" in type(e).__name__ + str(e): raise ValueError(f"The query ran longer than {SECONDS} seconds and was stopped.") from None
        raise
    finally: clock.cancel(); at.close()


DATES = {}


def dates(setup):
    """First and last day of every date column, as the bench of Part 7 wrote them for own SQL."""
    if "sql" not in prompts.ACTIONS[setup]: return old_bot.dates()
    schema = prompts.PLACE[setup]
    if schema not in DATES:
        found = [(f"{t}.{c}", *run_sql(f"SELECT CAST(MIN({c}) AS VARCHAR), CAST(MAX({c}) AS VARCHAR) FROM {schema}.{t}")["rows"][0]) for t, about in prompts.context()["tables"][schema].items() if t != "dim_date" for c in about["dates"]]
        DATES[schema] = "\n".join(f"- {n}: {str(a)[:10]} to {str(b)[:10]}" for n, a, b in found if a is not None)
    return DATES[schema]


class Bot(old_bot.OldBot):
    def __init__(self, setup, name, budget, effort):
        super().__init__(name, budget, effort); self.setup, self.system = setup, system(setup)

    def act(self, d):
        if d["action"] != "sql": return super().act(d)
        try: a = run_sql(guard.check(d.get("sql"), prompts.PLACE[self.setup]), prompts.PLACE[self.setup])
        except guard.NotAllowed as e: return {"bad": str(e)}
        except Exception as e: return {"bad": " ".join(str(e).split())[:700]}
        rows = [[plain(v) for v in row] for row in a["rows"]]
        return {"bad": None, "empty": blank(rows), "back": prompts.result_text({"columns": a["columns"], "rows": rows, "note": None, "more": a["more"]})}

    def turn(self, message):
        took, steps = {"usd": 0.0, "seconds": 0.0, "out": 0, "calls": 0, "trouble": []}, []
        action = reply = None
        failed_before = checked = closed = False
        while len(steps) < prompts.STEPS and not reply:
            said = openrouter.ask(self.name, [{"role": "system", "content": self.system}, {"role": "user", "content": prompts.step_prompt(message, None, steps)}], self.budget, self.effort, json_only=False)
            for part in ("usd", "seconds", "out"): took[part] += said[part]
            took["calls"] += 1; took["trouble"] += said["trouble"]
            step, last = {"said": said["text"]}, len(steps) + 1 == prompts.STEPS
            steps.append(step)
            try:
                d = parse(said["text"]); action = d.get("action")
                step["said"] = said["text"] if d.get("plain_words") else json.dumps(d, ensure_ascii=False)
                if action in prompts.ENDINGS:
                    if not isinstance(d.get("message"), str) or not d["message"].strip(): raise ValueError("the ending has no message")
                    reply = d["message"].strip(); break
                if action not in prompts.ACTIONS[self.setup]: raise ValueError(f"there is no action {action!r} here")
            except ValueError as e: got = {"bad": f"{str(e)[0].upper()}{str(e)[1:]}. Reply with one JSON object from the list."}
            else:
                if closed or last:
                    step.update(back="Nothing was run. Only an ending is possible now.", closed=True); continue
                got = self.act(d)
            step.update(got)
            if got["bad"]:
                closed = closed or failed_before
                step["back"] = (NO_MORE if failed_before else ONE_MORE).format(why=got["bad"]); failed_before = True
            else:
                failed_before = False
                if got.get("empty") and not checked:
                    checked = True; step["back"] += "\n" + EMPTY.format(dates=dates(self.setup))
            step["closed"] = closed
        return {"message": message, "reply": reply or "(no answer after eight steps)", "action": action if reply else "none", "steps": [{"said": s["said"], "back": str(s.get("back"))[:3000]} for s in steps], **took}
