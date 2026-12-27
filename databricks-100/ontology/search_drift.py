"""Does the search of Unity Ontology stay the same while the pages stay the same? The same 74 phrases every time: the 49 everyday ones of
Part 6 (../../part-6/ontology/search-check.md) and the 25 words that look for learned snippets.

    python ontology/search_drift.py             asks all of them, saves the titles in searches/, and compares with the time before
    python ontology/search_drift.py --compare   asks nothing, compares every saved time with the first one

Run it before the freeze and after the run that counts. A fingerprint of the pages does not show a change of the search.
"""
import datetime
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import publish

FOLDER = HERE / "searches"


def phrases():
    text = (publish.PART_6 / "search-check.md").read_text(encoding="utf-8")
    rows = [[c.strip() for c in line.strip("|").split("|")] for line in text.splitlines() if line.startswith("|")]
    ours = {r[0]: r[1] for r in rows if len(r) > 2 and r[0] not in ("Set", "Search") and not r[0].startswith(("---", "A:", "B:", "C:"))}
    return {**ours, **{w: None for w in publish.PROBES if w not in ours}}


def ask(phrase):
    found = publish.old.tool("ontology_search", {"user_question": phrase, "search_query": phrase, "max_results": 10})
    return [p["display_name"] for p in found.get("pages") or []]


def compare(one, other):
    same = [q for q in one if one[q] == other.get(q)]
    return f"{len(same)} of {len(one)} searches the same, {sum(sorted(one[q]) == sorted(other.get(q) or []) for q in one) - len(same)} with the same pages in another order, others: {[q for q in one if sorted(one[q]) != sorted(other.get(q) or [])]}"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    saved = sorted(FOLDER.glob("*.json"))
    if "--compare" not in sys.argv:
        words = phrases()
        publish.old.tool("ontology_list_domains", {})        # opens the session before the threads start
        with ThreadPoolExecutor(3) as pool:
            now = dict(zip(words, pool.map(ask, words)))
        publish.save(f"searches/{datetime.datetime.now():%Y%m%d-%H%M%S}.json", now)
        many = [len(v) for v in now.values()]
        places = [min((now[q].index(r) + 1 for r in re.split(" or ", right) if r in now[q]), default=None) for q, right in words.items() if right]
        print(f"{len(now)} searches: {', '.join(f'{many.count(n)} with {n} pages' for n in sorted(set(many)))}. Right page first in {places.count(1)}, found in {sum(p is not None for p in places)} of {len(places)}")
        if saved:
            print("against the time before:", compare(json.loads(saved[-1].read_text(encoding="utf-8")), now))
    saved = sorted(FOLDER.glob("*.json"))
    first = json.loads(saved[0].read_text(encoding="utf-8")) if saved else {}
    for path in saved[1:]:
        print(f"{path.stem} against {saved[0].stem}:", compare(first, json.loads(path.read_text(encoding="utf-8"))))


if __name__ == "__main__":
    main()
