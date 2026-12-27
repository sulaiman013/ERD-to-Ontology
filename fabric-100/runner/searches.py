"""Did it matter how many entries a search of the ontology shows? Unity Ontology gives three pages, our own ontology on Snowflake up to ten, Fabric's is still open.

    python searches.py                        the run that counts, runs-hundred/
    python searches.py runs-open              another folder of this one
    python searches.py ../../part-7/runner/runs-hundred --to searches-snowflake.csv      the answers of another platform, only read

One line for each search goes into a CSV file: how many pages came back, and at which place in the list the pages stood that the chatbot then opened.
An opened page belongs to the last search before it that had found it. Only counts and places are printed, no question and no answer.
"""
import argparse
import csv
import pathlib
import sys
from collections import Counter, defaultdict

from common import HOME, load

COLUMNS = ("model", "setup", "question_id", "run", "step", "pages", "opened_places", "opened_in_first_three")


def read_answer(a):
    """The searches of one answer, and how many opened pages were in no search before."""
    rows, lost = [], 0
    for n, step in enumerate(a["steps"], 1):
        titles = [p["title"].lower() for p in step.get("pages") or []]
        if step.get("action") == "search_ontology" and step.get("pages") is not None:
            rows.append({"model": a["model"].split("/")[-1], "setup": a["setup"], "question_id": a["question_id"], "run": a["run"], "step": n, "pages": len(titles), "opened_places": [], "titles": titles})
        elif step.get("action") == "open_entry" and titles:
            home = next((r for r in reversed(rows) if titles[0] in r["titles"]), None)
            if home:
                home["opened_places"].append(home["titles"].index(titles[0]) + 1)
            else:
                lost += 1
    for r in rows:
        inside = [p <= 3 for p in r["opened_places"]]
        r["opened_in_first_three"] = "" if not inside else "yes" if all(inside) else "some" if any(inside) else "no"
    return rows, lost


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("folder", nargs="?", default="runs-hundred")
    a.add_argument("--to", default="")
    a = a.parse_args(argv)
    folder = pathlib.Path(a.folder) if pathlib.Path(a.folder).is_dir() else HOME / a.folder
    rows, lost, answers = [], Counter(), Counter()
    for path in sorted(folder.glob("*/*_ontology/*.json")):
        answer = load(path)
        who = answer["model"].split("/")[-1], answer["setup"]
        answers[who] += 1
        found, nowhere = read_answer(answer)
        rows += found
        lost[who] += nowhere
    if not rows:
        raise SystemExit(f"No search in {folder.name}.")
    to = HOME / (a.to or f"searches-{folder.name}.csv")
    with open(to, "w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, COLUMNS, extrasaction="ignore")
        out.writeheader()
        out.writerows({**r, "opened_places": " ".join(map(str, r["opened_places"]))} for r in rows)
    by = defaultdict(list)
    for r in rows:
        by[r["model"], r["setup"]].append(r)
    print("model | setup | answers | searches | pages for each search | opened pages | of them at place 1 to 3 | at place 4 or later | in no search")
    for who, mine in sorted(by.items()):
        places = [p for r in mine for p in r["opened_places"]]
        many = Counter(r["pages"] for r in mine)
        print(" | ".join(map(str, (*who, answers[who], len(mine), ", ".join(f"{k}: {many[k]}" for k in sorted(many)), len(places) + lost[who], sum(p <= 3 for p in places), sum(p > 3 for p in places), lost[who]))))
    print(f"{len(rows)} searches in {to.name}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
