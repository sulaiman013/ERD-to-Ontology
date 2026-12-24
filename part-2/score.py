"""Scores every answer in runs/ from its saved result rows. Calls no AI model, runs no query, needs no Power BI.

    python score.py            writes results.csv and summary.md next to this file

The verdicts come from Part 1's score.py, imported as it is. New here: reading the saved rows, and the extra counts that TEST-DESIGN.md asks for.
"""
import argparse
import csv
import importlib.util
import json
import pathlib
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True        # leave the folder of Part 1 as it is
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_context import LEVELS, load_model  # noqa: E402

spec = importlib.util.spec_from_file_location("part1_score", HERE / "../part-1/score.py")
part1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(part1)
VERDICTS, table = part1.VERDICTS, part1.table

# The numbers of Part 0, all for one policy, and the version of the answer key each one stands for.
ORIGINAL = "31003000336"
PART_0 = {"15.8": "right", "68.0": "claim_years_only", "33.0": "losses_without_expenses_claim_years", "7.7": "losses_without_expenses", "9.9": "double_count_policy_level", "8.5": "double_count_coverage_level"}
WHAT = {"15.8": "the agreed answer", "68.0": "one year of premium", "33.0": "one year, no expenses", "7.7": "no expenses", "9.9": "rows counted twice", "8.5": "rows counted twice"}


# ------------------------------------------------------------------ reading what was saved
def read_rows(rows):
    """The saved rows in the shape Part 1's judge knows. JSON and DAX may turn a whole number into 42.0: a column with only whole numbers becomes 42 again."""
    rows = [tuple(r) for r in rows]
    for i in range(len(rows[0]) if rows else 0):
        cells = [r[i] for r in rows if r[i] is not None]
        if any(isinstance(c, float) for c in cells) and all(isinstance(c, (int, float)) and not isinstance(c, bool) and c == c and abs(c) < 2 ** 53 and c == int(c) for c in cells):
            rows = [r[:i] + (None if r[i] is None else int(r[i]),) + r[i + 1:] for r in rows]
    return rows


def as_part1_text(dax):
    """The query with DAX names and quotes written the way Part 1 looks for them. It can only change the cause of a wrong answer, never the verdict."""
    out = re.sub(r"\[([^\]]*)\]", lambda m: m.group(1).replace(" ", "_"), dax or "")
    return out.replace('"', "'").replace("{", "(").replace("}", ")").replace("==", "=")


# ------------------------------------------------------------------ did the query use a measure of the model, or its own sum?
TOKEN = re.compile(r'"(?:[^"]|"")*"|//[^\n]*|--[^\n]*|/\*.*?\*/|\'(?:[^\']|\'\')*\'|\[(?:[^\]]|\]\])*\]|\w+|\S', re.S)
OWN_SUM = {"SUM", "SUMX", "AVERAGE", "AVERAGEA", "AVERAGEX", "COUNT", "COUNTA", "COUNTX", "COUNTAX", "COUNTROWS", "DISTINCTCOUNT", "DISTINCTCOUNTNOBLANK", "PRODUCT", "PRODUCTX"}        # MIN and MAX often only pick a name


def tokens(dax):
    return [t for t in TOKEN.findall(dax or "") if not t.startswith(("//", "--", "/*"))]


def inside(token):
    return token[1:-1].replace("]]", "]").replace('""', '"').replace("''", "'").casefold()


def measures_used(dax, measures):
    """Names of model measures the query calls. A column that the query made itself, or a measure it defined itself, is not one, even with the same name."""
    names, words = {m["name"].casefold(): m for m in measures}, tokens(dax)
    calls, made_here, defined = Counter(), set(), set()

    def is_call(i):
        if not words[i].startswith("[") or inside(words[i]) not in names:
            return False
        m, before = names[inside(words[i])], words[i - 1] if i else ""
        if before.startswith("'"):
            return inside(before) == m["table"].casefold()
        return before.casefold() == m["table"].casefold() if re.fullmatch(r"\w+", before) and before.upper() not in ("RETURN", "IN", "NOT", "BY", "ASC", "DESC", "EVALUATE") else True

    for i, word in enumerate(words):
        if word.upper() == "MEASURE" and i + 3 < len(words):
            j = next((k for k in range(i + 1, min(i + 4, len(words))) if words[k].startswith("[")), None)
            if j and words[j + 1:j + 2] == ["="]:
                defined.add(inside(words[j]))
        if word.startswith('"') and inside(word) in names and words[i + 1:i + 2] == [","]:
            depth, j = 0, i + 2
            while j < len(words) and not (depth == 0 and words[j] in (",", ")")):
                depth += (words[j] in "({") - (words[j] in ")}")
                if is_call(j) and inside(words[j]) == inside(word):        # "Total loss", [Total loss] calls the measure
                    calls[inside(word)] += 1
                j += 1
            made_here.add(inside(word))
    for i in range(len(words)):
        if is_call(i) and inside(words[i]) not in made_here:
            calls[inside(words[i])] += 1
    return sorted(names[n]["name"] for n in calls if n not in defined)


