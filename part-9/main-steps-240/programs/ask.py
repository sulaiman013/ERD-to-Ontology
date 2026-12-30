"""The 240 independent questions on one setup of Study 1, original definitions, the loop agent.
    python ask.py --setup raw|clean|star_described|layer|layer_text --model deepseek|opus --runs 2 --budget X [--at-once 20]      the same command goes on"""
import argparse, json, os, random, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); ap.add_argument("--setup", required=True); ap.add_argument("--model", choices=["deepseek", "opus"], required=True)
ap.add_argument("--runs", type=int, required=True); ap.add_argument("--budget", type=float, required=True); ap.add_argument("--at-once", type=int, default=20); ap.add_argument("--seconds", type=int, default=100_000)
args = ap.parse_args()
from bot import HERE, SETUPS, Bot, openrouter, system
assert args.setup in SETUPS
desk = f"{args.model}_{args.setup}"; (HERE / "runs" / desk).mkdir(parents=True, exist_ok=True); (HERE / "runs" / f"{desk}.system.txt").write_text(system(args.setup), encoding="utf-8")
items = json.loads((HERE.parent / "table-only/exam.json").read_text(encoding="utf-8"))
budget, began, faults, stop, late = openrouter.Budget(args.budget, "ladder-" + desk), time.time(), [], threading.Event(), []
bot = Bot(args.setup, args.model, budget, {"deepseek": "max", "opus": "medium"}[args.model])


def one(job):
    run, q = job; path = HERE / "runs" / desk / f"{q['id']}-{run}.json"
    if path.exists() or stop.is_set() or time.time() - began > args.seconds: return
    box = {}
    def work():
        try: box["got"] = bot.turn(q["text"])
        except openrouter.Stop as why: stop.set(); box["fault"] = str(why)
        except Exception as error: box["fault"] = f"{q['id']} {type(error).__name__}: {str(error)[:200]}"
    t = threading.Thread(target=work, daemon=True); t.start(); t.join(600)
    if "fault" in box: faults.append(box["fault"]); return
    if "got" not in box: late.append(q["id"])
    got = box.get("got") or {"message": q["text"], "reply": "(no answer after ten minutes)", "action": "none", "missing": True}
    part = path.with_suffix(".part"); part.write_text(json.dumps({"id": q["id"], "run": run, "desk": desk, **got}, ensure_ascii=False, default=str), encoding="utf-8"); part.replace(path)


jobs = [(r, q) for r in range(1, args.runs + 1) for q in items]; random.Random(7).shuffle(jobs)
with ThreadPoolExecutor(args.at_once) as pool: list(pool.map(one, jobs))
print(f"{desk}: {time.time() - began:.0f} s, saved {len(list((HERE / 'runs' / desk).glob('*.json')))} of {len(jobs)}, used in all ${budget.used:.3f}, after ten minutes {len(late)}, faults {len(faults)}", *sorted(set(faults))[:4], sep="\n  ", flush=True)
os._exit(0)
