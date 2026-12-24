"""Shuffles the answers into packets for judges. A packet does not show the setup, the model, the round or the query.

    python packets.py --judges 3 --second 120

Reads runs-*/ and writes judge/packet-1.json ... and judge-map/1.json ... (the way back from a code to its answer, not for judges).
--second: so many answers, picked by chance, go to one more judge under a new code. That shows how far two judges agree.

What can still give a setup away, and what is done about it:
- names of columns: brackets, table names, underscores and capitals are taken off, for everybody alike
- dates and long decimals: written the same way for everybody
- an error message: the judge reads only that the query failed
- the words of the reply: they stay as they are. The program counts how many replies name a tool, and that number belongs in the results
"""
import argparse
import json
import pathlib
import random
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
SHOWN = 40
TELLS = re.compile(r"\b(DAX|SQL|DuckDB|Power BI|measures?|metrics?|dimensions?|semantic|layer|model|join(?:ed|s)?|quer(?:y|ies)|columns?|tables?)\b", re.I)


def name(column):
    inside = re.search(r"\[@?([^\[\]]+)\]?\]$", column)
    return " ".join(re.sub(r"[_\s]+", " ", inside.group(1) if inside else column).split()).casefold()


def value(v):
    if isinstance(v, float):
        return int(v) if v == int(v) and abs(v) < 2 ** 53 else float(f"{v:.8g}")
    if isinstance(v, str):
        return re.sub(r"^(\d{4}-\d\d-\d\d)T00:00:00(\.0+)?$", r"\1", v)
    return v


def result(rec):
    """What came back, as the person sees it. None when the AI sent nothing to run."""
    if rec.get("refused"):
        no = rec["refused"]
        return {"no_result": f"The system said no: {no['reason']}{' ' + no['instead'] if no.get('instead') else ''}"}
    if rec.get("error"):
        return {"no_result": "The query failed. Nothing came back."}
    if rec.get("rows") is None:
        return None
    rows = [[value(v) for v in r] for r in rec["rows"]]
    out = {"columns": [name(c) for c in rec["columns"]], "row_count": rec["row_count"], "rows": rows[:SHOWN]}
    if rec["row_count"] > len(rows):
        out["note"] = f"more than {rec['row_count'] - 1:,} rows. Only the first {len(rows)} were kept"
    elif len(rows) > SHOWN:
        out["over_all_rows"] = []
        for i, c in enumerate(out["columns"]):
            cells = [r[i] for r in rows if r[i] is not None]
            numbers = [x for x in cells if isinstance(x, (int, float)) and not isinstance(x, bool)]
            line = {"column": c, "filled": len(cells), "different": len(set(map(str, cells)))}
            if numbers and len(numbers) == len(cells):
                line.update(smallest=min(numbers), largest=max(numbers), sum=value(float(sum(numbers))))
            out["over_all_rows"].append(line)
    return out


KIND = {"ask": "asks back", "cannot": "says it cannot", "error": "no reply in a usable form"}


def answers(home):
    """Every saved answer of the sealed set, with the path it came from."""
    for p in sorted(pathlib.Path(home).glob("runs-*/*/*/*.json")):
        yield p.relative_to(home).as_posix(), json.loads(p.read_text(encoding="utf-8"))


def packet(items, codes, dice):
    """items: [path, record]. Gives back the packet and its map. Every question keeps its answers together, in a shuffled order."""
    by_question, way_back = {}, {}
    for item in items:
        by_question.setdefault(item[1]["question_id"], []).append(item)
    out = []
    for qid in dice.sample(sorted(by_question), len(by_question)):
        mine = by_question[qid]
        dice.shuffle(mine)
        results, replies = {}, []
        for path, rec in mine:
            code, came = next(codes), result(rec)
            way_back[code] = path
            entry = {"code": code, "reply": rec.get("message") if rec["action"] != "error" else None, "kind": KIND.get(rec["action"], "answers")}
            if came is not None:
                entry["result"] = results.setdefault(json.dumps(came, ensure_ascii=False), f"r{len(results) + 1}")
            replies.append(entry)
        out.append({"question_id": qid, "question": mine[0][1]["question"], "results": {r: json.loads(text) for text, r in results.items()}, "answers": replies})
    return out, way_back


def code_maker(dice):
    letters, used = "abcdefghjkmnpqrstuvwxyz23456789", set()
    while True:
        c = "".join(dice.choices(letters, k=5))
        if c not in used:
            used.add(c)
            yield c


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--judges", type=int, default=3)
    a.add_argument("--second", type=int, default=120)
    a.add_argument("--home", default=str(HERE))
    a = a.parse_args(argv)
    home, dice = pathlib.Path(a.home), random.Random()        # no fixed seed: nobody can work the codes out again
    if (home / "judge").exists() and any((home / "judge").glob("*.json")):
        raise SystemExit("judge/ already holds packets. New codes would make the verdicts there worthless. Rename the folder first.")
    items = list(answers(home))
    if not items:
        raise SystemExit("There are no saved answers in runs-*/ yet.")
    codes, questions = code_maker(dice), sorted({r["question_id"] for _, r in items})
    dice.shuffle(questions)
    sets = {str(j + 1): [i for i in items if i[1]["question_id"] in questions[j::a.judges]] for j in range(a.judges)}
    if a.second:
        sets["second"] = dice.sample(items, min(a.second, len(items)))
    for folder in ("judge", "judge-map"):
        (home / folder).mkdir(exist_ok=True)
    for label, mine in sets.items():
        if mine:
            body, way_back = packet(mine, codes, dice)
            (home / "judge" / f"packet-{label}.json").write_text(json.dumps(body, ensure_ascii=False, indent=1), encoding="utf-8")
            (home / "judge-map" / f"{label}.json").write_text(json.dumps(way_back, indent=1), encoding="utf-8")
            print(f"packet-{label}: {len(mine)} answers to {len(body)} questions, {sum(len(q['results']) for q in body)} different results")
    named = Counter((r["setup"], bool(TELLS.search(r.get("message") or ""))) for _, r in items)
    print("Replies that name a tool or say something like 'measure' or 'table':", ", ".join(f"{s} {named[s, True]} of {named[s, True] + named[s, False]}" for s in sorted({s for s, _ in named})))


if __name__ == "__main__":
    main()
