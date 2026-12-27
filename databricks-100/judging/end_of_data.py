"""After the fact, 2026-12-27, when round 3 had been counted: how much of every step hangs on one fact, where the data ends (31 December 2024)?

Round 3 showed that the described star, the extras of the view, the ontology and the pasted pages tell this day, and that the layer, the plain view and
the tables without descriptions do not. So the questions are split in two: those whose answer key speaks of the end of the data, and the others.
The split is made by a word search in the key. It was made after the results were seen, so it explains, and it proves nothing.

    python end_of_data.py          writes ../runner/results-100/end-of-the-data.md
"""
import json
import re
import sys

import compare as c
from common import DEEPSEEK, OPUS, PLACES, TWELVE, question_file, save
from tally import MODELS, STEPS_3, table

WORDS = re.compile(r"31 December 2024|end of (December )?2024|(data|records?) (ends?|stops?|reach)|not (final|finished|complete)|December 2024|still missing|nothing after|2024 (is|claims)", re.I)
FIELDS = ("must_say", "right_answer", "incomplete", "would_mislead")


def main():
    key = {str(q["id"]): q for q in question_file(PLACES["hundred"])[1]}
    need = {q for q, x in key.items() if WORDS.search(" ".join(str(x.get(f) or "") for f in FIELDS) + json.dumps(x.get("rubric") or ""))}
    A = c.read("results.csv")
    parts = {f"{len(need)} questions that need the end of the data": [r for r in A if r["question_id"] in need], f"the other {len(key) - len(need)}": [r for r in A if r["question_id"] not in need]}
    out = ["# How much hangs on one fact: where the data ends", "", "Written by `judging/end_of_data.py`. **Made after round 3 was counted.** It explains, it proves nothing.", "", f"{len(need)} of the 100 answer keys speak of the end of the data, 31 December 2024 (word search in the key).", ""]
    for m in (DEEPSEEK, OPUS):
        out += [f"## {MODELS[m]}, good answers, strict", "", table(["Setup", *parts], [[s, *(f"{c.mean(c.shares(x, m, s, c.STRICT)):.0f}%" for x in parts.values())] for s in TWELVE])]
        out += [table(["Step", *(f"{p}: strict (range), mild" for p in parts)], [[f"{a} against {b}", *(f"{g[0]:+.1f} ({g[1]:+.0f} to {g[2]:+.0f}), {h[0]:+.1f}" for x in parts.values() for g, h in [(c.gap(x, (m, a), (m, b)), c.gap(x, (m, a), (m, b), c.MILD, False))])] for a, b in (*STEPS_3, ("layer_text", "layer"))])]
    save(c.OUT / "end-of-the-data.md", "\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
