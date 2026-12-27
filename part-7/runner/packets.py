"""Shuffled packets for the judges. A packet shows the question and the final words, and nothing about setup, model, run, steps or queries.
Next to each packet lies a key: the right answers to its questions, with the fields that the judges of Part 6 had, and no others.

    python packets.py --judges 6 --second 150            round 1: reads runs-sealed/, writes judge/ (for judges) and judge-map/ (not for judges)
    python packets.py --round 2 --judges 3 --again 60    round 2: its three setups, with answers of round 1 mixed in, in judge-round-2/ and judge-map-round-2/
    python packets.py --set hundred --judges 25 --second 200    round 3: all answers to the 100 questions, in judge-100/ and judge-map-100/
                                                                 answers to a question with a rubric in words go to two judges
    python packets.py --set hundred --round 4 --judges 7 --second 60    round 4: its three setups, with the anchors of round 3 mixed in, in judge-4/ and judge-map-4/
    python packets.py --set hundred --third                     afterwards: where those two differ, a third judge decides
"""
import argparse
import random
import re
import sys
from collections import Counter

from common import PART7, PLACES, ROUND_1, ROUND_2, ROUND_4, load, module, question_file, save

bare = module("bare", PART7 / "judging/bare.py").bare        # round 3: nothing in a reply tells who wrote it

KIND = {"answer": "answers", "ask": "asks back", "cannot": "says it cannot", "none": "gave no answer"}
TELLS = re.compile(r"\b(SQL|Snowflake|ontology|semantic|layer|view|metrics?|dimensions?|quer(?:y|ies)|columns?|tables?|schema|dim_\w+|fact_\w+|acme_\w+|entry|entries)\b", re.I)
FOR_JUDGES = ("id", "text", "history", "wants", "right_answer", "must_say", "ask_ok", "refuse_ok", "incomplete", "would_mislead", "rubric")
OF_A_READING = ("reading", "only_if_said", "numbers", "names", "rows")
MAIL = re.compile(r"[\w.+-]+@[\w-]+\.\w+")
LETTERS = "abcdefghjkmnpqrstuvwxyz23456789"


def codes(dice, used):
    while True:
        c = "".join(dice.choices(LETTERS, k=5))
        if c not in used:
            used.add(c)
            yield c


def packet(items, code, dice, clean=lambda text: text):
    by_question, way_back, out = {}, {}, []
    for path, rec in items:
        by_question.setdefault(rec["question_id"], []).append((path, rec))
    for qid in dice.sample(sorted(by_question), len(by_question)):
        mine, answers = dice.sample(by_question[qid], len(by_question[qid])), []
        for path, rec in mine:
            c = next(code)
            way_back[c] = path
            answers.append({"code": c, "kind": KIND[rec["action"]], "reply": clean(rec["message"])})
        out.append({"question_id": qid, "question": mine[0][1]["question"], "history": mine[0][1]["history"], "answers": answers})
    return out, way_back


def key(ids, given):
    """The right answers for some questions. Which kind a question is, and the two new fields of Part 7, stay out."""
    return [{**{f: q.get(f) for f in FOR_JUDGES if f != "rubric" or q.get(f)}, "readings": [{f: r.get(f) for f in OF_A_READING} for r in q.get("readings") or []],
             "known_wrong_results": [{"what": w.get("what"), "result": w.get("result")} for w in q.get("known_wrong_results") or []]} for q in given if str(q["id"]) in ids]


