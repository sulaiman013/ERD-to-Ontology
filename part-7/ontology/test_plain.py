"""Does the version for setups without a layer add anything, does it lose more than it says, and does a field name of the layer get through?

    python test_plain.py                  the 40 pages of pages.json
    python test_plain.py --snowflake      also everything that search and open hand to the chatbot in raw_ontology and star_ontology
"""
import json
import re
import sys
from pathlib import Path

from plain import NAMES, plain, words as in_words

HERE = Path(__file__).resolve().parent
PAGES = json.loads((HERE / "pages.json").read_text(encoding="utf-8"))
words = lambda text: re.findall(r"[a-z0-9]+", text.replace("_", " ").lower())
facts = lambda text: set(re.findall(r"\d[\d.,]*\d|\d|\b[A-Z]{2,}\b", text))
names = lambda text: re.findall(r"`|\b\w+_\w+\b|semantic layer|\bthe layer\b", text)
wrong, places, changed = [], 0, 0
for page in PAGES:
    was, log = f"{page['description']}\n\n{page['content']}", []
    now = plain(was, log)
    changed += now != was
    if not now.startswith(page["description"] + "\n\n"):
        wrong.append(f"{page['title']}: the description, which a search shows, is not the same")
    rest = iter(words(was))
    if not all(w in rest for w in words(now)):        # every word of the new text, found one after the other in the old one
        wrong.append(f"{page['title']}: something was added")
    gone = [x[0] for x in log if x[2] != "names"]
    places += len(gone)
    if lost := facts(was) - facts(now) - facts(" ".join(gone)):
        wrong.append(f"{page['title']}: lost without a word: {lost}")
    if len(words(was)) - len(words(now)) > sum(len(words(x)) for x in gone):
        wrong.append(f"{page['title']}: more words are gone than the list says")
    if found := names(now) + names(" ".join([page["title"], *page["synonyms"]])):
        wrong.append(f"{page['title']}: gets through: {found}")
if "--snowflake" in sys.argv:
    sys.path.insert(0, str(HERE.parent / "runner"))
    import door
    import prompts
    book = door.Ontology(door.Sql())
    for who in ("raw_ontology", "star_ontology"):
        for page in PAGES:
            for text in (prompts.search_text(book.search(page["title"], who)[0]), prompts.entry_text(book.open(page["title"], who)[0])):
                if found := names(text):
                    wrong.append(f"{who}, {page['title']}: gets through: {found}")
        if book.search("cover limit", who)[0] != book.search("cover limit", "layer_ontology")[0]:
            wrong.append(f"{who}: the search is another one")
    if "`total_coverage_limit`" not in book.open("Cover limit", "layer_ontology")[0]["definition"]:
        wrong.append("the layer lost its names too")
print("\n".join(wrong) or f"{changed} of {len(PAGES)} pages changed. Nothing added, nothing lost but the {places} places in plain-pages.md, no field name of the layer gets through")
sys.exit(bool(wrong))
