"""The round with one more sentence on Databricks, both AIs on one page. The same functions and the same rules as judging/round_4.py.

Opus was judged and published first, on 2026-12-27 at 21:40. Its verdicts are read from round-4/opus-results.csv and opus-results-b.csv and are not judged again.
DeepSeek answered after a top-up, from 23:17 on. Its 900 answers have packets, anchors and judges of their own (judge-4), the older ones are in judge-4-opus.

    python round_4_both.py          writes ../runner/results-100/round-4/round-4.md
"""
import shutil
import sys

import compare as c
import program_c
import round_4
from bare import bare
from common import DEEPSEEK, OPUS, PLACES, ROUND_4, load, question_file, save
from hints import hint
from tally import MODELS, anchor_file, kappa, table

OUT = c.RUNNER / "results-100/round-4"


def main():
    for name in ("results.csv", "results-b.csv"):        # what was published, kept as it is
        if not (OUT / f"opus-{name}").exists():
            shutil.copy2(OUT / name, OUT / f"opus-{name}")
    A3, B3 = c.read("results.csv"), c.read("results-b.csv")
    given, anchors = round_4.judge_a(), {x["path"]: x["verdict"] for x in load(anchor_file(c.RUNNER))}
    codes = {(m.stem, k): p for m in (c.RUNNER / "judge-map-4").glob("*.json") if m.stem.isdigit() for k, p in load(m).items()}
    b = {codes[p.stem.split("-")[0], v["code"]]: v for p in (c.HERE / "verdicts-b-judge-4").glob("*.json") for v in load(p)["verdicts"]}
    seen, kind = ({r["question_id"]: r[k] for r in A3} for k in ("seen", "kind"))
    A4, B4 = [], []
    for path, g in given.items():
        a = load(c.RUNNER / path)
        if a["setup"] in ROUND_4:
            assert a["model"] == DEEPSEEK, path
            row = {"model": a["model"], "setup": a["setup"], "question_id": a["question_id"], "run": str(a["run"]), "kind": kind[a["question_id"]], "seen": seen[a["question_id"]], "end": a["action"], "steps": len(a["steps"]), "cost_usd": a["cost_usd"], "question": a["question"], "message": a["message"] or "", "path": path}
            A4.append({**row, "verdict": g["final"]["verdict"], "why": g["final"]["why"]})
            B4.append({**row, "verdict": b[path]["verdict"], "why": b[path]["why"]})
    if len(A4) != 900 or len(B4) != 900:
        raise SystemExit(f"judge A has {len(A4)} and judge B {len(B4)} of 900 answers")
    c.OUT = OUT
    A4, B4 = c.read("opus-results.csv") + A4, c.read("opus-results-b.csv") + B4
    c.write("results.csv", A4)
    c.write("results-b.csv", B4)
    about = {str(q["id"]): q for q in question_file(PLACES["hundred"])[1]}
    can = {q for q in about if program_c.checkable(about[q])[0]}
    C4 = [{**{k: r[k] for k in ("model", "setup", "question_id", "run")}, "verdict": "good" if program_c.check(about[r["question_id"]], r["end"], bare(r["message"]))["says"] == "right" else ""} for r in A4 if r["question_id"] in can]
    c.write("results-c.csv", C4)
    A, B = A3 + A4, B3 + B4
    for rows in (A, B):
        for r in rows:
            r["hint"] = r["hint"] == "True" if isinstance(r.get("hint"), str) else hint(bare(r["message"]))
    pairs = [(anchors[p], given[p]["final"]["verdict"]) for p in anchors]
    same = sum((x == "good") == (y == "good") for x, y in pairs)
    second = [(g["main"]["verdict"], g["second"]["verdict"]) for g in given.values() if "second" in g]
    f = lambda R, m, s: [r["verdict"] for r in R if r["model"] == m and r["setup"] == s]
    share = lambda x, v: 100 * x.count(v) / len(x)
    out = ["# One more sentence, both AIs", "", "A round of its own. Not part of the table of the twelve. Opus was judged at 21:40, DeepSeek after a top-up later the same night, by other fresh judges.", "",
           f"- DeepSeek: 900 answers. Anchors from the twelve: {same} of {len(pairs)} the same on good or not good, kappa {kappa(pairs):.2f}. {'Equally strict.' if same >= .9 * len(pairs) else '**Not equally strict: the steps below may not be used.**'} Second judge: {sum(x == y for x, y in second)} of {len(second)} the same verdict.",
           "- Opus: 300 answers, 93 of 94 anchors the same. Unchanged.", "",
           table(["Setup", "DeepSeek good + right but not complete", "misleading", "good by judge B", "Opus good + right but not complete", "misleading", "good by judge B"],
                 [[s, *(v for m in (DEEPSEEK, OPUS) for v in (f"{share(f(A, m, s), 'good'):.0f} + {share(f(A, m, s), 'fair'):.0f}", f"{share(f(A, m, s), 'misleading'):.0f}", f"{share(f(B, m, s), 'good'):.0f}"))] for s in ("star", "star_note", "star_described", "layer", "layer_note", "layer_ontology", "layer_text", "view_from", "view_note", "view_from_extras")])]
    c.STEPS_3, c.BESIDE_3 = round_4.WITH, round_4.FAIR
    out += [line.replace("the single steps", "what the sentence adds").replace("beside them", "the steps of the twelve when both sides have it") for line in c.steps(A, B)]
    save(OUT / "round-4.md", "\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
