"""What the chatbot reads of Fabric's ontology: the entries, the search, and the text of an opened entry. Made from live.json, the words that Fabric gave back.

The shape is that of the ontology on Snowflake: name, kind, definition, formula, and what it is connected with. 45 entries: 10 types, 2 roles, 6 properties
that have a page of their own, 27 rules. Fabric has no search without an AI of Microsoft, so the search is ours, by the rule of all our tables (words.py).
Names of tables, columns and joins are not in here: live.json does not hold them.
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from words import words_of

SHOWN = 10


def spaced(name):
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name)


def first(text):
    return text.split("\n\n", 1)[0]


class Book:
    def __init__(self, words):
        self.words, self.entries, self.index = words, {}, {}
        self.build()

    def title(self, thing):
        return thing.get("title") or spaced(thing["name"])

    def entry(self, thing, kind, definition, near, rest=""):
        name = self.title(thing)
        assert name not in self.entries, name
        self.entries[name] = {"name": name, "fabric": thing["name"], "kind": kind, "summary": first(thing["text"]), "synonyms": thing.get("synonyms", []), "definition": definition, "formula": thing.get("worked_out"), "neighbours": near, "rest": rest}

    def rules_at(self, type_, prop=None):
        return [{"reads": "rule", "name": self.title(r), "summary": first(r["text"])} for r in self.words["rules"] if type_ in r["links"] and (prop is None or prop in r["links"][type_])]

    def build(self):
        types, links, rules = self.words["types"], self.words["relationships"], self.words["rules"]
        by = {t["name"]: t for t in types}
        both = lambda r: " ".join(x for x in (first(r["text"]), r["how_many"]) if x)
        for t in types:
            lines = [f"- {spaced(p['name'])}" + (" (key)" if p["name"] == t["key"] else "") + (f" ({p['unit']})" if p.get("unit") else "") + ": " + p["text"].replace("\n\n", " ").replace("\n", " ") for p in t["properties"]]
            near = [{"reads": r["name"], "name": self.title(by[r["to"]]), "summary": both(r)} for r in links if r["from"] == t["name"]] + [{"reads": r["reads_back"], "name": self.title(by[r["from"]]), "summary": r["how_many"]} for r in links if r["to"] == t["name"]]
            self.entry(t, "entity type", f"{t['text']}\n\nOne {t['name']} is {t['one_is']}.\n\nWhat is recorded of it:\n" + "\n".join(lines), near + self.rules_at(t["name"]), " ".join(lines))
            for p in t["properties"]:
                if p.get("synonyms"):        # "detail" and not Fabric's word "property": in this company a property is an insured building (found by the cold reader)
                    self.entry(p, f"detail of {t['name']}", p["text"], [{"reads": "is recorded of", "name": self.title(t), "summary": first(t["text"])}] + self.rules_at(t["name"], p["name"]))
        for r in links:
            if r.get("synonyms"):
                self.entry(r, f"relationship: {r['from']} {r['name']} {r['to']}", f"{r['text']}\n\n{r['how_many']}", [{"reads": "from", "name": self.title(by[r["from"]]), "summary": ""}, {"reads": "to", "name": self.title(by[r["to"]]), "summary": first(by[r["to"]]["text"])}]
                           + [{"reads": "rule", "name": self.title(x), "summary": first(x["text"])} for x in rules if r["name"] in x.get("link_relationships", [])])
        for r in rules:
            self.entry(r, "rule", r["text"], [{"reads": "is about", "name": self.title(by[t]), "summary": first(by[t]["text"])} for t in r["links"]])
        for name, e in self.entries.items():        # every word of an entry once, with the best place it stands in: name 6, synonym 5, first paragraph 3, the rest 1
            for text, points in ((name + " " + spaced(e["fabric"]), 6), (" ".join(e["synonyms"]), 5), (e["summary"], 3), (e["definition"] + " " + e["rest"], 1)):
                for w in words_of(text):
                    self.index.setdefault(w, {})[name] = max(points, self.index.get(w, {}).get(name, 0))

    def look(self, question):
        """The points of the words that match, rare words count more. A synonym or name that stands in the question as a whole adds a bonus."""
        asked, score = set(words_of(question)), {}
        for w in sorted(asked & set(self.index)):
            for name, points in self.index[w].items():
                score[name] = score.get(name, 0) + points * math.log(1 + 40 / len(self.index[w]))
        for name in score:
            whole = [len(words_of(s)) for s in self.entries[name]["synonyms"] + [name] if words_of(s) and set(words_of(s)) <= asked]
            score[name] += 8 * max(whole, default=0)
        found = sorted(score, key=lambda n: (-round(score[n], 9), n))[:SHOWN]
        return [{k: self.entries[n][k] for k in ("name", "summary", "synonyms")} for n in found]

    def read(self, name):
        return next(({k: v for k, v in e.items() if k not in ("fabric", "rest", "summary", "synonyms")} for n, e in self.entries.items() if n.lower() == name.lower()), None)


def book(path=HERE / "live.json"):
    """The saved words and their hash. The hash is worked out again, so a file that was touched does not get through."""
    import hashlib
    saved = json.loads(Path(path).read_text(encoding="utf-8"))
    mark = hashlib.sha256(json.dumps(saved["words"], ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
    if mark != saved["hash"]:
        raise ValueError("live.json is not what was read from Fabric")
    return Book(saved["words"]), mark
