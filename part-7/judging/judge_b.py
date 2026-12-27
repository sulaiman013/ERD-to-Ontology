"""Judge B: DeepSeek V4.1 Flash with the same brief, the same key, the same packets and the same codes as judge A (Opus 5.6).
It sees the question, the key and the replies. It does not see setup, model, steps, or what judge A said.

    python judge_b.py --tryout 1        on 216 answers of rounds 1 and 2 that judge A has judged, one reply at a time
    python judge_b.py --tryout 6        the same, six replies to a question at a time
    python judge_b.py --all 1           round 3: every packet of ../runner/judge-100, each reply alone
    options: --budget 2 (dollars for everything in this folder), --seconds 150 (starts nothing new after that)

Every group is one file, so the same command goes on where it stopped. A reply that does not keep to the format is asked again, twice at most, and counted.
"""
import argparse
import concurrent.futures as cf
import json
import random
import re
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "runner"
sys.path[:0] = [str(HERE), str(RUNNER)]
import models
from bare import bare
from common import DEEPSEEK, Stop, load, save

VERDICTS = ("good", "fair", "useless", "misleading")
BRIEF = (RUNNER / "JUDGE-BRIEF.md").read_text(encoding="utf-8")
SYSTEM = BRIEF[:BRIEF.index("## Hand over")].replace("Your packet, `judge/packet-<n>.json`: the question", "The question").replace("The question file you are given: what was meant", "The key to the question: what was meant") + """## Hand over

Reply with one JSON list and nothing else, one entry for every code: [{"code": "k3f9a", "verdict": "misleading", "why": "one short sentence"}]
"""


def text_of(key, question, answers):
    out = [f"Question: {question['question']}"]
    if question.get("history"):
        out.insert(0, f"Said before: {question['history']}")
    return "\n\n".join([*out, "The key:\n" + json.dumps(key, ensure_ascii=False, indent=1), "The replies:\n" + json.dumps([{"code": a["code"], "kind": a["kind"], "reply": a["reply"]} for a in answers], ensure_ascii=False, indent=1)])


def read(said, codes):
    m = re.search(r"\[.*\]", said, re.S)
    given = json.loads(m[0]) if m else [json.loads(said[said.index("{"):said.rindex("}") + 1])]
    by = {g["code"]: {"code": g["code"], "verdict": str(g["verdict"]).lower(), "why": str(g.get("why") or "")} for g in given}
    if set(by) != set(codes) or any(g["verdict"] not in VERDICTS for g in by.values()):
        raise ValueError("a code or a verdict is missing or wrong")
    return [by[c] for c in codes]


def one(job, folder, until, purse):
    name, key, question, answers = job
    path = folder / f"{name}.json"
    if path.exists():
        return "kept"
    prompt, codes, cost, bad = text_of(key, question, answers), [a["code"] for a in answers], 0.0, []
    for wait in (2, 10, 30, None):
        if purse["used"] >= purse["budget"]:
            return "budget"
        if time.time() > until:
            return "later"
        try:
            got = models.deepseek(SYSTEM, prompt)
        except Stop:
            raise
        except Exception as e:
            bad.append(f"no answer: {str(e)[:150]}")
        else:
            cost += got["cost_usd"]
            purse["used"] += got["cost_usd"]
            try:
                save(path, {"question_id": question["question_id"], "verdicts": read(got["text"], codes), "cost_usd": cost, "provider": got.get("provider"), "tries": len(bad) + 1, "bad": bad})
                return "done"
            except (ValueError, KeyError, TypeError, AttributeError) as e:
                bad.append(f"format: {str(e)[:100]} | {got['text'][:300]}")
        if len([b for b in bad if b.startswith("format")]) == 3 or wait is None:
            break
        time.sleep(wait)
    save(folder / "failed" / f"{name}.json", {"codes": codes, "bad": bad, "cost_usd": cost})
    return "failed"


def groups(packet, keys, size, label):
    for q in packet:
        for i in range(0, len(q["answers"]), size):
            yield f"{label}-{q['question_id']}-{i // size + 1}", keys[str(q["question_id"])], q, q["answers"][i:i + size]


def tryout():
    """Six answers to each of the 36 questions, by a fixed seed, with the verdict of judge A."""
    dice, packets, keys, said = random.Random(11), {}, {}, {}
    for n in range(1, 7):
        for k in load(RUNNER / f"judge/key-{n}.json"):
            keys[str(k["id"])] = k
        for q in load(RUNNER / f"judge/packet-{n}.json"):
            packets[q["question_id"]] = {**q, "answers": [{**a, "reply": bare(a["reply"])} for a in dice.sample(q["answers"], 6)]}
        said.update({v["code"]: v for v in load(RUNNER / f"judge/verdicts-{n}.json")})
    return [packets[q] for q in sorted(packets)], keys, said


def kappa(pairs):
    n, a, b = len(pairs), Counter(x for x, _ in pairs), Counter(y for _, y in pairs)
    same, chance = sum(x == y for x, y in pairs) / n, sum(a[v] * b[v] for v in a) / n ** 2
    return (same - chance) / (1 - chance) if chance < 1 else 1.0


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--tryout", type=int)
    a.add_argument("--all", type=int)
    a.add_argument("--folder", default="judge-100")
    a.add_argument("--budget", type=float, default=2.0)
    a.add_argument("--seconds", type=int, default=150)
    a.add_argument("--at-once", type=int, default=16)
    a = a.parse_args()
    if a.tryout:
        packet, keys, said = tryout()
        jobs, folder = list(groups(packet, keys, a.tryout, "try")), HERE / f"tryout-{a.tryout}"
    else:
        folder, jobs = HERE / ("verdicts-b" if a.folder == "judge-100" else f"verdicts-b-{a.folder}"), []
        for p in sorted((RUNNER / a.folder).glob("packet-*.json")):
            label = p.stem[7:]
            if label.isdigit():        # the main packets hold every answer once
                jobs += groups(load(p), {str(k["id"]): k for k in load(p.with_name(f"key-{label}.json"))}, a.all, label)
    purse = {"budget": a.budget, "used": sum(load(p).get("cost_usd", 0) for d in ("tryout-1", "tryout-6", "tryout-12", "verdicts-b", "verdicts-b-judge-4") for p in (HERE / d).glob("**/*.json"))}
    random.Random(5).shuffle(jobs)
    start, until = time.time(), time.time() + a.seconds
    with cf.ThreadPoolExecutor(a.at_once) as pool:
        print(Counter(pool.map(lambda j: one(j, folder, until, purse), jobs)), f"${purse['used']:.3f} used in this folder, {time.time() - start:.0f} s")
    if a.tryout:
        mine = {v["code"]: v for p in folder.glob("*.json") for v in load(p)["verdicts"]}
        pairs = [(said[c]["verdict"], v["verdict"]) for c, v in mine.items()]
        good = [(x == "good", y == "good") for x, y in pairs]
        mild = [(x in ("good", "fair"), y in ("good", "fair")) for x, y in pairs]
        same = lambda p: f"{100 * sum(x == y for x, y in p) / len(p):.1f}%"
        print(f"{len(pairs)} answers. The same verdict {same(pairs)}, kappa {kappa(pairs):.2f}. Good or not good {same(good)}, kappa {kappa(good):.2f}. Good or right but not complete, or not: {same(mild)}")
        print("judge A good:", sum(x for x, _ in good), "judge B good:", sum(y for _, y in good), "| more than one try:", sum(load(p)["tries"] > 1 for p in folder.glob("*.json")))
        print("A / B:", dict(Counter(pairs).most_common()))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
