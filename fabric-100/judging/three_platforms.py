"""The tables of numbers-for-the-post.md for three platforms side by side, from the results of each one. Every range and every "proven" comes from the
functions of compare.py. Writes ../runner/results-100/three-platforms.md. Asks no AI and no platform.

    python judging/three_platforms.py
"""
import csv
import re
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "runner")]
import json

import compare as c
from bare import bare
from common import DEEPSEEK, OPUS, PLACES, TWELVE, question_file
from hints import hint
from tally import ON_FOUR, STEPS_3, table

PILOT = HERE.parent.parent
PLACE = {"Fabric": HERE.parent, "Snowflake": PILOT / "part-7", "Databricks": PILOT / "databricks-100"}
NAME = {"raw": "raw data", "clean": "cleaned data", "star": "star schema", "star_described": "star schema with descriptions", "layer": "my own semantic layer", "raw_ontology": "raw data + ontology", "star_ontology": "star with descriptions + ontology",
        "layer_ontology": "my layer + ontology", "layer_text": "my layer + the pages, pasted in", "view_from": "the platform's own model", "view_from_extras": "the platform's model + its extras", "view_from_ontology": "the platform's model + extras + ontology"}
STEP = {("clean", "raw"): "Cleaning", ("star", "clean"): "Star schema, with its connections", ("star_described", "star"): "Descriptions", ("layer", "star_described"): "My own semantic layer", ("raw_ontology", "raw"): "Ontology on raw data",
        ("star_ontology", "star_described"): "Ontology on the described star", ("layer_ontology", "layer"): "Ontology on my layer", ("view_from_ontology", "view_from_extras"): "Ontology on the platform's model", ("view_from", "star_described"): "The platform's model",
        ("view_from_extras", "view_from"): "Its extras", ("layer_text", "layer"): "The pages pasted in, on my layer", ("layer_ontology", "layer_text"): "Searching instead of pasting"}
AI = {DEEPSEEK: "DeepSeek", OPUS: "Opus"}


