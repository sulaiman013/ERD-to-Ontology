"""What does a chatbot on Databricks read when it opens a page, against what it reads on Snowflake? All 40 pages, letter for letter, live, nothing from the kept results.

    python ontology/test_pages.py

The other side is made here with the files of Part 7 themselves: its pages.json and its plain.py, not our copies.
On Snowflake an entry begins with the one-line description. Databricks gives the text of a page without it, the description stands in the search.
"""
import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PART_7 = HERE.parent.parent / "part-7" / "ontology"
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE.parent / "runner"), str(HERE.parent)]
import common
import door
import prompts

spec = importlib.util.spec_from_file_location("plain_of_part_7", PART_7 / "plain.py")
theirs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(theirs)
NAMES = re.compile(r"`|\b\w+_\w+\b|semantic layer|\bthe layer\b")        # the same test as in ../../part-7/ontology/test_plain.py


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    pages, wrong, changed = json.loads((PART_7 / "pages.json").read_text(encoding="utf-8")), [], 0
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as box:
        common.PLACES["home"] = Path(box)
        book = door.Ontology(door.Sql(stamp={}))
        if set(book.ids) != {p["title"] for p in pages}:
            wrong.append("the pages in the workspace have other names")
        for p in pages:
            title, head = p["title"], p["description"] + "\n\n"
            for who in ("raw_ontology", "star_ontology", "layer_ontology", "view_from_ontology"):
                on_snowflake = head + p["content"]
                if who in common.WITHOUT_LAYER:
                    on_snowflake = theirs.plain(on_snowflake)
                here = book.open(title, who)[0]
                if head + here["definition"].strip() != on_snowflake.strip():
                    wrong.append(f"{who}, {title}: another text")
                if who in common.WITHOUT_LAYER:
                    changed += here["definition"].strip() != p["content"].strip()
                    if found := NAMES.findall(prompts.entry_text(here) + "\n" + prompts.search_text(book.search(title, who)[0])):
                        wrong.append(f"{who}, {title}: gets through: {found}")
            if book.search(title, "raw_ontology")[0] != book.search(title, "layer_ontology")[0]:
                wrong.append(f"{title}: the search is another one")
    print("\n".join(wrong) or f"{len(pages)} pages in 4 setups read the same as on Snowflake, letter for letter. {changed // 2} of them change without a layer, and no field name gets through, neither in a page nor in a search")
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main())
