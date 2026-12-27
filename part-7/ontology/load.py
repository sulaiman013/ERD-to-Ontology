"""Puts the 40 pages and their relationships into Snowflake tables: my ontology.

    python load.py             builds the schema acme_ontology from pages.json and relations.py
    python load.py --check     only checks: is everything in the tables word for word, does every relationship have its sentence, does the search find things
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import snow
from relations import DOMAINS, FORMULAS, READS, RELATIONS

PAGES = json.loads((HERE / "pages.json").read_text(encoding="utf-8"))
HOME = {title: (domain, kind) for domain, kinds in DOMAINS.items() for kind, titles in kinds.items() for title in titles}
NUMBER = {p["title"]: n for n, p in enumerate(PAGES, 1)}


def definition(page):
    return f"{page['description']}\n\n{page['content']}"


def statements():
    """schema.sql, cut at the semicolons that end a statement: those at the end of a line."""
    text = "\n".join(line for line in (HERE / "schema.sql").read_text(encoding="utf-8").splitlines() if not line.startswith("--"))
    return [s.strip() for s in re.split(r";\s*\n", text + "\n") if s.strip()]


def many(table, columns, rows, select=None):
    marks = ", ".join(["(" + ", ".join(["%s"] * len(columns)) + ")"] * len(rows))
    snow.run(f"INSERT INTO acme_ontology.{table} ({', '.join(columns)}) SELECT {select or '*'} FROM VALUES {marks}", [v for row in rows for v in row])


def load():
    for statement in statements():
        snow.run(statement)
    many("entries", ["entry_id", "domain", "name", "kind", "definition", "synonyms", "formula", "status"],
         [(NUMBER[p["title"]], *HOME[p["title"]][:1], p["title"], HOME[p["title"]][1], definition(p), json.dumps(p["synonyms"]), FORMULAS.get(p["title"]), "APPROVED") for p in PAGES],
         "column1, column2, column3, column4, column5, PARSE_JSON(column6)::ARRAY, column7, column8")
    many("relationships", ["source_id", "relationship_type", "target_id", "because"], [(NUMBER[a], t, NUMBER[b], why) for a, t, b, why in RELATIONS])
    many("relationship_types", ["relationship_type", "reads", "reads_back"], [(t, *words) for t, words in READS.items()])
    snow.run("""INSERT INTO acme_ontology.words
        SELECT w.value::STRING, entry_id, MAX(points) FROM (
          SELECT entry_id, name AS words, 6 AS points FROM acme_ontology.entries
          UNION ALL SELECT entry_id, ARRAY_TO_STRING(synonyms, ' '), 5 FROM acme_ontology.entries
          UNION ALL SELECT entry_id, SPLIT_PART(definition, '\\n\\n', 1), 3 FROM acme_ontology.entries
          UNION ALL SELECT entry_id, definition, 1 FROM acme_ontology.entries) AS parts, LATERAL FLATTEN(acme_ontology.words_of(parts.words)) AS w
        GROUP BY 1, 2""")


def check():
    wrong = []
    if set(HOME) != set(NUMBER):
        wrong.append(f"kind and domain do not fit the pages: {set(HOME) ^ set(NUMBER)}")
    by_title = {p["title"]: definition(p) for p in PAGES}
    for a, kind, b, why in RELATIONS:
        if kind not in READS or a == b or not (why in by_title[a] or why in by_title[b]):
            wrong.append(f"no page says so: {a} {kind} {b}: {why}")
    if len({r[:3] for r in RELATIONS}) != len(RELATIONS):
        wrong.append("a relationship is there twice")
    alone = set(NUMBER) - {x for r in RELATIONS for x in (r[0], r[2])}
    if alone:
        wrong.append(f"without a neighbour: {alone}")
    rows = snow.sql("SELECT entry_id, domain, name, kind, definition, TO_JSON(synonyms) AS synonyms, formula, status FROM acme_ontology.entries ORDER BY entry_id")
    mine = [{"entry_id": NUMBER[p["title"]], "domain": HOME[p["title"]][0], "name": p["title"], "kind": HOME[p["title"]][1], "definition": definition(p), "synonyms": p["synonyms"], "formula": FORMULAS.get(p["title"]), "status": "APPROVED"} for p in PAGES]
    if [{**r, "synonyms": json.loads(r["synonyms"])} for r in rows] != mine:
        wrong.append("the entries in Snowflake are not word for word the pages")
    if snow.run("SELECT COUNT(*) FROM acme_ontology.relationships")["rows"] != [[len(RELATIONS)]]:
        wrong.append("the relationships in Snowflake are not those of relations.py")
    first = lambda text: [r[0] for r in snow.run("SELECT name FROM TABLE(acme_ontology.search(%s)) ORDER BY score DESC, name LIMIT 1", (text,))["rows"]]
    lost = [t for t in NUMBER if first(t) != [t]]
    if lost:
        wrong.append(f"not found first by their own name: {lost}")
    return wrong


if __name__ == "__main__":
    if "--check" not in sys.argv:
        load()
    problems = check()
    print(f"{len(PAGES)} entries in {len(DOMAINS)} domains, {len(RELATIONS)} relationships, all backed by a sentence" if not problems else "\n".join(map(str, problems)))
    sys.exit(1 if problems else 0)
