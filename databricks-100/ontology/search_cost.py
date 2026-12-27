"""How much could the unsteady search of Unity Ontology have cost? Asks the search words of a run again, without any AI.

    python ontology/search_cost.py --ask          every different search of runs-hundred/ again, five times. At another hour than the run
    python ontology/search_cost.py --count        compares with what the chatbots got. After the judges, for the pages that an answer needed
    options: --run runs-open (another folder of runner/), --seconds 900 (starts nothing new after that, the same command goes on)

Two questions, for every different search:
  opened   A chatbot opened a page out of this search. Would the page have been in the list again?
  needed   The page that helps with this question. Would it have been in the list, then and now? Nobody wrote down which page a question needs. So it is
           the page that the good answers to it opened most often, at least twice. It is read from results-100/results.csv.
"""
import argparse
import csv
import datetime
import json
import statistics
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "runner"
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(RUNNER)]
import searches

PASSES = 5


def of_the_run(name):
    """{search words: {"got": titles, "uses": [(question id, [opened titles])]}}. The run keeps a search, so its words have one answer."""
    out = {}
    for path in sorted((RUNNER / name).glob("*/*_ontology/*.json")):
        a = json.loads(path.read_text(encoding="utf-8"))
        for r in searches.read_answer(a)[0]:
            one = out.setdefault(a["steps"][r["step"] - 1]["sent"], {"got": r["titles"], "uses": []})
            one["uses"].append((a["question_id"], [r["titles"][p - 1] for p in r["opened_places"]]))
    return out


def ask(name, seconds):
    import publish
    folder, words, until = HERE / "searches" / f"again-{name}", list(of_the_run(name)), time.time() + seconds
    publish.old.tool("ontology_list_domains", {})        # opens the session before the threads start

    def one(q):
        if time.time() > until:
            return None
        found = publish.old.tool("ontology_search", {"user_question": q, "search_query": q, "max_results": 10})
        return [p["display_name"].lower() for p in found.get("pages") or []]
    for n in range(1, PASSES + 1):
        path = folder / f"{n}.json"
        have = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"from": datetime.datetime.now().isoformat(timespec="minutes"), "found": {}}
        left = [q for q in words if q not in have["found"]]
        with ThreadPoolExecutor(3) as pool:
            have["found"].update({q: r for q, r in zip(left, pool.map(one, left)) if r is not None})
        have["to"] = datetime.datetime.now().isoformat(timespec="minutes")
        publish.save(f"searches/again-{name}/{n}.json", have)
        print(f"pass {n}: {len(have['found'])} of {len(words)} searches")
        if len(have["found"]) < len(words):
            return print("The same command goes on from here.")


def needed_pages():
    path, by = RUNNER / "results-100" / "results.csv", defaultdict(Counter)
    if not path.exists():
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["verdict"] == "good":
                by[r["question_id"]].update(t.lower() for t in r["pages_opened"].split("; ") if t)
    return {q: c.most_common(1)[0][0] for q, c in by.items() if c and c.most_common(1)[0][1] >= 2}


def measure(run, passes, needed):
    """Everything as numbers. passes: [{search words: titles}]"""
    out = {"searches": len(run), "same list every time": sum(all(p[q] == one["got"] for p in passes) for q, one in run.items()),
           "same list, mean of the passes": statistics.fmean(sum(p[q] == one["got"] for q, one in run.items()) for p in passes)}
    opened = {q: {t for _, titles in one["uses"] for t in titles} for q, one in run.items()}
    opened = {q: t for q, t in opened.items() if t}
    out |= {"with an opened page": len(opened), "opened page missing at least once": sum(any(t - set(p[q]) for p in passes) for q, t in opened.items()),
            "opened page missing every time": sum(all(t - set(p[q]) for p in passes) for q, t in opened.items()), "opened page missing, mean of the passes": statistics.fmean(sum(bool(t - set(p[q])) for q, t in opened.items()) for p in passes)}
    pairs = {(q, needed[i]) for q, one in run.items() for i, _ in one["uses"] if i in needed}
    if pairs:
        out |= {"search and needed page": len(pairs), "needed page there in the run": sum(t in run[q]["got"] for q, t in pairs),
                "needed page there, passes from fewest to most": sorted(sum(t in p[q] for q, t in pairs) for p in passes),
                "there in the run, missing at least once": sum(t in run[q]["got"] and any(t not in p[q] for p in passes) for q, t in pairs), "missing in the run, there at least once": sum(t not in run[q]["got"] and any(t in p[q] for p in passes) for q, t in pairs)}
    return out


def count(name):
    run, files = of_the_run(name), [json.loads(p.read_text(encoding="utf-8")) for p in sorted((HERE / "searches" / f"again-{name}").glob("*.json"))]
    if len(files) < PASSES or any(set(run) - set(f["found"]) for f in files):
        raise SystemExit("Not every search was asked five times yet: --ask")
    got = measure(run, [f["found"] for f in files], needed_pages())
    lines = [f"# The same search words again: {name}", "", f"Asked again five times, {files[0]['from']} to {files[-1]['to']}, no AI, no page changed. Why the lists differ we do not know.", "", "| | |", "|---|---|"]
    if name != "runs-hundred":
        lines[2:2] = ["**A tryout with open questions, not for print.**", ""]
    lines += [f"| {k} | {', '.join(map(str, v)) if isinstance(v, list) else f'{v:.1f}' if isinstance(v, float) else v} |" for k, v in got.items()] + ["", "**The page that an answer needed:** nobody wrote down which page a question needs. Counted is the page that the good answers to the question opened most often, at least twice."
                                                                                                                    + ("" if "search and needed page" in got else " Not counted yet: the judges come first."), ""]
    (RUNNER / f"search-cost-{name}.csv").write_text("what,value\n" + "\n".join(f'"{k}","{v}"' for k, v in got.items()) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lines))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser()
    a.add_argument("--ask", action="store_true")
    a.add_argument("--count", action="store_true")
    a.add_argument("--run", default="runs-hundred")
    a.add_argument("--seconds", type=int, default=900)
    a = a.parse_args()
    if a.ask:
        ask(a.run, a.seconds)
    if a.count:
        count(a.run)