def third(home, to, back, dice, given):
    """The answers on which the two judges of a rubric question gave different verdicts, with new codes."""
    said = {}
    for m in sorted((home / back).glob("*.json")):
        if m.stem != "second" and not m.stem.startswith("third"):
            verdict = {v["code"]: v["verdict"] for v in load(home / f"{to}/verdicts-{m.stem}.json")}
            for c, path in load(m).items():
                said.setdefault(path, []).append(verdict[c])
    items = [(path, load(home / path)) for path, v in said.items() if len(v) == 2 and v[0] != v[1]]
    print(f"{sum(len(v) == 2 for v in said.values())} answers had two judges, {len(items)} times they differ")
    if items:
        body, way_back = packet(items, codes(dice, set()), dice, bare)
        save(home / f"{to}/packet-third.json", body)
        save(home / f"{back}/third.json", way_back)
        save(home / f"{to}/key-third.json", key({q["question_id"] for q in body}, given))


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--judges", type=int, default=4)
    a.add_argument("--second", type=int, default=150)
    a.add_argument("--set", default="sealed")
    a.add_argument("--round", type=int, default=1)
    a.add_argument("--again", type=int, default=0)
    a.add_argument("--third", action="store_true")
    a = a.parse_args(argv)
    home, dice = PLACES["home"], random.SystemRandom()        # nobody can work the codes out again
    to, back = ("judge-100", "judge-map-100") if a.set == "hundred" else ("judge", "judge-map") if a.round == 1 else ("judge-round-2", "judge-map-round-2")
    if a.round == 4:
        to, back = "judge-4", "judge-map-4"
    if a.third:
        return third(home, to, back, dice, question_file(PLACES[a.set])[1])
    if (home / to).exists() and any((home / to).glob("packet-*.json")):
        raise SystemExit(f"{to}/ already holds packets. New codes would make the verdicts there worthless. Rename the folder first.")
    items = [(p.relative_to(home).as_posix(), load(p)) for p in sorted((home / f"runs-{a.set}").glob("*/*/*.json"))]
    if a.set == "hundred":        # round 4 has its own packets, with the answers mixed in on which two judges of round 3 agreed
        if a.round == 4:
            from tally import anchor_file        # those of this platform, never those of another one
            mine = [(x, load(home / x["path"])) for x in load(anchor_file(home))]
            if strange := [x["path"] for x, rec in mine if (rec["message"] or "") != x["message"] or rec["question_id"] != x["question_id"]]:
                raise SystemExit(f"{len(strange)} anchors belong to other answers than those that lie here, for example {strange[0]}. Are they from another platform?")
            items = [i for i in items if i[1]["setup"] in ROUND_4] + [(x["path"], rec) for x, rec in mine]
        else:
            items = [i for i in items if i[1]["setup"] not in ROUND_4]
    if a.round == 2:
        before = [i for i in items if i[1]["setup"] in ROUND_1]
        items = [i for i in items if i[1]["setup"] in ROUND_2]
        dice.shuffle(before)
        first, seen = [], set()        # one for each question, the rest by chance
        for i in before:
            if i[1]["question_id"] not in seen:
                seen.add(i[1]["question_id"])
                first.append(i)
        rest = [i for i in before if i not in first]
        items += (first + rest)[:a.again]
        a.second = 0
    if not items:
        raise SystemExit("There are no answers yet.")
    code, ids = codes(dice, set()), sorted({r["question_id"] for _, r in items})
    dice.shuffle(ids)
    sets = {str(j + 1): [i for i in items if i[1]["question_id"] in ids[j::a.judges]] for j in range(a.judges)}
    rubric = {str(q["id"]) for q in question_file(PLACES[a.set])[1] if q.get("rubric")} if a.set == "hundred" else set()
    if a.second:
        others = [i for i in items if i[1]["question_id"] not in rubric]
        sets["second"] = dice.sample(others, min(a.second, len(others)))
    twice = sorted(rubric)
    dice.shuffle(twice)
    for n in range(0, len(twice), 5):
        sets[f"rubric-{n // 5 + 1}"] = [i for i in items if i[1]["question_id"] in twice[n:n + 5]]
    for label, mine in sets.items():
        if mine:
            body, way_back = packet(mine, code, dice, bare if a.set == "hundred" else lambda text: text)
            save(home / f"{to}/packet-{label}.json", body)
            save(home / f"{back}/{label}.json", way_back)
            save(home / f"{to}/key-{label}.json", key({q["question_id"] for q in body}, question_file(PLACES[a.set])[1]))
            print(f"packet-{label}: {len(mine)} answers to {len(body)} questions")
    tells = Counter(r["setup"] for _, r in items if TELLS.search(r["message"] or ""))
    print("Replies with a word that could give the setup away:", ", ".join(f"{s} {tells[s]} of {n}" for s, n in sorted(Counter(r["setup"] for _, r in items).items())))
    if mails := [p for p, r in items if MAIL.search(r["message"] or "")]:
        print("Replies with an e-mail address, look at them first:", mails)


if __name__ == "__main__":
    main(sys.argv[1:])
