"""Does the search find the right page? The same 49 everyday phrases as in Part 6 (../../part-6/ontology/search-check.md).

    python check_search.py            one line per set: right page first, in the first three, among the ten
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import snow

text = (Path(__file__).resolve().parents[2] / "part-6" / "ontology" / "search-check.md").read_text(encoding="utf-8")
for part in re.split(r"\n## ", text)[1:]:
    rows = [[c.strip() for c in line.strip("|").split("|")] for line in part.splitlines() if line.startswith("|")][2:]
    if not rows:
        continue
    places = []
    for phrase, right, *_ in rows:
        found = [r[0] for r in snow.run("SELECT name FROM TABLE(acme_ontology.search(%s)) ORDER BY score DESC, name LIMIT 10", (phrase,))["rows"]]
        fair = right.split(" or ")
        place = min((found.index(f) + 1 for f in fair if f in found), default=None)
        places.append(place)
        if "-v" in sys.argv and place != 1:
            print("   ", phrase, "->", place, "| wanted", right, "| got", found[:3])
    count = lambda most: sum(p is not None and p <= most for p in places)
    print(f"{part.splitlines()[0]}: {count(1)} first, {count(3)} in the first three, {count(10)} among the ten, of {len(places)}")