def how(dax, used):
    own = any(a.upper() in OWN_SUM and b == "(" for a, b in zip(tokens(dax), tokens(dax)[1:]))
    return "measure and own sum" if used and own else "measure" if used else "own sum" if own else "neither"


# ------------------------------------------------------------------ the policy of Part 0
def original_policy(key, rows):
    """Which of the published percentages question 5 gives for the original policy. 'other' when the policy is there with another number."""
    ids = {ORIGINAL} | {i for i, number in key.policy_id.items() if number == ORIGINAL}
    mine = [r for r in rows if any(c == ORIGINAL or (isinstance(c, int) and str(c) == ORIGINAL) for c in r)] or [r for r in rows if any(isinstance(c, int) and c in ids for c in r)]
    versions = {v.name: v.data for v in key.versions["Q5"]}
    found = set()
    for shown, name in PART_0.items():
        for target in versions[name][ORIGINAL]:
            if any(abs(x - target * s) <= 0.00051 * s for r in mine for x in map(part1.num, r) if x is not None for s in (1, 100)):
                found.add(shown)
    return " and ".join(sorted(found)) or ("other" if mine else "policy not shown")


# ------------------------------------------------------------------ one answer
def score_file(key, measures, path):
    m = re.fullmatch(r"(Q\d+)-(\d+)\.json", path.name)
    row = {"model": path.parent.parent.name, "context": path.parent.name, "question_id": m.group(1), "run": int(m.group(2)), "action": "", "verdict": "error", "cause": "", "matched_version": "", "detail": "", "note": "",
           "result_rows": "", "retried": "no", "first_error": "", "first_error_from": "", "how": "", "measures_used": "", "original_policy": "", "cost_usd": "", "ms": "", "query_ms": ""}
    try:
        a = json.loads(path.read_text(encoding="utf-8"))
    except ValueError:
        return {**row, "cause": "unreadable file"}
    one_line = lambda s, n: " ".join(str(s or "").split())[:n]
    row.update(action=a.get("action") or "", cost_usd=a.get("cost_usd") or 0, ms=a.get("ms") or 0, query_ms=a.get("query_ms") or 0)
    if a.get("first_error"):
        row.update(retried="yes", first_error=one_line(a["first_error"], 200), first_error_from=a.get("first_error_from") or "")
    if row["action"] in ("ask", "cannot"):
        return {**row, "verdict": "asked" if row["action"] == "ask" else "cannot", "detail": one_line(a.get("message"), 300)}
    if row["action"] not in ("dax", "query"):
        return {**row, "cause": "not a usable reply", "detail": one_line(a.get("message"), 200)}
    used = measures_used(a.get("dax"), measures)
    row.update(measures_used="; ".join(used), how="measure" if row["action"] == "query" and used else "neither" if row["action"] == "query" else how(a.get("dax"), used))
    if a.get("rows") is None:
        return {**row, "cause": "query failed", "detail": one_line(a.get("error"), 200)}
    row["result_rows"] = a.get("row_count", len(a["rows"]))
    if row["result_rows"] > part1.ROW_LIMIT:
        return {**row, **part1.wrong("too many rows", "", f"more than {part1.ROW_LIMIT:,} rows")}
    rows = read_rows(a["rows"])
    row.update(part1.judge(key, row["question_id"], rows, as_part1_text(a.get("dax"))))
    if row["question_id"] == "Q5" and rows:
        row["original_policy"] = original_policy(key, rows)
    return row


def score_all(runs, measures, key=None):
    key = key or part1.Key()
    results = [score_file(key, measures, p) for p in sorted(pathlib.Path(runs).rglob("*.json")) if re.fullmatch(r"Q\d+-\d+\.json", p.name)]
    results.sort(key=lambda r: (r["model"], LEVELS.index(r["context"]) if r["context"] in LEVELS else 9, int(r["question_id"][1:]), r["run"]))
    return key, results


