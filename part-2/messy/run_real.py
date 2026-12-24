"""Asks every line of a set in three ways, several times, with DeepSeek. Same prompts, engine and one retry as the main test.
    python run_real.py real-open.json out-open --runs 3
  bare    tables, columns and relationships only, the line as typed
  plain   the same with measures and descriptions, the line as typed: "out of the box"
  helped  as plain, but helper.py goes first
A follow-up line always comes with the question before it, in all three ways, as in any chat."""
import argparse, concurrent.futures as cf, json, pathlib, random, sys, time
HERE = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE)]
import run, openrouter                                                                              # noqa: E402
from helper import Helper, empty                                                                    # noqa: E402
LEVEL = {"bare": "model", "plain": "model_measures", "helped": "model_measures"}


class Real(run.Runner):
    def __init__(self, budget):
        run.call = openrouter.call
        super().__init__(HERE.parent, HERE.parent / "../questions/questions.json", HERE, budget)
        self.help = Helper(self.run_dax)

    def turn(self, level, text):
        """One question to the model, with the same single retry after an error as in the main test."""
        self.questions = {**self.questions, text: text}
        return super().answer(openrouter.MODEL, level, text, 0)

    def one(self, job):
        item, way, n, out = job; path = out / way / f"{item['id']}-{n}.json"
        if path.exists(): return "kept"
        level, first, line, rec = LEVEL[way], item.get("first"), item["line"], {}
        try:
            before = self.turn(level, first) if first else None
            if way != "helped":
                got = self.turn(level, (f"Earlier in this chat the person asked: {first}\nThe query for it was:\n{before.get('dax')}\n\nNow the person types: {line}" if first else line))
            else:
                p = self.help.prepare(line, first, before and before.get("dax"))
                if "recipe" in p:
                    d = {"action": "dax", **p["recipe"]}; got = {**self.execute(level, d), "action": "dax", "message": d["message"], "cost_usd": 0, "ms": 0}
                else:
                    got = self.turn(level, p["text"])
                    if got.get("action") == "dax" and not got.get("error") and empty(got):
                        got = {**self.turn(level, p["text"] + f"\n\nYour query was:\n{got['dax']}\n\nIt came back empty. Check the filter against the notes. If there really is nothing, reply with \"cannot\" and say what is missing."), "second_try": "empty"}
                rec["notes"] = p.get("notes")
        except run.Stop as e: return f"STOPPED {e}"
        except Exception as e: return f"FAILED {item['id']} {way}: {str(e)[:200]}"
        rows = got.get("rows"); got["rows"] = rows[:80] if rows else rows
        rec.update(id=item["id"], kind=item["kind"], way=way, run=n, first=first, line=line, **{k: got.get(k) for k in ("action", "message", "dax", "columns", "rows", "row_count", "error", "cost_usd", "ms", "second_try")})
        path.parent.mkdir(parents=True, exist_ok=True); path.write_text(json.dumps(rec, ensure_ascii=False, default=run.plain), encoding="utf-8"); return "done"


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("set"); a.add_argument("out"); a.add_argument("--runs", type=int, default=3); a.add_argument("--ways", default="bare,plain,helped"); a.add_argument("--budget", type=float, default=0.15); a = a.parse_args()
    items = json.loads((HERE / a.set).read_text(encoding="utf-8")); r = Real(10); r.budget = r.before + a.budget; out = HERE / a.out
    jobs = [(i, w, n, out) for i in items for w in a.ways.split(",") for n in range(1, a.runs + 1)]; random.Random(3).shuffle(jobs); t = time.time(); c = {}
    with cf.ThreadPoolExecutor(8) as pool:
        for x in pool.map(r.one, jobs):
            k = x.split()[0]; c[k] = c.get(k, 0) + 1
            if k in ("FAILED", "STOPPED") and c[k] < 4: print(x)
    print(c, f"${run.spent[0]:.3f}, {time.time() - t:.0f} s")
