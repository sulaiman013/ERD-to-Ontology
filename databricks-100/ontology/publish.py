"""Brings the 40 pages of Part 7 into Unity Ontology with the publishing tool of Part 6, checks them, and looks whether the ontology has learned anything by itself.

    python ontology/publish.py --before     saves what is live now in before.json, and says which pages differ from pages.json
    python ontology/publish.py              updates only what differs, then checks all 40
    python ontology/publish.py --check      only reads back and compares, word for word
    python ontology/publish.py --learned    searches with 25 fixed words and saves the snippets that come back in learned/

The tool of Part 6 is used as it is and nothing in its folder is written: its two notebooks (which page has which id) are copied to a temporary folder.
No id is saved here.
"""
import datetime
import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PART_6 = HERE.parent.parent / "part-6" / "ontology"
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE.parent), str(PART_6)]
import dbx

old = dbx.part_6("ontology/publish")
_box = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
for name in ("published.json", "publish_state.json"):
    shutil.copy(PART_6 / name, _box.name)
old.PAGES, old.PUBLISHED, old.STATE = HERE / "pages.json", Path(_box.name) / "published.json", Path(_box.name) / "publish_state.json"
# The same words as in Part 6.
PROBES = ("premium", "loss ratio", "total loss", "claim", "open claim", "policy", "policy holder", "agent", "catastrophe", "coverage limit", "coverage year", "reserve", "payment", "expense", "city", "state", "renewal", "person",
          "how tables are joined", "acme_star", "acme_raw", "fact_claim", "fact_coverage_year", "dim_policy", "data quality")


def save(name, data):
    (HERE / name).parent.mkdir(exist_ok=True)
    (HERE / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def live():
    """What stands in the workspace, page by page, without the ids."""
    out = []
    for title, name in old.load(old.PUBLISHED, {}).items():
        page = old.rest("GET", "/api/2.0/knowledge/" + name)
        out.append({"title": page["display_name"], "synonyms": page.get("synonyms") or [], "description": page.get("description"), "content": page.get("body"), "state": page.get("state")})
    return out


def before():
    if (HERE / "before.json").exists():
        sys.exit("before.json is already there and is kept.")
    pages, wanted = live(), {p["title"]: p for p in old.load(old.PAGES, [])}
    save("before.json", pages)
    there = {p["title"]: p for p in pages}
    parts = lambda p: (p["description"].strip(), p["content"].strip(), sorted(p["synonyms"]))
    print(f"{len(pages)} pages saved. Different from pages.json: {[t for t in wanted if t not in there or parts(there[t]) != parts(wanted[t]) or there[t]['state'] != 'PUBLISHED']}, not in pages.json: {sorted(set(there) - set(wanted))}")


def learned():
    """There is no list of everything the ontology has learned, so this is a sample."""
    notes, titles = {}, set()
    for word in PROBES:
        found = old.tool("ontology_search", {"user_question": word, "search_query": word, "max_results": 10})
        titles |= {p.get("display_name") for p in found.get("pages") or []}
        for s in found.get("snippets") or []:
            notes[s.get("text")] = {"headline": s.get("headline"), "text": s.get("text"), "source": (s.get("source") or {}).get("asset_name")}
    save(f"learned/{datetime.datetime.now():%Y%m%d-%H%M%S}.json", {"words": PROBES, "pages found": len(titles), "snippets": list(notes.values())})
    print(f"{len(titles)} different pages and {len(notes)} learned snippets for {len(PROBES)} words")
    return notes


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--before" in sys.argv:
        before()
    elif "--learned" in sys.argv:
        learned()
    else:
        if "--check" not in sys.argv:
            old.publish()
        sys.exit(0 if old.check() else 1)
