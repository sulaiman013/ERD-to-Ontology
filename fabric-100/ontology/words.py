"""The rule of the search in my ontology, the same as on Snowflake (../../part-7/ontology/schema.sql), and the rows of its tables.

On Snowflake the rule is a function in the database. A SQL analytics endpoint has no arrays and no functions with regular expressions inside,
so the words of a question are cut here, by the same rule, and the points are added up in T-SQL (search_sql). Nothing else is different.
There is no AI in it, and the same words always bring the same entries.
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from relations import DOMAINS, FORMULAS, READS, RELATIONS

PAGES = json.loads((HERE / "pages.json").read_text(encoding="utf-8"))
HOME = {title: (domain, kind) for domain, kinds in DOMAINS.items() for kind, titles in kinds.items() for title in titles}
NUMBER = {p["title"]: n for n, p in enumerate(PAGES, 1)}
EMPTY = set("a an and are as at be been but by can did do does for from had has have how i if in into is it its me my no not of on or our out so than that the their them there these they this to us was we were what when where which who why will with you your much many any all about get give show tell list one".split())
SHOWN = 10


def one_spelling(word):
    if len(word) > 3 and word.endswith("ies"):
        return word[:-3] + "y"
    return word[:-1] if len(word) > 3 and word.endswith("s") and not word.endswith("ss") else word


def words_of(text):
    """One spelling for a word: small letters, no plural s. Words that carry nothing are left out."""
    return list(dict.fromkeys(one_spelling(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in EMPTY))


def definition(page):
    return f"{page['description']}\n\n{page['content']}"


def rows():
    """Every table of the ontology as {name: (columns with types, rows)}."""
    entries, words, phrases = [], {}, []
    for p in PAGES:
        n, text = NUMBER[p["title"]], definition(p)
        entries.append([n, HOME[p["title"]][0], p["title"], HOME[p["title"]][1], text, text.split("\n\n", 1)[0], json.dumps(p["synonyms"], ensure_ascii=False), FORMULAS.get(p["title"]), "APPROVED"])
        for part, points in ((p["title"], 6), (" ".join(p["synonyms"]), 5), (text.split("\n\n", 1)[0], 3), (text, 1)):
            for w in words_of(part):
                words[w, n] = max(points, words.get((w, n), 0))
        for at, phrase in enumerate([*p["synonyms"], p["title"]], 1):
            own = words_of(phrase)
            phrases += [[n, at, w, len(own)] for w in own]
    return {
        "entries": ("entry_id INT, domain STRING, name STRING, kind STRING, definition STRING, summary STRING, synonyms STRING, formula STRING, status STRING", entries),
        "relationships": ("source_id INT, relationship_type STRING, target_id INT, because STRING", [[NUMBER[a], t, NUMBER[b], why] for a, t, b, why in RELATIONS]),
        "relationship_types": ("relationship_type STRING, reads STRING, reads_back STRING", [[t, *say] for t, say in READS.items()]),
        "words": ("word STRING, entry_id INT, points INT", [[w, n, points] for (w, n), points in sorted(words.items())]),
        "phrases": ("entry_id INT, phrase INT, word STRING, of_words INT", phrases)}


def quoted(text):
    return "'" + text.replace("'", "''") + "'"


def search_sql(question):
    """The points of the words that match, rare words count more. A synonym or name that stands in the question as a whole adds a bonus. None: no word is left."""
    asked = words_of(question)
    if not asked:
        return None
    return f"""WITH asked AS (SELECT word FROM (VALUES {', '.join(f"({quoted(w)})" for w in asked)}) AS list(word)),
rare AS (SELECT word, LOG(1 + 40.0 / COUNT(DISTINCT entry_id)) AS weight FROM acme_ontology.words GROUP BY word),
hits AS (SELECT w.entry_id, SUM(w.points * r.weight) AS score FROM asked AS a JOIN acme_ontology.words AS w ON w.word = a.word JOIN rare AS r ON r.word = a.word GROUP BY w.entry_id),
whole AS (SELECT entry_id, MAX(of_words) * 8 AS bonus FROM (SELECT p.entry_id, p.phrase, p.of_words FROM acme_ontology.phrases AS p JOIN asked AS a ON a.word = p.word GROUP BY p.entry_id, p.phrase, p.of_words HAVING COUNT(*) = p.of_words) AS full_ones GROUP BY entry_id)
SELECT TOP ({SHOWN}) e.name, e.summary, e.synonyms, ROUND(h.score + COALESCE(b.bonus, 0), 9) AS score
FROM hits AS h JOIN acme_ontology.entries AS e ON e.entry_id = h.entry_id LEFT JOIN whole AS b ON b.entry_id = h.entry_id
WHERE e.status = 'APPROVED' ORDER BY score DESC, e.name"""


def open_sql(name):
    return f"SELECT name, kind, definition, formula FROM acme_ontology.entries WHERE LOWER(name) = LOWER({quoted(name)}) AND status = 'APPROVED'"


def neighbours_sql(name):
    """The neighbours of one entry, read from its side."""
    join = "FROM acme_ontology.relationships AS r JOIN acme_ontology.entries AS a ON a.entry_id = r.source_id JOIN acme_ontology.entries AS b ON b.entry_id = r.target_id JOIN acme_ontology.relationship_types AS t ON t.relationship_type = r.relationship_type"
    return f"""SELECT reads, name, summary FROM (
SELECT t.reads, b.name, b.summary {join} WHERE LOWER(a.name) = LOWER({quoted(name)})
UNION ALL
SELECT t.reads_back, a.name, a.summary {join} WHERE LOWER(b.name) = LOWER({quoted(name)})) AS near ORDER BY reads, name"""


def by_hand(question):
    """The same search worked out here in Python, for the tests: the names in order."""
    asked, tables = set(words_of(question)), rows()
    held = {}
    for w, n, points in tables["words"][1]:
        held.setdefault(w, {})[n] = points
    score = {}
    for w in asked & set(held):
        for n, points in held[w].items():
            score[n] = score.get(n, 0) + points * math.log(1 + 40 / len(held[w]))
    whole = {}
    for n, at, w, many in tables["phrases"][1]:
        if w in asked:
            whole[n, at, many] = whole.get((n, at, many), 0) + 1
    for n in score:
        score[n] += max((many * 8 for (m, _, many), found in whole.items() if m == n and found == many), default=0)
    title = {n: t for t, n in NUMBER.items()}
    return [title[n] for n in sorted(score, key=lambda n: (-round(score[n], 9), title[n]))][:SHOWN]
