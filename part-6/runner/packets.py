"""Shuffled packets for the judges. A packet shows the question and the final words, and nothing about setup, model, run, steps or queries.

    python packets.py --judges 4 --second 150        reads runs-sealed/, writes judge/ (for judges) and judge-map/ (not for judges)
"""
import argparse
import random
import re
import sys
from collections import Counter

from common import PLACES, load, save

KIND = {"answer": "answers", "ask": "asks back", "cannot": "says it cannot", "none": "gave no answer"}
TELLS = re.compile(r"\b(SQL|Databricks|ontology|semantic|layer|metrics?|dimensions?|quer(?:y|ies)|columns?|tables?|schema|dim_\w+|fact_\w+|acme_\w+|pages/\w+)\b", re.I)
MAIL = re.compile(r"[\w.+-]+@[\w-]+\.\w+")
LETTERS = "abcdefghjkmnpqrstuvwxyz23456789"


def codes(dice, used):
    while True:
        c = "".join(dice.choices(LETTERS, k=5))
        if c not in used:
            used.add(c)
            yield c


def packet(items, code, dice):
    by_question, way_back, out = {}, {}, []
    for path, rec in items:
        by_question.setdefault(rec["question_id"], []).append((path, rec))
    for qid in dice.sample(sorted(by_question), len(by_question)):
        mine, answers = dice.sample(by_question[qid], len(by_question[qid])), []
        for path, rec in mine:
            c = next(code)
            way_back[c] = path
            answers.append({"code": c, "kind": KIND[rec["action"]], "reply": rec["message"]})
        out.append({"question_id": qid, "question": mine[0][1]["question"], "history": mine[0][1]["history"], "answers": answers})
    return out, way_back


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--judges", type=int, default=4)
    a.add_argument("--second", type=int, default=150)
    a.add_argument("--set", default="sealed")
    a = a.parse_args(argv)
    home, dice = PLACES["home"], random.SystemRandom()        # nobody can work the codes out again
    if (home / "judge").exists() and any((home / "judge").glob("*.json")):
        raise SystemExit("judge/ already holds packets. New codes would make the verdicts there worthless. Rename the folder first.")
    items = [(p.relative_to(home).as_posix(), load(p)) for p in sorted((home / f"runs-{a.set}").glob("*/*/*.json"))]
    if not items:
        raise SystemExit("There are no answers yet.")
    code, ids = codes(dice, set()), sorted({r["question_id"] for _, r in items})
    dice.shuffle(ids)
    sets = {str(j + 1): [i for i in items if i[1]["question_id"] in ids[j::a.judges]] for j in range(a.judges)}
    if a.second:
        sets["second"] = dice.sample(items, min(a.second, len(items)))
    for label, mine in sets.items():
        if mine:
            body, way_back = packet(mine, code, dice)
            save(home / f"judge/packet-{label}.json", body)
            save(home / f"judge-map/{label}.json", way_back)
            print(f"packet-{label}: {len(mine)} answers to {len(body)} questions")
    tells = Counter(r["setup"] for _, r in items if TELLS.search(r["message"] or ""))
    print("Replies with a word that could give the setup away:", ", ".join(f"{s} {tells[s]} of {n}" for s, n in sorted(Counter(r["setup"] for _, r in items).items())))
    if mails := [p for p, r in items if MAIL.search(r["message"] or "")]:
        print("Replies with an e-mail address, look at them first:", mails)


if __name__ == "__main__":
    main(sys.argv[1:])
