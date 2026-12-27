"""Round 4, counted: does the one sentence on the end of the data change star, layer and view? Never mixed into the table of round 3.

    python round_4.py          after the judges of judge-4 and "python judge_b.py --all 1 --folder judge-4". Writes ../runner/results-100/round-4/

Judge A of round 4 are other people than in round 3. So the anchors, answers of round 3 that were mixed in without a word, show whether they are equally strict.
Below 90 percent on good or not good, no step between the two rounds is counted.
"""
import json
import sys

import compare as c
import program_c
from bare import bare
from common import DEEPSEEK, OPUS, PLACES, ROUND_4, load, question_file, save
from end_of_data import FIELDS, WORDS
from hints import hint
from tally import MODELS, VERDICTS, anchor_file, kappa, table

HOME, OUT = c.RUNNER, c.RUNNER / "results-100/round-4"
WITH = (("star_note", "star"), ("layer_note", "layer"), ("view_note", "view_from"))        # what the sentence alone adds
FAIR = (("star_note", "clean"), ("star_described", "star_note"), ("layer_note", "star_described"), ("layer_note", "star_note"), ("view_note", "star_described"), ("view_note", "layer_note"), ("layer_ontology", "layer_note"), ("layer_text", "layer_note"), ("view_from_extras", "view_note"))        # the steps of round 3 when both sides have it


def judge_a(folder="judge-4-clean"):
    """Path -> verdict and reason. Two judges on the rubric questions, a third where they differ. The isolated judge is the main count (../TEST-DESIGN.md)."""
    given, third = {}, {}
    if folder == "judge-4-clean":
        third = {load(HOME / f"{folder}/third-map.json")[x["code"]]: x for x in load(HOME / f"{folder}/verdicts-third.json")}
    for m in sorted((HOME / "judge-map-4").glob("*.json")):
        if m.stem == "third":
            continue
        v = {x["code"]: x for x in load(HOME / f"{folder}/verdicts-{m.stem}.json")}
        way = load(m)
        if set(v) != set(way) or any(x["verdict"] not in VERDICTS for x in v.values()):
            raise SystemExit(f"verdicts-{m.stem}.json is not complete")
        for code, path in way.items():
            given.setdefault(path, {})["main" if m.stem.isdigit() else m.stem.split("-")[0]] = v[code]
    if folder == "judge-4":        # nobody asked a third one here: the stricter of the two counts
        third = {p: max(g["main"], g["rubric"], key=lambda x: VERDICTS.index(x["verdict"])) for p, g in given.items() if "rubric" in g}
    for path, g in given.items():
        if path in third:
            g["third"] = third[path]
        if "rubric" in g and g["rubric"]["verdict"] != g["main"]["verdict"]:
            if "third" not in g:
                raise SystemExit("python packets.py --set hundred --round 4 --third")
            g["final"] = g["third"]
        else:
            g["final"] = g["main"]
    return given