def read(folder, name):
    with open(folder / "runner/results-100" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


A, B, C = ({p: read(folder, name) for p, folder in PLACE.items()} for name in ("results.csv", "results-b.csv", "results-c.csv"))
for rows in A.values():
    for r in rows:
        r["hint"] = hint(bare(r["message"]))
for rows in B.values():
    for r in rows:
        r["hint"] = r["hint"] if r["hint"] not in ("", "False") else ""
KEY = {str(q["id"]): q for q in question_file(PLACES["hundred"])[1]}
KIND = {r["question_id"]: r["kind"] for r in A["Fabric"]}
WORDS = re.compile(r"31 December 2024|end of (December )?2024|(data|records?) (ends?|stops?|reach)|not (final|finished|complete)|December 2024|still missing|nothing after|2024 (is|claims)", re.I)        # as in ../../databricks-100/judging/end_of_data.py
END = {q for q, x in KEY.items() if WORDS.search(" ".join(str(x.get(f) or "") for f in ("must_say", "right_answer", "incomplete", "would_mislead")) + json.dumps(x.get("rubric") or ""))}


def share(p, m, s, right=("good",), only=None):
    rows = [r for r in A[p] if only is None or r["question_id"] in only]
    return c.mean(c.shares(rows, m, s, right))


def says(p, m, one, other, only=None):
    keep = lambda rows: [r for r in rows if only is None or r["question_id"] in only]
    a, b = keep(A[p]), keep(B[p])
    word, x, y, parts, miss = c.judged(a, b, m, one, other)
    word2, *_ = c.judged([r for r in a if not r["hint"]], [r for r in b if not r["hint"]], m, one, other)
    if word.startswith("proven") and word2 != word:
        word, miss = "points that way, not proven", ["without the hinting replies: " + word2]
    return word, x, y, miss


def g(v):
    return f"{v[0]:+.1f} ({v[1]:+.0f} to {v[2]:+.0f})"


def saved(p, m, one, other):
    need = .5 if m == DEEPSEEK else .99
    a, b = c.shares(A[p], m, one, ("good",)), c.shares(A[p], m, other, ("good",))
    return [q for q in sorted(a) if a[q] / 100 > need > b[q] / 100 or a[q] / 100 > need and b[q] / 100 < need], [q for q in sorted(a) if b[q] / 100 > need and a[q] / 100 < need]


def main():
    out = ["# Three platforms side by side", "", "Written by `judging/three_platforms.py` from the results of Snowflake, Databricks and Fabric. Judge A, if nothing else is said.", ""]
    add = lambda head, *rest: out.extend([f"## {head}", "", *rest, ""])
    P = ("Fabric", "Snowflake", "Databricks")
    for m in (DEEPSEEK, OPUS):
        add(f"Good + right but not complete / misleading, {AI[m]}", table(["", *P, *(f"{p} misleading" for p in P)], [[NAME[s], *(f"{share(p, m, s):.0f} + {share(p, m, s, ('fair',)):.0f}" for p in P), *(f"{share(p, m, s, ('misleading',)):.0f}" for p in P)] for s in TWELVE]))
    un, kn = ({r["question_id"] for r in A["Fabric"] if r["seen"] == w} for w in ("unseen", "known"))
    add(f"Unseen {len(un)} / known {len(kn)}, Fabric, good", table(["", "DeepSeek unseen", "known", "Opus unseen", "known"], [[NAME[s], *(f"{share('Fabric', m, s, only=o):.0f}" for m in (DEEPSEEK, OPUS) for o in (un, kn))] for s in TWELVE]))
    for m in (DEEPSEEK, OPUS):
        lines = []
        for (one, other), name in STEP.items():
            word, a, b, miss = says("Fabric", m, one, other)
            win, lose = saved("Fabric", m, one, other)
            lines.append([name, g(a["strict"]), g(a["mild"]), f"{b['strict']:+.1f} / {b['mild']:+.1f}", word + (f" ({'; '.join(miss)})" if miss and word != "a draw" else ""), f"{len(win)} / {len(lose)}", *(f"{x[1]['strict'][0]:+.1f}, {x[0]}" for x in (says(p, m, one, other) for p in P[1:]))])
        add(f"What each piece adds, {AI[m]}", table(["Piece", "good", "good or right but not complete", "judge B, strict / mild", "says", "saved / lost", "Snowflake", "Databricks"], lines))
        four = {p: st.mean(c.gap(A[p], (m, x), (m, y), ranged=False)[0] for x, y in ON_FOUR) for p in P}
        out.extend([f"The ontology over four grounds, mean, {AI[m]}: " + ", ".join(f"{p} {v:+.1f}" for p, v in four.items()) + ".", ""])
    for other in P[1:]:
        lines = []
        for s in TWELVE:
            row = [NAME[s]]
            for m in (DEEPSEEK, OPUS):
                for which in (A, B):
                    x, y = c.shares(which["Fabric"], m, s, ("good",)), c.shares(which[other], m, s, ("good",))
                    v = c.spread([x[q] - y[q] for q in sorted(x)])
                    row.append(g(v) if which is A else f"{v[0]:+.1f}")
            lines.append(row)
        add(f"Fabric minus {other}, good", table(["", "DeepSeek, judge A", "DeepSeek, judge B", "Opus, judge A", "Opus, judge B"], lines))
    limit = {q for q, k in KIND.items() if k == "limit"}
    for m in (DEEPSEEK, OPUS):
        add(f"The {len(limit)} questions of the kind limit, good / misleading, {AI[m]}", table(["", *P], [[NAME[s], *(f"{share(p, m, s, only=limit):.0f} / {share(p, m, s, ('misleading',), limit):.0f}" for p in P)] for s in TWELVE]))
    lines = []
    for one, other in (("layer_ontology", "layer"), ("layer_text", "layer"), ("star_ontology", "star_described"), ("raw_ontology", "raw"), ("view_from_ontology", "view_from_extras")):
        for part, only in (("limit", limit), ("all others", set(KIND) - limit)):
            lines.append([STEP.get((one, other)), part, *(f"{g(x[1]['strict'])}, {x[0]}" for x in (says(p, DEEPSEEK, one, other, only) for p in P))])
    add("The ontology on questions of the kind limit and on all others, DeepSeek", table(["Step", "questions", *P], lines))
    kinds = ("number", "word", "connection", "limit")
    add("By kind of question, DeepSeek, good, Fabric (Snowflake, Databricks)", table(["", *(f"{k} {sum(v == k for v in KIND.values())}" for k in kinds)], [[NAME[s], *("{:.0f} ({:.0f}, {:.0f})".format(*(share(p, DEEPSEEK, s, only={q for q, v in KIND.items() if v == k}) for p in P)) for k in kinds)] for s in TWELVE]))
    for m in (DEEPSEEK, OPUS):
        add(f"{len(END)} questions that need the end of the data / the other {100 - len(END)}, good, {AI[m]} (split made after the count of Snowflake, it explains and proves nothing)", table(["", *P], [[NAME[s], *(f"{share(p, m, s, only=END):.0f} / {share(p, m, s, only=set(KEY) - END):.0f}" for p in P)] for s in TWELVE]))
        add(f"The steps on these two groups, {AI[m]}, Fabric", table(["Step", "end of the data", "the others"], [[n, *(f"{c.gap([r for r in A['Fabric'] if (r['question_id'] in END) == w], (m, one), (m, other), ranged=False)[0]:+.1f}" for w in (True, False))] for (one, other), n in STEP.items()]))
    lines = []
    num = lambda r, k: float(r[k] or 0)
    for s in TWELVE:
        row = [NAME[s]]
        for m in (DEEPSEEK, OPUS):
            R = [r for r in A["Fabric"] if r["model"] == m and r["setup"] == s]
            cost = sum(num(r, "cost_usd") for r in R)
            row += [f"{100 * cost / len(R):.2f}", f"{100 * cost / max(1, sum(r['verdict'] == 'good' for r in R)):.2f}", f"{st.mean(num(r, 'steps') for r in R):.1f}", sum(num(r, "steps") >= 8 for r in R), f"{st.mean(num(r, 'failed') for r in R):.2f}", f"{st.median(num(r, 'seconds') for r in R):.0f}"]
        lines.append(row)
    add("Price in cents, steps, time, Fabric", table(["", *(f"{AI[m]}, {x}" for m in (DEEPSEEK, OPUS) for x in ("one answer", "one good answer", "steps", "used all eight", "failed steps", "seconds (median)"))], lines))
    add("Failed steps per answer, DeepSeek", table(["", *P], [[NAME[s], *(f"{st.mean(num(r, 'failed') for r in A[p] if r['model'] == DEEPSEEK and r['setup'] == s):.2f}" for p in P)] for s in TWELVE]))
    lines = []
    for s, _ in ON_FOUR:
        for m in (DEEPSEEK, OPUS):
            row = [NAME[s], AI[m]]
            for p in P:
                R = [r for r in A[p] if r["model"] == m and r["setup"] == s]
                row.append(f"{100 * sum(num(r, 'searches') + num(r, 'opened') > 0 for r in R) / len(R):.0f}%, {st.mean(num(r, 'searches') for r in R):.1f}, {st.mean(num(r, 'opened') for r in R):.1f}")
            lines.append(row)
    add("How the ontology was used: looked into it, searches and opened entries per answer", table(["", "AI", *P], lines))
    on_c = [r for r in C["Fabric"] if r["checkable"] == "yes"]
    add("Three checks, Fabric, DeepSeek / Opus, good", table(["", "A", "B", "C"], [[NAME[s], *(f"{c.mean(c.shares(rows, DEEPSEEK, s, ('good',))):.0f} / {c.mean(c.shares(rows, OPUS, s, ('good',))):.0f}" for rows in (A["Fabric"], B["Fabric"], on_c))] for s in TWELVE]))
    add("Which questions were saved and lost, Fabric", table(["Piece", "AI", "saved", "lost"], [[n, AI[m], *(" ".join(q[1:] for q in part) for part in saved("Fabric", m, one, other))] for (one, other), n in STEP.items() for m in (DEEPSEEK, OPUS)]))
    (HERE.parent / "runner/results-100/three-platforms.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
