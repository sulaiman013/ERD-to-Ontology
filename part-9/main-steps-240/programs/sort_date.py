"""Which of the 240 questions depend on the day on which the data ends? Sorted by an isolated Opus from wish and key, before any new answer. Two passes in different order, a third one decides.
    python sort_date.py      prints only counts"""
import json, random, sys, re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "order-slip/ai"))
import models
SYSTEM = """You sort test questions for a data chatbot. The person asks on 27 December 2026. The company's data covers 1 January 2015 to 31 December 2024 and nothing after that.

For each question decide: does the right reply depend on knowing on which day the data ends? Say yes if a person who gets the right reply must be told where the data ends, if a word like "today", "now", "current", "last year", "this month", "still open" or a date after 2024 has to be read against the last day of the data, or if the state at the end of the data is what the number stands for. Say no if the question names its own period inside 2015 to 2024, covers all years without a claim about today, or needs no number.

Reply with one JSON object and nothing else: {"yes": ["id", ...], "no": ["id", ...]}. Every id exactly once."""
exam = json.loads((HERE.parent / "table-only/exam.json").read_text(encoding="utf-8")); text = {x["id"]: json.dumps({"id": x["id"], "typed": x["text"], "wish": x["wish"], "right": [r["answer"] for r in x["key"]["readings"]], "must_say": x["key"]["must_say"]}, ensure_ascii=False) for x in exam}
def ask(ids):
    for _ in range(3):
        got = json.loads(re.search(r"\{.*\}", models.opus([{"role": "system", "content": SYSTEM}, {"role": "user", "content": "\n".join(text[i] for i in ids)}])["text"], re.S)[0])
        if sorted(got["yes"] + got["no"]) == sorted(ids): return {i: i in got["yes"] for i in ids}
    raise SystemExit("not every id came back")
def passes(ids, seed):
    ids = sorted(ids); random.Random(seed).shuffle(ids); return [ids[i:i + 30] for i in range(0, len(ids), 30)]
with ThreadPoolExecutor(8) as pool:
    a, b = [{k: v for d in pool.map(ask, passes(text, s)) for k, v in d.items()} for s in (1, 2)]
    differ = [i for i in text if a[i] != b[i]]; c = {k: v for d in pool.map(ask, passes(differ, 3)) for k, v in d.items()} if differ else {}
out = {i: c.get(i, a[i]) for i in text}; (HERE / "date-questions.json").write_text(json.dumps(sorted(i for i, v in out.items() if v)), encoding="utf-8")
print("depend on the end of the data:", sum(out.values()), "of", len(out), "| the two passes differed on", len(differ))
