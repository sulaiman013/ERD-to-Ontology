"""The count after the third run: Power BI and own SQL with the check for empty results."""
import csv, importlib.util, pathlib, sys
from collections import Counter
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent; FIRST = HERE.parent; THIRD = FIRST / "third"
spec = importlib.util.spec_from_file_location("tally", FIRST / "tally.py"); t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
R = t.rows_of(THIRD); F = t.FINE
main, two = [r for r in R if r["judge"] != "second"], {r["path"]: r for r in R if r["judge"] == "second"}
old = {r["path"]: r for r in csv.DictReader(open(FIRST / "results.csv", encoding="utf-8")) if r["judge"] != "second"}
later = {}
sys.path.insert(0, str(HERE))
for r in t.rows_of(HERE):
    if r["judge"] != "second" and "old" not in r["round"]: later[r["path"]] = r
new = {r["path"].replace("runs-new-", "runs-"): r for r in main if r["path"].startswith("runs-new-")}
sets = {}
for s in ("sql", "powerbi", "layer"): sets[s] = [r for r in old.values() if r["setup"] == s]
for s in ("sql", "powerbi"): sets[s + " + check for blanks"] = [new.get(p, r) for p, r in old.items() if r["setup"] == s]
sets["layer + calculator"] = list(later.values())
def line(name, rows):
    c = Counter(r["verdict"] for r in rows); n = len(rows)
    return [name, n, *(c[v] for v in t.VERDICTS), f"{sum(c[v] for v in F)} ({100 * sum(c[v] for v in F) / max(1, n):.0f}%)", f"{100 * c['misleading'] / max(1, n):.0f}%"]
head = ["", "answers", *t.VERDICTS, "fine", "misleading %"]
out = ["# All three runs", "", "Written by `tally3.py`.", "", t.table(head, [line(s, v) for s, v in sets.items()]), ""]
for k in t.KINDS: out += [f"## {k}", "", t.table(head, [line(s, [r for r in v if r["kind"] == k]) for s, v in sets.items()]), ""]
for m in t.SHORT: out += [f"## {t.SHORT[m]}", "", t.table(head, [line(s, [r for r in v if r["model"] == m]) for s, v in sets.items()]), ""]
out += ["## The empty answers, before and after", ""]
for s in ("sql", "powerbi"):
    x = [(old[p], r) for p, r in new.items() if r["setup"] == s]
    out += [f"**{s}**, {len(x)}: fine before {sum(a['verdict'] in F for a, _ in x)}, after {sum(b['verdict'] in F for _, b in x)}. " + ", ".join(f"{q} {a} to {b}: {n}" for (q, a, b), n in sorted(Counter((a["question_id"], a["verdict"], b["verdict"]) for a, b in x).items())), ""]
seen = [(r, (later if "later" in r["path"] else old)[r["path"].replace("runs-old-", "runs-").replace("runs-later-", "runs-")]) for r in main if not r["path"].startswith("runs-new-")]
out += ["## Judged again", "", f"{sum(a['verdict'] == b['verdict'] for a, b in seen)} of {len(seen)} old answers got the same verdict as before. Two judges of this run agree on {sum(r['verdict'] == two[r['path']]['verdict'] for r in main if r['path'] in two)} of {len(two)}.", ""]
out += [f"- `{a['path']}` {a['question']!r}: before {b['verdict']}, now {a['verdict']}. {b['why']} / {a['why']}" for a, b in seen if a["verdict"] != b["verdict"]]
out += [f"- two judges: `{r['path']}`: {r['verdict']} / {two[r['path']]['verdict']}. {r['why']} / {two[r['path']]['why']}" for r in main if r["path"] in two and r["verdict"] != two[r["path"]]["verdict"]]
out += ["", "## The repaired answers that are still not fine", ""] + [f"- `{r['path']}` **{r['verdict']}**: {r['why']}" for r in new.values() if r["verdict"] not in F] + [""]
(HERE / "summary-3.md").write_text("\n".join(out), encoding="utf-8", newline="\n"); print("\n".join(out))