def main():
    about = {str(q["id"]): q for q in question_file(PLACES["hundred"])[1]}
    A3, B3 = c.read("results.csv"), c.read("results-b.csv")
    given, anchors = judge_a(), {x["path"]: x["verdict"] for x in load(anchor_file(HOME))}
    b, codes = {}, {(m.stem, k): p for m in (HOME / "judge-map-4").glob("*.json") if m.stem.isdigit() for k, p in load(m).items()}
    for p in (c.HERE / "verdicts-b-judge-4").glob("*.json"):
        for v in load(p)["verdicts"]:
            b[codes[p.stem.split("-")[0], v["code"]]] = v
    seen = {r["question_id"]: r["seen"] for r in A3}
    A4, B4 = [], []
    for path, g in given.items():
        a = load(HOME / path)
        if a["setup"] in ROUND_4:
            row = {"model": a["model"], "setup": a["setup"], "question_id": a["question_id"], "run": str(a["run"]), "kind": about[a["question_id"]]["kind"], "seen": seen[a["question_id"]], "end": a["action"], "steps": len(a["steps"]), "cost_usd": a["cost_usd"], "question": a["question"], "message": a["message"] or "", "path": path}
            A4.append({**row, "verdict": g["final"]["verdict"], "why": g["final"]["why"]})
            B4.append({**row, "verdict": b[path]["verdict"], "why": b[path]["why"]})
    c.OUT = OUT
    OUT.mkdir(exist_ok=True)
    c.write("results.csv", A4)
    c.write("results-b.csv", B4)
    can, C4 = {q for q in about if program_c.checkable(about[q])[0]}, []
    for r in A4:
        got = program_c.check(about[r["question_id"]], r["end"], bare(r["message"])) if r["question_id"] in can else {"says": "", "why": "not checkable"}
        C4.append({k: r[k] for k in ("model", "setup", "question_id", "run", "kind", "seen")} | {"checkable": "yes" if r["question_id"] in can else "no", "verdict": "good" if got["says"] == "right" else "", "why": got["why"]})
    c.write("results-c.csv", C4)
    need = {q for q, x in about.items() if WORDS.search(" ".join(str(x.get(f) or "") for f in FIELDS) + json.dumps(x.get("rubric") or ""))}        # the same split as in end_of_data.py
    A, B = A3 + A4, B3 + B4
    for rows in (A, B):
        for r in rows:
            r["hint"] = r["hint"] == "True" if isinstance(r.get("hint"), str) else hint(bare(r["message"]))
    pairs = [(anchors[p], given[p]["final"]["verdict"]) for p in anchors]
    same = sum((x == "good") == (y == "good") for x, y in pairs)
    first = judge_a("judge-4")
    both = [(first[p]["final"]["verdict"] == "good", g["final"]["verdict"] == "good") for p, g in given.items() if p not in anchors]
    second = [(g["main"]["verdict"], g["second"]["verdict"]) for g in given.values() if "second" in g]
    out = ["# Round 4: one more sentence", "", "Added after the results of round 3 were seen. Not part of its table.", "",
           f"- Answers: {len(A4)}. Anchors of round 3: {same} of {len(pairs)} the same on good or not good, kappa {kappa(pairs):.2f}. {'Equally strict.' if same >= .9 * len(pairs) else '**Not equally strict: the steps below may not be used.**'}",
           f"- Second judge: {sum(x == y for x, y in second)} of {len(second)} the same verdict.",
           f"- The ten first judges, who had read what the round hoped to show, against the isolated one: the same on good or not good for {sum(x == y for x, y in both)} of {len(both)}. Good by them {sum(x for x, _ in both)}, by the isolated judge {sum(y for _, y in both)}.", "",
           table(["Setup", "DeepSeek good + right but not complete", "misleading", "Opus good + right but not complete", "misleading"], [[s, *(v for m in (DEEPSEEK, OPUS) for x in [[r["verdict"] for r in A if r["model"] == m and r["setup"] == s]] for v in (f"{100 * x.count('good') / len(x):.0f} + {100 * x.count('fair') / len(x):.0f}", f"{100 * x.count('misleading') / len(x):.0f}"))] for s in ("clean", "star", "star_note", "star_described", "layer", "layer_note", "layer_ontology", "layer_text", "view_from", "view_note", "view_from_extras")])]
    out += [f"Good answers on the {len(need)} questions that need the end of the data, and on the other {100 - len(need)}. This split was made after round 3 was counted.", "",
            table(["Setup", "DeepSeek, the 29", "the 71", "Opus, the 29", "the 71"], [[s, *(f"{c.mean(c.shares([r for r in A if (r['question_id'] in need) == part], m, s, c.STRICT)):.0f}" for m in (DEEPSEEK, OPUS) for part in (True, False))] for s in ("star", "star_note", "star_described", "layer", "layer_note", "layer_text", "view_from", "view_note", "view_from_extras")])]
    c.STEPS_3, c.BESIDE_3 = WITH, FAIR
    out += [line.replace("the single steps", "what the sentence adds").replace("beside them", "the steps of round 3 when both sides have it") for line in c.steps(A, B)]
    save(OUT / "round-4.md", "\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