# ------------------------------------------------------------------ the summary
def summary(key, results):
    models, levels = sorted({r["model"] for r in results}), [c for c in LEVELS if any(r["context"] == c for r in results)]
    questions = sorted(key.versions, key=lambda q: int(q[1:]))
    pick = lambda **want: [r for r in results if all(r[k] == v for k, v in want.items())]
    n = lambda **want: len(pick(**want))
    percent = lambda a, b: f"{100 * a / b:.0f}" if b else ""
    out = ["# Scores, Part 2", "", f"Written by `score.py` from {len(results)} answers. Do not edit by hand. The verdicts mean the same as in Part 1.", "", "## Verdicts", ""]
    lines = []
    with open(HERE / "../part-1/round-3/results.csv", newline="", encoding="utf-8") as f:
        before = list(csv.DictReader(f))
    for c in ("names", "erd", "erd_definitions"):
        mine = [r for r in before if r["context"] == c]
        lines.append([f"Part 1, round 3: {c}", *(sum(r["verdict"] == v for r in mine) for v in VERDICTS), len(mine), percent(sum(r["verdict"] == "right" for r in mine), len(mine))])
    lines += [[f"**{c}**", *(n(context=c, verdict=v) for v in VERDICTS), n(context=c), percent(n(context=c, verdict="right"), n(context=c))] for c in levels]
    out += [table(["Level", *VERDICTS, "answers", "right, percent"], lines), ""]
    out += [table(["Model", "Level", *VERDICTS, "answers", "right, percent"],
                  [[m, c, *(n(model=m, context=c, verdict=v) for v in VERDICTS), n(model=m, context=c), percent(n(model=m, context=c, verdict="right"), n(model=m, context=c))] for m in models for c in levels])]
    say = lambda rows: ", ".join(f"{sum(r['verdict'] == v for r in rows)} {v.replace('other_fair_reading', 'fair')}" for v in VERDICTS if any(r["verdict"] == v for r in rows)) or "none"
    out += ["", "## Per question", "", table(["Question", *levels], [[f"{q}. {key.question[q]}", *(say(pick(question_id=q, context=c)) for c in levels)] for q in questions])]

    def causes(verdict, title):
        found = Counter((r["cause"] if verdict == "wrong" else "", r["matched_version"], r["question_id"]) for r in pick(verdict=verdict))
        body = table(["Cause", "Version", "Question", *levels, "total"], [[c, f"`{v}`" if v else "", q, *(sum(r["context"] == l and r["matched_version"] == v and r["question_id"] == q and (verdict != "wrong" or r["cause"] == c) for r in pick(verdict=verdict)) for l in levels), total]
                                                                         for (c, v, q), total in sorted(found.items(), key=lambda x: (-x[1], x[0]))]) if found else "None."
        return ["", title, "", body]
    out += causes("wrong", "## Causes of the wrong answers") + causes("other_fair_reading", "## Fair readings that were used")

    # ---- 1. the wrong answers of Part 0
    five = pick(question_id="Q5")
    shown = lambda c, label: sum(r["context"] == c and label in r["original_policy"].split(" and ") for r in five)
    out += ["", "## The numbers of Part 0", "", f"What question 5 gave for the original policy ({ORIGINAL}). An answer with one row per year can give two of them.", ""]
    out.append(table(["Percent", "What it is", *levels], [[label, WHAT[label], *(shown(c, label) for c in levels)] for label in PART_0]
                     + [[label, "", *(shown(c, label) for c in levels)] for label in ("other", "policy not shown")] + [["no result", "asked back, gave up or failed", *(sum(r["context"] == c and not r["original_policy"] for r in five) for c in levels)]]))
    version = lambda r: r["matched_version"] or r["note"].removeprefix("ratio alone: ") * r["note"].startswith("ratio alone: ")
    kinds = [("Money counted twice (as in 9.9 and 8.5)", ("Q3", "Q4", "Q5", "Q6"), lambda r: r["cause"] == "double counting"),
             ("Expenses left out (as in 7.7)", ("Q3", "Q5", "Q6"), lambda r: "without_expenses" in version(r)),
             ("The year of the claims only (as in 68.0)", ("Q5",), lambda r: version(r).startswith("claim_years") or version(r).endswith("claim_years"))]
    hit = lambda c, qs, test: [test(r) for r in results if r["context"] == c and r["question_id"] in qs and r["result_rows"] not in ("", 0)]
    out += ["", "The same three mistakes in every question where they are possible, out of the answers that returned something:", "", table(["Mistake", "Questions", *levels], [[name, ", ".join(qs), *(f"{sum(hit(c, qs, test))} of {len(hit(c, qs, test))}" for c in levels)] for name, qs, test in kinds])]

    # ---- 2. the measure, or its own sum
    ways = ("measure", "measure and own sum", "own sum", "neither")
    for c in [c for c in levels if c != "measures_only"]:
        sent = [r for r in pick(context=c) if r["how"]]
        out += ["", f"## `{c}`: a measure of the model, or its own sum", ""]
        out.append(table(["The query used", "answers", *VERDICTS, "right, percent"], [[w, len(mine), *(sum(r["verdict"] == v for r in mine) for v in VERDICTS), percent(sum(r["verdict"] == "right" for r in mine), len(mine))] for w in ways for mine in [[r for r in sent if r["how"] == w]]]))
        out += ["", table(["Question", *(f"{w}: right of all" for w in ways), "measures used"], [[q, *(f"{sum(r['verdict'] == 'right' for r in mine)} of {len(mine)}" if mine else "" for w in ways for mine in [[r for r in sent if r["question_id"] == q and r["how"] == w]]),
                                                                                                   ", ".join(f"{name} ({k})" for name, k in Counter(x for r in sent if r["question_id"] == q for x in r["measures_used"].split("; ") if x).most_common())] for q in questions])]
    out += ["", "\"Own sum\" means the query adds up, counts or averages something itself. It is read from the text of the query. A count that only tests whether something exists is in it too, and MIN and MAX are not."]

    # ---- 3. what measures_only could not answer
    if "measures_only" in levels:
        lines = []
        for q in questions:
            mine = pick(context="measures_only", question_id=q)
            count = lambda *v: sum(r["verdict"] in v for r in mine)
            lines.append([q, count("right"), count("asked", "cannot"), count("other_fair_reading", "wrong"), count("error"), ", ".join(sorted({x for r in mine for x in r["measures_used"].split("; ") if x})) or "none"])
        never = [l[0] for l in lines if not l[1]]
        out += ["", "## `measures_only`: said so, or answered something else", "", f"Never answered right: {', '.join(never) or 'none'}.", "",
                table(["Question", "right", "said so (asked or cannot)", "answered something else", "failed", "measures it chose"], lines)]
        quiet = [r for r in pick(context="measures_only") if r["verdict"] in ("other_fair_reading", "wrong")]
        if quiet:
            out += ["", "Each answer that was something else:", "", table(["Answer", "Verdict", "Measures", "What came out"], [[f"{r['model']} {r['question_id']}-{r['run']}", r["verdict"], r["measures_used"] or "none", (r["matched_version"] + ". " if r["matched_version"] else "") + r["detail"].replace("|", "/")[:160]] for r in quiet])]

    # ---- 4. failed queries, cost and time
    mean = lambda rows, k: sum(float(r[k] or 0) for r in rows) / max(1, len(rows))
    out += ["", "## Failed queries, cost and time", ""]
    out.append(table(["Model", "Level", "answers", "needed the retry", "refused by the translator", "still failed", "dollars per answer", "seconds per answer", "seconds per query"],
                     [[m, c, len(mine), sum(r["retried"] == "yes" for r in mine), sum(r["first_error_from"] == "translator" for r in mine), sum(r["verdict"] == "error" for r in mine), f"{mean(mine, 'cost_usd'):.4f}", f"{mean(mine, 'ms') / 1000:.1f}", f"{mean([r for r in mine if r['query_ms']], 'query_ms') / 1000:.2f}"]
                      for m in models for c in levels for mine in [pick(model=m, context=c)]]))
    out += ["", f"Total at list price: ${sum(float(r['cost_usd'] or 0) for r in results):.2f}. Seconds per answer is the time Claude took, with the retry."]
    first = Counter((r["context"], r["first_error"][:110]) for r in results if r["first_error"])
    if first:
        out += ["", "The first errors:", "", table(["Level", "Error", "times"], [[c, e.replace("|", "/"), k] for (c, e), k in first.most_common(20)])]
    return "\n".join(out) + "\n"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--runs", default=str(HERE / "runs"))
    a.add_argument("--model-json", default=str(HERE / "context/model.json"))
    a.add_argument("--out", default=str(HERE))
    a = a.parse_args()
    key, results = score_all(a.runs, load_model(a.model_json)["measures"])
    if not results:
        raise SystemExit("No answers found in " + a.runs)
    with open(pathlib.Path(a.out) / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(results[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    (pathlib.Path(a.out) / "summary.md").write_text(summary(key, results), encoding="utf-8", newline="\n")
    print(f"{len(results)} answers:", ", ".join(f"{sum(r['verdict'] == v for r in results)} {v}" for v in VERDICTS))


if __name__ == "__main__":
    main()
