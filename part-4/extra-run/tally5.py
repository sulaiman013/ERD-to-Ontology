"""The count with the fifth setup. Old answers that were judged again show whether the judges are as strict as before."""
import csv, pathlib, sys
from collections import Counter
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; P4 = HERE.parent
sys.path.insert(0, str(P4))
import tally as k
t, F = k.t, k.F
R = k.rows_of(HERE / "home")
main, two = [r for r in R if r["judge"] != "second"], {r["path"]: r for r in R if r["judge"] == "second"}
old = {r["path"]: r for r in csv.DictReader(open(P4 / "results.csv", encoding="utf-8")) if r["judge"] != "second"}
sets = {s: [r for r in old.values() if r["setup"] == s] for s in ("page", "powerbi", "ontology", "plain")}
sets["plain_page"] = [r for r in main if r["path"].startswith("runs-new")]
half = lambda r: str(r["half"]) == "True"
def line(n, rows):
    c = Counter(r["verdict"] for r in rows); m = max(1, len(rows)); fine = sum(c[v] for v in F); h = sum(half(r) and r["verdict"] == "useless" for r in rows)
    return [n, len(rows), *(c[v] for v in t.VERDICTS), f"{fine} ({100 * fine / m:.0f}%)", f"{100 * c['misleading'] / m:.0f}%", f"{fine + h} ({100 * (fine + h) / m:.0f}%)"]
head = ["", "answers", *t.VERDICTS, "fine", "misleading %", "fine + halves"]
out = ["# Part 4, with the fifth setup", "", t.table(head, [line(s, v) for s, v in sets.items()]), ""]
for f, names in (("kind", k.KINDS), ("model", list(t.SHORT))):
    for n in names:
        rows = [line(s, [r for r in v if r[f] == n]) for s, v in sets.items()]
        if any(x[1] for x in rows): out += [f"## {t.SHORT.get(n, n)}", "", t.table(head, rows), ""]
say = lambda rows: ", ".join(f"{n} {v}" for v, n in Counter(r["verdict"] for r in rows).most_common())
out += ["## By question", "", t.table(["", *sets], [[q, *(say([r for r in v if r["question_id"] == q]) for v in sets.values())] for q in sorted({r["question_id"] for r in old.values()})]), ""]
seen = [(r, old[r["path"].replace("runs-old-", "runs-")]) for r in main if r["path"].startswith("runs-old")]
out += ["## Judged again", "", f"{sum(a['verdict'] == b['verdict'] for a, b in seen)} of {len(seen)} old answers got the same verdict, {sum((a['verdict'] in F) == (b['verdict'] in F) for a, b in seen)} the same side. Two judges of this run: {sum(r['verdict'] == two[r['path']]['verdict'] for r in main if r['path'] in two)} of {len(two)}.", ""]
out += [f"- `{a['path']}` {a['question']!r}: before {b['verdict']}, now {a['verdict']}. {b['why']} / {a['why']}" for a, b in seen if a["verdict"] != b["verdict"]] + [""]
out += ["## Not fine in the fifth setup", ""] + [f"- `{r['path']}` **{r['verdict']}** {r['question_id']}: {r['why']}" for r in sorted(sets["plain_page"], key=lambda r: r["question_id"]) if r["verdict"] not in F] + [""]
(HERE / "summary-5.md").write_text("\n".join(out), encoding="utf-8", newline="\n"); print("\n".join(out))
