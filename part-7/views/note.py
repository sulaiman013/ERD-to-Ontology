"""Round 4: the plain semantic view with one more sentence, the one on the end of the data. It is the comment of dim_date in the star, word for word.

    python note.py             makes acme_view.insurance_note
    python note.py --check     is it the plain view, but for its name and this sentence?
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import snow

SENTENCE = json.loads((HERE.parent / "descriptions/descriptions.json").read_text(encoding="utf-8"))["dim_date"]["description"].split(". ", 1)[1]
OLD, NEW = "acme_view.insurance", "acme_view.insurance_note"
COMMENT = "The calendar of the first day of the coverage year."        # "It" in the sentence is this calendar


def ddl(view):
    return snow.run(f"SELECT GET_DDL('SEMANTIC_VIEW', '{view}', TRUE)")["rows"][0][0]


def wanted():
    text = ddl(OLD)
    name = text.split("(", 1)[0]
    assert text.count(f"'{COMMENT}'") == 1 and name.upper().count("INSURANCE") == 1
    head = name.replace("INSURANCE", "INSURANCE_NOTE").replace("insurance", "insurance_note")
    return head + text[len(name):].replace(f"'{COMMENT}'", f"'{COMMENT} {SENTENCE}'")


if __name__ == "__main__":
    if "--check" not in sys.argv:
        snow.run(wanted())
    same = ddl(NEW).split() == wanted().split()
    print("the plain view with one more sentence, nothing else" if same else "not the same")
    sys.exit(not same)
