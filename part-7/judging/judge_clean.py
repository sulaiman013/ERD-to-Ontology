"""Judge A, isolated: Opus 5.6 through 'claude -p' as the chatbots use it. No project files, no memory, no chat, no tools: only the brief, the key and the replies.

Why: the judges of rounds 1 to 3 were agents inside the project. Their prompt held the project notes too, and in round 4 even messages about what the round was for.
None of them was told which setup a reply belongs to. But a judge should not know what somebody hopes for. Found on 2026-12-27, before any verdict of round 4 was looked at.

    python judge_clean.py --folder judge-4        judges the packets in ../runner/judge-4 again, into ../runner/judge-4-clean (all replies to a question together, as before)
    python judge_clean.py --sample 480            round 3: that many answers by chance, the same number for every setup, against judge A. Writes ../runner/results-100/isolated-judge.md
    options: --at-once 6, --seconds 160 (starts nothing new after that; the same command goes on)
"""
import argparse
import concurrent.futures as cf
import csv
import random
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "runner"
sys.path[:0] = [str(HERE), str(RUNNER)]
import models
from bare import bare
from common import DEEPSEEK, OPUS, PLACES, TWELVE, Stop, load, question_file, save
from judge_b import SYSTEM, kappa, read, text_of
from packets import KIND, key as key_of

MOST = 16        # replies in one call


def one(job, folder, until):
    name, key, question, answers = job
    path = folder / f"{name}.json"
    if path.exists():
        return "kept"
    for wait in (3, 20, None):
        if time.time() > until:
            return "later"
        try:
            got = models.opus(SYSTEM, text_of(key, question, answers))
            save(path, {"question_id": question["question_id"], "verdicts": read(got["text"], [a["code"] for a in answers]), "cost_usd": got["cost_usd"]})
            return "done"
        except Stop:
            raise
        except Exception as e:
            said = str(e)[:200]
        if wait:
            time.sleep(wait)
    print(name, said)
    return "failed"


def run(jobs, folder, a):
    start = time.time()
    with cf.ThreadPoolExecutor(a.at_once) as pool:
        count = Counter(pool.map(lambda j: one(j, folder, start + a.seconds), jobs))
    print(dict(count), f"list price ${sum(load(p)['cost_usd'] for p in folder.glob('*.json')):.2f}, {time.time() - start:.0f} s")
    return not set(count) - {"kept", "done"}


def of_packet(path, label):
    keys = {str(k["id"]): k for k in load(path.with_name(path.name.replace("packet", "key")))}
    for q in load(path):
        for i in range(0, len(q["answers"]), MOST):
            yield f"{label}-{q['question_id']}-{i // MOST + 1}", keys[str(q["question_id"])], q, q["answers"][i:i + MOST]


def packets(a):
    source, to, folder = RUNNER / a.folder, RUNNER / f"{a.folder}-clean", HERE / f"clean-{a.folder}"
    labels = [p.stem[7:] for p in sorted(source.glob("packet-*.json")) if p.stem != "packet-third"]
    if not run([j for l in labels for j in of_packet(source / f"packet-{l}.json", l)], folder, a):
        return
    maps, given = RUNNER / a.folder.replace("judge", "judge-map"), {}
    for l in labels:
        v = [x for p in sorted(folder.glob(f"{l}-Q*.json")) for x in load(p)["verdicts"]]
        save(to / f"verdicts-{l}.json", v)
        by = {x["code"]: x["verdict"] for x in v}
        for code, path in load(maps / f"{l}.json").items():
            given.setdefault(path, {})["main" if l.isdigit() else l.split("-")[0]] = (by[code], l, code)
    # where the two judges of a rubric question differ, a third call decides
    differ = {g["main"][2]: path for path, g in given.items() if "rubric" in g and g["rubric"][0] != g["main"][0]}
    jobs = []
    for l in labels:
        if l.isdigit():
            for name, key, q, answers in of_packet(source / f"packet-{l}.json", f"third-{l}"):
                if mine := [x for x in answers if x["code"] in differ]:
                    jobs.append((name, key, q, mine))
    print(f"{sum('rubric' in g for g in given.values())} answers had two judges, {len(differ)} times they differ")
    if run(jobs, folder, a):
        save(to / "verdicts-third.json", [x for p in sorted(folder.glob("third-*.json")) for x in load(p)["verdicts"]])
        save(to / "third-map.json", differ)
        print("complete")


def sample(a):
    with open(RUNNER / "results-100/results.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    dice, each = random.Random(34), a.sample // len(TWELVE)
    chosen = [r for s in TWELVE for r in dice.sample([r for r in rows if r["setup"] == s], each)]
    by, code = {}, {}
    for i, r in enumerate(dice.sample(chosen, len(chosen))):
        code[f"c{i:03d}"] = r
        by.setdefault(r["question_id"], []).append({"code": f"c{i:03d}", "kind": KIND[r["end"]], "reply": bare(r["message"])})
    given = question_file(PLACES["hundred"])[1]
    about = {str(q["id"]): q for q in given}
    jobs = [(f"{q}", key_of({q}, given)[0], {"question_id": q, "question": about[q]["text"], "history": about[q].get("history")}, x) for q, x in sorted(by.items())]
    folder = HERE / "clean-sample"
    if not run(jobs, folder, a):
        return
    said = {v["code"]: v for p in folder.glob("*.json") for v in load(p)["verdicts"]}
    pairs = [(code[c]["verdict"], v["verdict"], code[c]) for c, v in said.items()]
    good = [(x == "good", y == "good") for x, y, _ in pairs]
    part = lambda rows: f"{100 * sum(x == 'good' for x, _, _ in rows) / len(rows):.1f}% / {100 * sum(y == 'good' for _, y, _ in rows) / len(rows):.1f}%"
    lines = ["# An isolated judge on answers of round 3", "", f"Opus 5.6 without project files, memory or chat, on {len(pairs)} answers by chance, {each} for each setup. Judge A had seen the project notes.", "",
             f"- The same verdict: {sum(x == y for x, y, _ in pairs)} of {len(pairs)} (kappa {kappa([(x, y) for x, y, _ in pairs]):.2f}). Good or not good: {sum(x == y for x, y in good)} of {len(good)} the same ({100 * sum(x == y for x, y in good) / len(good):.1f} percent, kappa {kappa(good):.2f}).", "",
             "Good answers, judge A / isolated judge:", "", f"- DeepSeek {part([p for p in pairs if p[2]['model'] == DEEPSEEK])}, Opus {part([p for p in pairs if p[2]['model'] == OPUS])}",
             f"- setups with the ontology or the pages {part([p for p in pairs if 'ontology' in p[2]['setup'] or p[2]['setup'] == 'layer_text'])}, the others {part([p for p in pairs if not ('ontology' in p[2]['setup'] or p[2]['setup'] == 'layer_text')])}",
             f"- setups with my layer {part([p for p in pairs if p[2]['setup'].startswith('layer')])}", ""]
    lines += [f"- `{s}` {part([p for p in pairs if p[2]['setup'] == s])}" for s in TWELVE]
    save(RUNNER / "results-100/isolated-judge.md", "\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--folder")
    p.add_argument("--sample", type=int)
    p.add_argument("--at-once", type=int, default=6)
    p.add_argument("--seconds", type=int, default=160)
    p = p.parse_args()
    packets(p) if p.folder else sample(p)
