"""The count of the second run. The new answers against the first run, and the old answers judged twice."""
import csv, importlib.util, json, pathlib, sys
from collections import Counter
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tally", HERE.parent / "tally.py"); t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
R = t.rows_of(HERE)
old = {r["path"]: r for r in csv.DictReader(open(HERE.parent / "results.csv", encoding="utf-8")) if r["judge"] != "second"}
first = lambda r: old[r["path"].replace("runs-old-", "runs-")]
main = [r for r in R if r["judge"] != "second"]
new, again = [r for r in main if "old" not in r["round"]], [r for r in main if "old" in r["round"]]
for r in new:
    a = json.loads((HERE / r["path"]).read_text(encoding="utf-8"))
    r["then"] = ((a.get("sent") or {}).get("then") or "") if isinstance(a.get("sent"), dict) else ""
F = t.FINE
def line(name, rows):
    c = Counter(r["verdict"] for r in rows); n = len(rows)
    return [name, n, *(c[v] for v in t.VERDICTS), f"{sum(c[v] for v in F)} ({100 * sum(c[v] for v in F) / max(1, n):.0f}%)", sum(str(r["half"]) == "True" for r in rows)]
head = ["", "answers", *t.VERDICTS, "fine", "halves"]
sets = {"sql": [r for r in old.values() if r["setup"] == "sql"], "powerbi": [r for r in old.values() if r["setup"] == "powerbi"], "layer": [r for r in old.values() if r["setup"] == "layer"], "layer + calculator": new}
out = ["# The second run: the count", "", f"Written by `tally2.py`. {len(new)} new answers, judged blind among {len(again)} old ones.", "", "## All", "", t.table(head, [line(s, v) for s, v in sets.items()]), ""]
for k in t.KINDS:
    out += [f"## {k}", "", t.table(head, [line(s, [r for r in v if r["kind"] == k]) for s, v in sets.items()]), ""]
for m in t.SHORT:
    out += [f"## {t.SHORT[m]}", "", t.table(head, [line(s, [r for r in v if r["model"] == m]) for s, v in sets.items()]), ""]
say = lambda rows: ", ".join(f"{n} {v}" for v, n in Counter(r["verdict"] for r in rows).most_common())
out += ["## By question", "", t.table(["", *sets], [[f"{q}. " + next(r["question"] for r in new if r["question_id"] == q), *(say([r for r in v if r["question_id"] == q]) for v in sets.values())] for q in sorted({r["question_id"] for r in new})]), ""]
used = [r for r in new if r["then"]]
out += ["## The calculator", "", f"Used in {len(used)} of {len(new)} answers.", "", t.table(head, [line("with a sum", used), line("without", [r for r in new if not r["then"]])]), ""]
same = [r["verdict"] == first(r)["verdict"] for r in again]; side = [(r["verdict"] in F) == (first(r)["verdict"] in F) for r in again]
out += ["## The same old answers, judged again", "", f"{sum(same)} of {len(again)} the same verdict, {sum(side)} the same side of the line.", ""]
out += [f"- `{r['path']}` {r['question']!r}: then {first(r)['verdict']}, now {r['verdict']}. {first(r)['why']} / {r['why']}" for r in again if r["verdict"] != first(r)["verdict"]] + [""]
two = {r["path"]: r for r in R if r["judge"] == "second"}
both = [(r, two[r["path"]]) for r in main if r["path"] in two]
out += ["## Two judges of this run", "", f"{sum(a['verdict'] == b['verdict'] for a, b in both)} of {len(both)} the same verdict, {sum((a['verdict'] in F) == (b['verdict'] in F) for a, b in both)} the same side.", ""]
out += [f"- `{a['path']}` {a['question']!r}: {a['verdict']} / {b['verdict']}. {a['why']} / {b['why']}" for a, b in both if a["verdict"] != b["verdict"]] + [""]
cost = lambda rows, k: sum(float(r[k]) for r in rows) / max(1, len(rows))
out += ["## Cost and time", "", t.table(["Model", "Setup", "dollars", "seconds"], [[t.SHORT[m], s, f"{cost(x, 'cost_usd'):.5f}", f"{cost(x, 'ms') / 1000:.1f}"] for m in t.SHORT for s, v in sets.items() for x in [[r for r in v if r["model"] == m]]]), ""]
out += ["## Every new answer that was not fine", ""] + [f"- `{r['path']}` **{r['verdict']}** {r['question']!r}: {r['why']} `{r['then'][:300]}`" for r in sorted(new, key=lambda r: (r["verdict"], r["question_id"])) if r["verdict"] not in F] + [""]
(HERE / "summary-2.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
print("\n".join(out).split("## By question")[0])
