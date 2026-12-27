"""The anchors: 92 answers from Snowflake, one for a question, with a verdict on which two judges agreed. Judge A gets them without a word
and they show whether the judges here are as strict (../../FOUR-PLATFORMS.md).

    python anchors.py --mix        after packets.py. Makes judge-100-a/, the packets of judge A: those of judge-100/ with the anchors in them
    python ../judging/judge_clean.py --folder judge-100-a        judge A, isolated: nothing but brief, key and replies
    python anchors.py --carry      brings the verdicts to where tally.py looks for them, without the anchors
    python anchors.py --count      are the judges as strict as on Snowflake?

Judge B and compare.py read judge-100/, where no anchor ever stands. So it does not matter who judges first.
"""
import argparse
import random
import sys

from common import OURS, PILOT, PLACES, load, module, save
from packets import KIND, codes

ENOUGH = 90        # percent the same on "good or not good", from FOUR-PLATFORMS.md


def numbered(home):
    return [p for p in sorted((home / "judge-100").glob("packet-*.json")) if p.stem[7:].isdigit()]


def mix(source):
    home, dice, bare = PLACES["home"], random.SystemRandom(), module("bare", OURS / "judging/bare.py").bare
    packets = {p: load(p) for p in numbered(home)}
    if not packets:
        raise SystemExit("There are no packets yet: python packets.py --set hundred")
    if any((home / "judge-map-anchors").glob("*.json")):
        raise SystemExit("The packets of judge A are already there. New codes would make verdicts worthless.")
    used = {a["code"] for p in (home / "judge-100").glob("packet-*.json") for q in load(p) for a in q["answers"]}
    code, maps, left = codes(dice, used), {}, 0
    for anchor in load(source):
        place = next(((p, q) for p, body in packets.items() for q in body if q["question_id"] == anchor["question_id"]), None)
        if place is None:
            left += 1
            continue
        path, question = place
        c = next(code)
        question["answers"].append({"code": c, "kind": KIND[anchor["end"]], "reply": bare(anchor["message"])})
        dice.shuffle(question["answers"])
        maps.setdefault(path.stem[7:], {})[c] = {"verdict": anchor["verdict"], "path": anchor["path"], "question_id": anchor["question_id"]}
    for path in (home / "judge-100").glob("*.json"):        # the keys and the packets of the second judges as they are
        if path.stem.startswith(("key-", "packet-")) and path.stem != "packet-third":
            save(home / "judge-100-a" / path.name, packets.get(path) or load(path))
    for path in (home / "judge-map-100").glob("*.json"):
        save(home / "judge-map-100-a" / path.name, load(path))
    for label, found in maps.items():
        save(home / f"judge-map-anchors/{label}.json", found)
    print(f"{sum(map(len, maps.values()))} anchors in {len(maps)} packets, {left} without a question here")


def carry():
    home = PLACES["home"]
    extra = {c for p in (home / "judge-map-anchors").glob("*.json") for c in load(p)}
    given = home / "judge-100-a-clean"
    if not (given / "verdicts-third.json").exists():
        raise SystemExit("Judge A is not through yet.")
    for path in given.glob("verdicts-*.json"):
        save(home / "judge-100" / path.name, [v for v in load(path) if v["code"] not in extra])
    way, by = load(given / "third-map.json"), {}
    for code, path in way.items():        # the third judge, who decides where two differ, in the shape that tally.py expects
        by.setdefault(load(home / path)["question_id"], []).append({"code": code})
    save(home / "judge-100/packet-third.json", [{"question_id": q, "answers": a} for q, a in by.items()])
    save(home / "judge-map-100/third.json", way)
    print(f"{len(list(given.glob('verdicts-*.json')))} files of verdicts, {len(way)} times a third judge decided")


def count():
    home, pairs, other = PLACES["home"], [], []
    for path in sorted((home / "judge-map-anchors").glob("*.json")):
        said = {v["code"]: v for v in load(home / f"judge-100-a-clean/verdicts-{path.stem}.json")}
        for c, anchor in load(path).items():
            pairs.append((anchor["verdict"], said[c]["verdict"]))
            if (anchor["verdict"] == "good") != (said[c]["verdict"] == "good"):
                other.append(f"- {anchor['question_id']} `{anchor['path']}`: {anchor['verdict']} on Snowflake, {said[c]['verdict']} here. {said[c]['why']}")
    if not pairs:
        raise SystemExit("There are no anchors in the packets.")
    share = 100 * sum((a == "good") == (b == "good") for a, b in pairs) / len(pairs)
    kinder = sum(a != "good" and b == "good" for a, b in pairs), sum(a == "good" and b != "good" for a, b in pairs)
    text = [f"# Are the judges here as strict as on Snowflake?", "", f"{len(pairs)} anchors. The same on good or not good: {share:.1f} percent. The same verdict: {100 * sum(a == b for a, b in pairs) / len(pairs):.1f} percent.",
            f"Good only here: {kinder[0]}. Good only on Snowflake: {kinder[1]}.", "",
            f"**{'The same setup may be compared on both platforms.' if share >= ENOUGH else 'The same setup may NOT be compared on the two platforms, only the steps inside each one.'}** The limit is {ENOUGH} percent.", "", *other, ""]
    save(home / "results-100/anchors.md", "\n".join(text))
    print("\n".join(text))


def main(argv=None):
    a = argparse.ArgumentParser()
    for flag in ("mix", "carry", "count"):
        a.add_argument("--" + flag, action="store_true")
    a = a.parse_args(argv)
    if a.mix + a.carry + a.count != 1:
        raise SystemExit("Say --mix, --carry or --count.")
    mix(PILOT / "anchors/anchors.json") if a.mix else carry() if a.carry else count()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
