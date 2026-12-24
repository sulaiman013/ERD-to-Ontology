"""The whole count: Haiku, Opus and DeepSeek in five setups. Writes final.md and final.csv."""
import csv, pathlib, sys
from collections import Counter
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; P4 = HERE.parent
sys.path.insert(0, str(P4))
import tally as k
t, F, SETS = k.t, k.F, ("page", "powerbi", "ontology", "plain", "plain_page")
first = {r["path"]: r for r in k.rows_of(P4) if r["judge"] != "second"}
def batch(folder):
    R = k.rows_of(HERE / folder)
    return [r for r in R if r["judge"] != "second"], {r["path"]: r for r in R if r["judge"] == "second"}
fifth, _ = batch("home"); deep, two = batch("home-deepseek")
clean = lambda r: {**r, "path": r["path"].replace("runs-new-", "runs-"), "round": r["round"].replace("new-", "")}
known = {**first, **{clean(r)["path"]: clean(r) for r in fifth if r["path"].startswith("runs-new")}}
new = [clean(r) for r in deep if r["path"].startswith("runs-new")]
A = [*known.values(), *new]
# One correction by hand. To P3 ("who was entered twice") Power BI says that its people are already merged and cannot be listed. That is true of its model.
# The first judge called it useless, another one misleading, because a judge cannot know it. It is useless in both runs. Fine answers do not change.
for r in A:
    if r["question_id"] == "P3" and r["setup"] == "powerbi" and r["verdict"] == "misleading" and r["end"] in ("cannot", "answer"):
        r["verdict"], r["why"] = "useless", "corrected from misleading, see the note in tally_all.py. " + r["why"]
half = lambda r: r["half"] and r["verdict"] == "useless"
def line(n, rows):
    c, m = Counter(r["verdict"] for r in rows), max(1, len(rows)); fine = sum(c[v] for v in F); h = sum(map(half, rows))
    return [n, len(rows), *(c[v] for v in t.VERDICTS), f"{fine} ({100 * fine / m:.0f}%)", f"{c['misleading']} ({100 * c['misleading'] / m:.0f}%)", f"{fine + h} ({100 * (fine + h) / m:.0f}%)"]
head = ["", "answers", *t.VERDICTS, "fine", "misleading", "fine + halves"]
pick = lambda **w: [r for r in A if all(r[a] == b for a, b in w.items())]
out = ["# Part 4: the whole count", "", f"Written by `extra-run/tally_all.py` from {len(A)} judged answers.", "", t.table(head, [line(s, pick(setup=s)) for s in SETS]), ""]
for n in k.KINDS: out += [f"## {n}", "", t.table(head, [line(s, pick(setup=s, kind=n)) for s in SETS]), ""]
for m in t.SHORT:
    out += [f"## {t.SHORT[m]}", "", t.table(head, [line(s, pick(setup=s, model=m)) for s in SETS]), ""]
    out += [t.table(["fine by kind", *k.KINDS], [[s, *(f"{sum(r['verdict'] in F for r in pick(setup=s, model=m, kind=n))} of {len(pick(setup=s, model=m, kind=n))}" for n in k.KINDS)] for s in SETS]), ""]
say = lambda rows: ", ".join(f"{n} {v}" for v, n in Counter(r["verdict"] for r in rows).most_common())
out += ["## By question", "", t.table(["Question", *SETS], [[f"{q}. {next(r['question'] for r in A if r['question_id'] == q)}", *(say(pick(question_id=q, setup=s)) for s in SETS)] for q in sorted({r["question_id"] for r in A})]), ""]
mean = lambda rows, x: sum(float(r[x]) for r in rows) / max(1, len(rows))
out += ["## Cost and time per answer", "", t.table(["Model", "Setup", "dollars", "seconds for the AI", "query ms"], [[t.SHORT[m], s, f"{mean(x, 'cost_usd'):.5f}", f"{mean(x, 'ms') / 1000:.1f}", f"{mean([r for r in x if r['query_ms']], 'query_ms'):.0f}"] for m in t.SHORT for s in SETS for x in [pick(model=m, setup=s)]]), ""]
ends = ("rows", "blank", "answer", "ask", "cannot", "error", "unusable")
out += ["## How they ended", "", t.table(["Setup", *ends, "after an error", "after an empty result"], [[s, *(sum(r["end"] == e for r in pick(setup=s)) for e in ends), sum("error" in r["tries"] for r in pick(setup=s)), sum("empty" in r["tries"] for r in pick(setup=s))] for s in SETS]), ""]
seen = [(r, known[r["path"].replace("runs-old-", "runs-")]) for r in deep if r["path"].startswith("runs-old")]
out += ["## Judged again", "", f"{sum(a['verdict'] == b['verdict'] for a, b in seen)} of {len(seen)} old answers got the same verdict, {sum((a['verdict'] in F) == (b['verdict'] in F) for a, b in seen)} the same side. Two judges of this run: {sum(r['verdict'] == two[r['path']]['verdict'] for r in deep if r['path'] in two)} of {len(two)} the same verdict, {sum((r['verdict'] in F) == (two[r['path']]['verdict'] in F) for r in deep if r['path'] in two)} the same side.", ""]
out += [f"- `{a['path']}` {a['question_id']}: before {b['verdict']}, now {a['verdict']}. {b['why']} / {a['why']}" for a, b in seen if a["verdict"] != b["verdict"]] + [""]
out += ["## DeepSeek: every answer that was not fine", ""]
for s in SETS: out += [f"### {s}", ""] + [f"- {r['question_id']} r{r['round']} **{r['verdict']}**{' (half)' if half(r) else ''}: {r['why']}" for r in sorted((r for r in new if r["setup"] == s), key=lambda r: r["question_id"]) if r["verdict"] not in F] + [""]
(P4 / "final.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
with open(P4 / "final.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(A[0]), lineterminator="\n"); w.writeheader(); w.writerows(A)
print("\n".join(out).split("## DeepSeek: every")[0])
