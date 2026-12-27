"""The three checks side by side: judge A (Opus 5.6), judge B (DeepSeek V4.1 Flash), program C (no AI). After ../runner/tally.py --set hundred.

    python compare.py

Writes into ../runner/results-100/: results-b.csv, results-c.csv, three-checks.md, and a-and-b-differ.csv with both reasons.
The rules stand in ../TEST-DESIGN.md and were fixed before the first verdict of round 3.
"""
import csv
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "runner"
sys.path[:0] = [str(HERE), str(RUNNER)]
import program_c
from bare import bare
from hints import hint
from common import DEEPSEEK, OPUS, PLACES, TWELVE, load, question_file, save
from tally import BESIDE_3, DRAW, MODELS, OTHERS, ON_FOUR, STEPS_3, kappa, table

OUT = RUNNER / "results-100"
STRICT, MILD = ("good",), ("good", "fair")
DRAWS = 10_000


def read(name):
    with open(OUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def shares(rows, model, setup, right):
    """Question -> share of right answers in percent."""
    out = {}
    for r in rows:
        if r["model"] == model and r["setup"] == setup:
            out.setdefault(r["question_id"], []).append(r["verdict"] in right)
    return {q: 100 * sum(v) / len(v) for q, v in out.items()}


def mean(d):
    return sum(d.values()) / len(d) if d else float("nan")


def gap(rows, one, other, right=STRICT, ranged=True):
    """(points, low, high) of one (model, setup) against another, question by question. The questions are drawn again 10,000 times."""
    a, b = shares(rows, *one, right), shares(rows, *other, right)
    each = [a[q] - b[q] for q in sorted(a) if q in b]
    return spread(each, ranged)


def spread(each, ranged=True):
    points = sum(each) / len(each)
    if not ranged:
        return points, None, None
    dice = random.Random(7)
    drawn = sorted(sum(dice.choices(each, k=len(each))) / len(each) for _ in range(DRAWS))
    return points, drawn[int(DRAWS * .025)], drawn[int(DRAWS * .975) - 1]


def sign(x):
    return (x > 0) - (x < 0)


def judged(A, B, model, one, other):
    """The one definition of 'proven'. Gives the word, and what each condition says."""
    a = {w: gap(A, (model, one), (model, other), r) for w, r in (("strict", STRICT), ("mild", MILD))}
    b = {w: gap(B, (model, one), (model, other), r, False)[0] for w, r in (("strict", STRICT), ("mild", MILD))}
    parts = {(p, w): gap([r for r in A if r["seen"] == p], (model, one), (model, other), rt, False)[0] for p in ("known", "unseen") for w, rt in (("strict", STRICT), ("mild", MILD))}
    way = sign(a["strict"][0])
    free = all(low > 0 or high < 0 for _, low, high in a.values())
    miss = [text for ok, text in ((all(abs(a[w][0]) > DRAW for w in a), "five points or less in one count"), (free and sign(a["mild"][0]) == way, "range of judge A holds zero"),
                                  (all(sign(v) == way for v in b.values()), "judge B another direction"), (all(sign(v) == way for v in parts.values()), "known and unseen differ")) if not ok]
    word = "a draw" if abs(a["strict"][0]) <= DRAW else ("proven, better" if way > 0 else "proven, worse") if not miss else "points that way, not proven"
    return word, a, b, parts, miss


def steps(A, B):
    """Every step twice: with all replies, and without those that hold a word which hints at the setup."""
    out, A2, B2 = [], [r for r in A if not r["hint"]], [r for r in B if not r["hint"]]
    for m in MODELS:
        for title, pairs in (("the single steps", STEPS_3), ("beside them", BESIDE_3)):
            lines = []
            for one, other in pairs:
                word, a, b, parts, miss = judged(A, B, m, one, other)
                word2, a2, _, _, miss2 = judged(A2, B2, m, one, other)
                if word.startswith("proven") and word2 != word:
                    word, miss = "points that way, not proven", [f"without the hinting replies: {'; '.join(miss2) or word2}"]
                turned = sign(a2["strict"][0]) != sign(a["strict"][0]) or word2 != word
                show = lambda g: f"{g[0]:+.1f} ({g[1]:+.0f} to {g[2]:+.0f})"
                lines.append([f"{one} against {other}", show(a["strict"]), show(a["mild"]), f"{b['strict']:+.1f} / {b['mild']:+.1f}", f"{parts['known', 'strict']:+.1f} / {parts['known', 'mild']:+.1f}", f"{parts['unseen', 'strict']:+.1f} / {parts['unseen', 'mild']:+.1f}", word, "; ".join(miss), f"{a2['strict'][0]:+.1f} / {a2['mild'][0]:+.1f}" + (f", {word2}" if turned else "")])
            out += [f"## {MODELS[m]}: {title}", "", table(["Step", "judge A strict (range)", "judge A mild (range)", "judge B strict / mild", "known", "unseen", "says", "what is missing for proven", "without hinting replies, strict / mild"], lines)]
    return out


def two_ais(A, B, C, only=None, title=""):
    """Opus minus DeepSeek in every setup and over all twelve, by all three checks."""
    keep = lambda rows: [r for r in rows if only is None or r["question_id"] in only]
    A, B, C = keep(A), keep(B), keep(C)
    checks = [("A strict", A, STRICT), ("A mild", A, MILD), ("B strict", B, STRICT), ("B mild", B, MILD), ("C confirmed", C, STRICT)]
    lines, against, total = [], [], {}
    for name, rows, right in checks:
        each = {}
        for s in TWELVE:
            a, b = shares(rows, OPUS, s, right), shares(rows, DEEPSEEK, s, right)
            for q in a:
                if q in b:
                    each.setdefault(q, []).append(a[q] - b[q])
        total[name] = spread([sum(v) / len(v) for v in each.values()])
    for s in TWELVE:
        d = {name: (mean(shares(rows, DEEPSEEK, s, right)), mean(shares(rows, OPUS, s, right))) for name, rows, right in checks}
        far = {n: y - x for n, (x, y) in d.items()}
        if any(far[x] > DRAW and far[y] < -DRAW for x in far for y in far):
            against.append(s)
        lines.append([s, *(f"{x:.0f}% / {y:.0f}% ({y - x:+.1f})" for x, y in d.values())])
    lines.append(["**all twelve**", *(f"{g[0]:+.1f} ({g[1]:+.0f} to {g[2]:+.0f})" for g in total.values())])
    same = len({sign(g[0]) for g in total.values()}) == 1
    n = len({r["question_id"] for r in A})
    return [f"## DeepSeek against Opus{title}, {n} questions", "", "DeepSeek / Opus, and in brackets Opus minus DeepSeek in points.", "", table(["Setup", *(c[0] for c in checks)], lines),
            f"- Over all twelve setups the checks point {'the same way' if same else 'in different ways'}.", f"- Setups where two checks contradict each other by more than five points each: {', '.join(against) or 'none'}.",
            f"- **So sentences about the two AIs are {'allowed' if same and not against else 'NOT allowed'}.**", ""]


def second_bet(A, B, C):
    best = max(TWELVE, key=lambda s: mean(shares(A, DEEPSEEK, s, STRICT)))
    lines = []
    for s, why in ((best, "the best of DeepSeek in round 3"), ("layer_text", "the best of rounds 1 and 2"), ("layer_ontology", "the best with an ontology in rounds 1 and 2")):
        g = {n: gap(rows, (DEEPSEEK, s), (OPUS, "raw"), right) for n, rows, right in (("A strict", A, STRICT), ("A mild", A, MILD), ("B strict", B, STRICT), ("B mild", B, MILD), ("C confirmed", C, STRICT))}
        lines.append([s, why, f"{mean(shares(A, DEEPSEEK, s, STRICT)):.1f}% / {mean(shares(A, OPUS, 'raw', STRICT)):.1f}%", *(f"{v[0]:+.1f} ({v[1]:+.0f} to {v[2]:+.0f})" for v in g.values()), "a draw" if abs(g["A strict"][0]) <= DRAW else "the cheap AI" if g["A strict"][0] > 0 else "the expensive AI"])
    return ["## The second bet: cheap AI with data work against the expensive AI on raw data", "", table(["DeepSeek with", "", "good, DeepSeek / Opus on raw", "A strict", "A mild", "B strict", "B mild", "C confirmed", "ahead (A strict)"], lines)]


def kindness(A, B):
    by_b, lines = {(r["model"], r["setup"], r["question_id"], r["run"]): r["verdict"] for r in B}, []
    for m in MODELS:
        mine = [(r["verdict"], by_b[r["model"], r["setup"], r["question_id"], r["run"]]) for r in A if r["model"] == m]
        share = lambda i, right: 100 * sum(p[i] in right for p in mine) / len(mine)
        good = [(x == "good", y == "good") for x, y in mine]
        lines.append([MODELS[m], len(mine), f"{share(0, STRICT):.1f}%", f"{share(1, STRICT):.1f}%", f"**{share(0, STRICT) - share(1, STRICT):+.1f}**", f"{share(0, MILD) - share(1, MILD):+.1f}", f"{100 * sum(x == y for x, y in good) / len(good):.1f}%", f"{kappa([tuple('good' if v else 'fair' for v in p) for p in good]):.2f}"])
    return ["## Is a judge kind to its own kind?", "", table(["Answers of", "answers", "good by A (Opus)", "good by B (DeepSeek)", "A minus B, strict", "A minus B, mild", "same on good or not good", "kappa"], lines),
            "If A were kind to Opus, A minus B would be larger for the answers of Opus than for those of DeepSeek. If B were kind to DeepSeek, it would be smaller for the answers of DeepSeek.", ""]


def main():
    A = read("results.csv")
    for r in A:
        r["hint"] = hint(bare(r["message"]))
    at = {(r["model"], r["setup"], r["question_id"], r["run"]): r for r in A}
    codes = {(p.stem, c): path for p in (RUNNER / "judge-map-100").glob("*.json") if p.stem.isdigit() for c, path in load(p).items()}
    of = {r["path"]: r for r in A}
    B = []
    for p in sorted((HERE / "verdicts-b").glob("*.json")):
        label = p.stem.split("-")[0]
        for v in load(p)["verdicts"]:
            r = of[codes[label, v["code"]]]
            B.append({k: r[k] for k in ("model", "setup", "question_id", "run", "kind", "seen", "hint")} | {"verdict": v["verdict"], "why": v["why"]})
    if len(B) != len(A) or len({(r["model"], r["setup"], r["question_id"], r["run"]) for r in B}) != len(A):
        raise SystemExit(f"judge B has {len(B)} verdicts for {len(A)} answers")
    key = {str(q["id"]): q for q in question_file(PLACES["hundred"])[1]}
    can = {q for q in key if program_c.checkable(key[q])[0]}
    C = []
    for r in A:
        got = program_c.check(key[r["question_id"]], r["end"], bare(r["message"])) if r["question_id"] in can else {"says": "", "why": "not checkable"}
        C.append({k: r[k] for k in ("model", "setup", "question_id", "run", "kind", "seen")} | {"checkable": "yes" if r["question_id"] in can else "no", "verdict": "good" if got["says"] == "right" else "", "why": got["why"]})
    write("results-b.csv", B)
    write("results-c.csv", C)
    b_at = {(r["model"], r["setup"], r["question_id"], r["run"]): r for r in B}
    differ = [{**{k: r[k] for k in ("question_id", "model", "setup", "run")}, "judge_a": r["verdict"], "judge_b": b_at[k]["verdict"], "why_a": r["why"], "why_b": b_at[k]["why"], "question": r["question"], "message": r["message"], "path": r["path"]} for k, r in at.items() if (r["verdict"] == "good") != (b_at[k]["verdict"] == "good")]
    write("a-and-b-differ.csv", sorted(differ, key=lambda d: (d["question_id"], d["setup"], d["model"])))
    on_c = [r for r in C if r["checkable"] == "yes"]
    confirmed = [r for r in on_c if r["verdict"]]
    pairs = [(r["verdict"], b_at[k]["verdict"]) for k, r in at.items()]
    text = ["# Three checks side by side", "", f"Written by `judging/compare.py` from {len(A):,} answers.", "",
            f"- Judge A and judge B: the same on good or not good for {100 * sum((x == 'good') == (y == 'good') for x, y in pairs) / len(pairs):.1f} percent of all answers, the same verdict for {100 * sum(x == y for x, y in pairs) / len(pairs):.1f} percent (kappa {kappa(pairs):.2f}). They differ on {len(differ)} answers, all in `a-and-b-differ.csv`.",
            f"- Program C can check {len(can)} of {len(key)} questions. It confirms {len(confirmed)} of {len(on_c)} answers there. Judge A called {sum(at[r['model'], r['setup'], r['question_id'], r['run']]['verdict'] == 'good' for r in confirmed)} of the confirmed ones good.", "",
            *kindness(A, B), *two_ais(A, B, on_c), *two_ais(A, B, on_c, can, ", only the questions that program C can check"), *second_bet(A, B, on_c), *steps(A, B)]
    save(OUT / "three-checks.md", "\n".join(text) + "\n")
    print("\n".join(text))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
