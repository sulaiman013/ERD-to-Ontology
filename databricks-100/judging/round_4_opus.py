"""The round with one more sentence on Databricks, counted. Only Opus answered it, because the money was short (../RESULTS.md).
The same functions and the same rules as judging/round_4.py, which needs both AIs and Snowflake's first judges.

    python round_4_opus.py          writes ../runner/results-100/round-4/round-4.md
"""
import sys

import compare as c
import round_4
from bare import bare
from common import OPUS, ROUND_4, load, save
from hints import hint
from tally import anchor_file, kappa, table

OUT = c.RUNNER / "results-100/round-4"


def main():
    A3, B3 = c.read("results.csv"), c.read("results-b.csv")
    given, anchors = round_4.judge_a(), {x["path"]: x["verdict"] for x in load(anchor_file(c.RUNNER))}
    codes = {(m.stem, k): p for m in (c.RUNNER / "judge-map-4").glob("*.json") if m.stem.isdigit() for k, p in load(m).items()}
    b = {codes[p.stem.split("-")[0], v["code"]]: v for p in (c.HERE / "verdicts-b-judge-4").glob("*.json") for v in load(p)["verdicts"]}
    seen, kind = ({r["question_id"]: r[k] for r in A3} for k in ("seen", "kind"))
    A4, B4 = [], []
    for path, g in given.items():
        a = load(c.RUNNER / path)
        if a["setup"] in ROUND_4:
            row = {"model": a["model"], "setup": a["setup"], "question_id": a["question_id"], "run": str(a["run"]), "kind": kind[a["question_id"]], "seen": seen[a["question_id"]], "end": a["action"], "steps": len(a["steps"]), "cost_usd": a["cost_usd"], "question": a["question"], "message": a["message"] or "", "path": path}
            A4.append({**row, "verdict": g["final"]["verdict"], "why": g["final"]["why"]})
            B4.append({**row, "verdict": b[path]["verdict"], "why": b[path]["why"]})
    c.OUT = OUT
    OUT.mkdir(exist_ok=True)
    c.write("results.csv", A4)
    c.write("results-b.csv", B4)
    A, B = ([r for r in rows if r["model"] == OPUS] for rows in (A3 + A4, B3 + B4))
    for rows in (A, B):
        for r in rows:
            r["hint"] = r["hint"] == "True" if isinstance(r.get("hint"), str) else hint(bare(r["message"]))
    pairs = [(anchors[p], given[p]["final"]["verdict"]) for p in anchors]
    same = sum((x == "good") == (y == "good") for x, y in pairs)
    part = lambda s, v, R: 100 * sum(r["verdict"] == v for r in R if r["setup"] == s) / sum(r["setup"] == s for r in R)
    out = ["# One more sentence, only Opus", "", "A round of its own. Not part of the table of the twelve.", "", f"- Answers: {len(A4)}. Anchors from the twelve: {same} of {len(pairs)} the same on good or not good, kappa {kappa(pairs):.2f}. {'Equally strict.' if same >= .9 * len(pairs) else '**Not equally strict: the steps below may not be used.**'}", "",
           table(["Setup", "good + right but not complete", "misleading", "good by judge B"], [[s, f"{part(s, 'good', A):.0f} + {part(s, 'fair', A):.0f}", f"{part(s, 'misleading', A):.0f}", f"{part(s, 'good', B):.0f}"] for s in ("star", "star_note", "star_described", "layer", "layer_note", "layer_ontology", "layer_text", "view_from", "view_note", "view_from_extras")])]
    c.STEPS_3, c.BESIDE_3, c.MODELS = round_4.WITH, round_4.FAIR, {OPUS: c.MODELS[OPUS]}
    out += [line.replace("the single steps", "what the sentence adds").replace("beside them", "the steps of the twelve when both sides have it") for line in c.steps(A, B)]
    save(OUT / "round-4.md", "\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
