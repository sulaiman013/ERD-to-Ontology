"""The count, by setup, kind of question and model. Writes summary.md and results.csv.

    python tally.py
"""
import csv
import importlib.util
import json
import pathlib
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("part3_tally", HERE.parent / "part-3/tally.py")
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)
SETUPS, KINDS, F = ("page", "powerbi", "ontology", "plain"), ("number", "link", "people", "rule"), t.FINE


def rows_of(home):
    questions = t.load(home / "questions/SEALED.json")
    questions = {str(q["id"]): q for q in (questions if isinstance(questions, list) else questions["questions"])}
    out = []
    for m in sorted((home / "judge-map").glob("*.json")):
        way_back, (given, wrong) = t.load(m), t.verdicts(home, m.stem)
        if wrong:
            raise SystemExit(f"verdicts-{m.stem}.json is not ready: " + "; ".join(wrong[:10]))
        for code, path in way_back.items():
            a, v = t.load(home / path), given[code]
            q, sent, tries = questions[a["question_id"]], a.get("sent"), [x["why"] for x in a["tries"]]
            out.append({"judge": m.stem, "code": code, "path": path, "round": path.split("/")[0].removeprefix("runs-"), "model": path.split("/")[1], "setup": a["setup"], "kind": q["kind"], "typed": q.get("typed", ""),
                        "question_id": a["question_id"], "run": a["run"], "verdict": v["verdict"], "half": bool(v.get("half")), "why": v["why"], "action": a["action"], "tries": " ".join(tries),
                        "end": "error" if a.get("error") else "unusable" if a["action"] == "error" else a["action"] if a["action"] in ("answer", "ask", "cannot") else "blank" if t.blank(a.get("rows")) else "rows",
                        "cost_usd": a["cost_usd"], "ms": a["ms"], "query_ms": a.get("query_ms") or 0, "question": a["question"], "message": a.get("message") or "", "sent": sent or ""})
    return out


def main():
    R = rows_of(HERE)
    main_, second = [r for r in R if r["judge"] != "second"], {r["path"]: r for r in R if r["judge"] == "second"}
    setups = [s for s in SETUPS if any(r["setup"] == s for r in main_)]
    pick = lambda **w: [r for r in main_ if all(r[k] == v for k, v in w.items())]

    def line(label, rows):
        c, n = Counter(r["verdict"] for r in rows), max(1, len(rows))
        fine = sum(c[v] for v in F)
        return [label, len(rows), *(c[v] for v in t.VERDICTS), f"{fine} ({100 * fine / n:.0f}%)", f"{100 * c['misleading'] / n:.0f}%", sum(r["half"] for r in rows)]
    head = ["", "answers", *t.VERDICTS, "fine", "misleading %", "halves"]
    out = ["# Part 4: the count", "", f"Written by `tally.py` from {len(main_)} judged answers. Fine = good + asked + refused with a good reason.", "", "## By setup", "", t.table(head, [line(s, pick(setup=s)) for s in setups]), ""]
    for k in KINDS:
        out += [f"## {k}", "", t.table(head, [line(s, pick(setup=s, kind=k)) for s in setups]), ""]
    for m in [m for m in t.SHORT if pick(model=m)]:
        out += [f"## {t.SHORT[m]}", "", t.table(head, [line(s, pick(setup=s, model=m)) for s in setups]), ""]
        out += [t.table(["fine by kind", *KINDS], [[s, *(f"{sum(r['verdict'] in F for r in pick(setup=s, model=m, kind=k))} of {len(pick(setup=s, model=m, kind=k))}" for k in KINDS)] for s in setups]), ""]
    say = lambda rows: ", ".join(f"{n} {v}" for v, n in Counter(r["verdict"] for r in rows).most_common())
    ids = sorted({(KINDS.index(r["kind"]), r["question_id"], r["question"]) for r in main_})
    out += ["## By question", "", t.table(["Question", *setups], [[f"{q}. {text}".replace("|", "/"), *(say(pick(question_id=q, setup=s)) for s in setups)] for _, q, text in ids]), ""]
    ends = ("rows", "blank", "answer", "ask", "cannot", "error", "unusable")
    out += ["## How the answers ended", "", t.table(["Setup", *ends, "second try after an error", "after an empty result"], [[s, *(sum(r["end"] == e for r in pick(setup=s)) for e in ends), sum("error" in r["tries"] for r in pick(setup=s)), sum("empty" in r["tries"] for r in pick(setup=s))] for s in setups]), ""]
    mean = lambda rows, k: sum(r[k] for r in rows) / max(1, len(rows))
    out += ["## Cost and time per answer", "", t.table(["Model", "Setup", "dollars", "seconds for the AI", "milliseconds for the query"], [[t.SHORT[m], s, f"{mean(x, 'cost_usd'):.5f}", f"{mean(x, 'ms') / 1000:.1f}", f"{mean([r for r in x if r['query_ms']], 'query_ms'):.0f}"] for m in t.SHORT for s in setups for x in [pick(model=m, setup=s)] if x]), ""]
    both = [(r, second[r["path"]]) for r in main_ if r["path"] in second]
    if both:
        out += ["## Two judges on the same answer", "", f"{sum(a['verdict'] == b['verdict'] for a, b in both)} of {len(both)} the same verdict, {sum((a['verdict'] in F) == (b['verdict'] in F) for a, b in both)} the same side of the line.", ""]
        out += [f"- `{a['path']}` {a['question']!r}: {a['verdict']} / {b['verdict']}. {a['why']} / {b['why']}" for a, b in both if a["verdict"] != b["verdict"]] + [""]
    out += ["## Every answer that was not fine", ""]
    for s in setups:
        out += [f"### {s}", ""] + [f"- `{r['path']}` **{r['verdict']}** {r['question']!r}: {r['why']}" for r in sorted(pick(setup=s), key=lambda r: (r["question_id"], r["verdict"])) if r["verdict"] not in F] + [""]
    (HERE / "summary.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
    with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(R[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(R)
    print("\n".join(out).split("## By question")[0])


if __name__ == "__main__":
    main()
