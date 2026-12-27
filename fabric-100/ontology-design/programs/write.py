"""Writes model.yml and pages-to-ontology.csv."""
import csv, re
from collections import Counter
import yaml
from gen import *

class Text(str): pass
yaml.SafeDumper.add_representer(Text, lambda d, v: d.represent_scalar("tag:yaml.org,2002:str", str(v), style="|" if "\n" in v else None))
class Flow(list): pass
yaml.SafeDumper.add_representer(Flow, lambda d, v: d.represent_sequence("tag:yaml.org,2002:seq", list(v), flow_style=True))
def dress(x):
    if isinstance(x, dict): return {k: dress(v) for k, v in x.items()}
    if isinstance(x, list): return Flow(x) if all(isinstance(i, str) for i in x) else [dress(i) for i in x]
    return Text(x) if isinstance(x, str) else x
HEAD = """# The ontology of ACME, a made-up property insurer, for Microsoft Fabric (Fabric IQ ontology, new experience, generation 2, TMDL).
# Design of 2026-12-27. The reasons stand in DESIGN.md, every statement of the 40 pages with its place in pages-to-ontology.csv, the proofs in checks.sql.
#
# How to read it
#   text         the words of the 40 pages, letter for letter
#   synonyms     the synonyms of the page
#   everything else is NEW, because an ontology in Fabric needs it: new, one_is, how_many, reads_back, unit, key, type, column, join, links, worked_out
#
# How a program turns it into TMDL
#   description (/// lines)        new and text, joined by a space. In a rule: statement = text
#   synonym                        synonyms of types, properties and relationships
#   annotation                     title, one_is, how_many, reads_back, unit, worked_out, and for a rule also_called = its synonyms, joined by "; " (Fabric does not give back the synonyms of a rule)
#   dataType                       string, integer = int64, double, datetime = dateTime, boolean
#   table, column, key, join       table with a directLake partition, backingTable, valueColumn, keyProperty, one relationship in relationships.tmdl for each join (left side: many, right side: one).
#                                  A column of a join that is no property has the type of the column it points to. Policy and Person have two joins: the second one gets isActive: false
#   links, link_relationships      ruleReferencedEntity with ruleReferencedProperty, ruleReferencedRelationship
#   title                          the title of the page, where the name in Fabric is another one. The chatbot sees the title
# The chatbot never sees table, column, join or helper_tables, on any ground.

"""
def sections(m):
    parts = [HEAD]
    say = {"helper_tables": "# ---- One table for each type, written by Spark as a managed Delta table (CREATE OR REPLACE TABLE <name> USING DELTA AS <sql>). The star is only read.\n# Place and Catastrophe need none, they read the star as it is.\n",
           "types": "# ---- The things: 10 entity types with 39 properties\n", "relationships": "# ---- How the things hang together: 10 relationships, one path between any two types\n", "rules": "# ---- What holds: 27 rules. Fabric keeps them as text and never runs them\n"}
    for k, v in m.items():
        body = yaml.safe_dump({k: dress(v)}, sort_keys=False, allow_unicode=True, width=100000, default_flow_style=False)
        body = re.sub(r"\n- name:", r"\n\n- name:", body) if isinstance(v, list) else body
        parts.append(say.get(k, "") + body + "\n")
    return "".join(parts)

def statements(text):
    out = []
    for line in text.split("\n"):
        out += cut(line)[1]
    return out
HOME = {}
for t in TYPES:
    if t.get("page"): HOME[t["page"]] = ("type", t["name"], "description")
    for p in t["properties"]:
        if p["page"]: HOME[p["page"]] = ("property", f"{t['name']}.{p['name']}", "description")
for r in RELS:
    if r.get("page"): HOME[r["page"]] = ("relationship", r["name"], "description")
for n, (name, *_ ) in RULES.items(): HOME[n] = ("rule", name, "statement")
KIND = lambda place: "relationship" if place in [r["name"] for r in RELS] else "property"

def rows(m):
    out = []
    add = lambda **r: out.append({k: r.get(k, "") for k in COLUMNS})
    for n, page in PAGE.items():
        kind, place, field = HOME[n]
        same = place.split(".")[-1].lower() == page["title"].lower()
        add(origin="page", page=n, title=page["title"], part="title", number="", statement=page["title"], kind=kind, place=place, field="name" if same else "annotation title", moved="no", changed_words="none", on_raw_and_star="same")
        add(origin="page", page=n, title=page["title"], part="synonyms", number=len(page["synonyms"]), statement="; ".join(page["synonyms"]), kind=kind, place=place, field="annotation also_called" if kind == "rule" else "synonym", moved="no", changed_words="none", on_raw_and_star="same")
        at = 0
        for part, text in (("description", page["description"]), ("content", page["content"])):
            for s in statements(text):
                at += 1
                there = MOVED.get((n, s))
                log = []; left = plain(s, log)
                add(origin="page", page=n, title=page["title"], part=part, number=at, statement=s, kind=KIND(there) if there else kind, place=there or place, field="description" if there else field, moved="yes" if there else "no",
                    changed_words="none", on_raw_and_star="same" if left == s else "taken out" if not left else {"names": "field names in plain words", "shorter": "shorter, without the field names"}[log[-1][2]])
    for kind, items in (("type", m["types"]), ("relationship", m["relationships"]), ("rule", m["rules"])):
        for e in items:
            for x, place, k in [(e, e["name"], kind)] + [(p, f"{e['name']}.{p['name']}", "property") for p in e.get("properties", [])]:
                for f in ("new", "one_is", "how_many", "reads_back", "unit", "worked_out", "key", "join"):
                    if x.get(f): add(origin="new", part=f, statement=x[f], kind=k, place=place, field={"new": "description", "key": "keyProperty", "join": "binding"}.get(f, "annotation " + f))
                if x.get("column"): add(origin="new", part="column", statement=f"{e['table']}.{x['column']} as {x['type']}", kind=k, place=place, field="binding")
                if k == "rule": add(origin="new", part="links", statement="; ".join([t + (" (" + ", ".join(ps) + ")" if ps else "") for t, ps in x["links"].items()] + x.get("link_relationships", [])), kind=k, place=place, field="references")
    return out
COLUMNS = ["origin", "page", "title", "part", "number", "statement", "kind", "place", "field", "moved", "changed_words", "on_raw_and_star"]
if __name__ == "__main__":
    m = model(); OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "model.yml").write_text(sections(m), encoding="utf-8", newline="\n")
    R = rows(m)
    with open(OUT / "pages-to-ontology.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, COLUMNS); w.writeheader(); w.writerows(R)
    print(Counter((r["origin"], r["part"]) for r in R)); print(len(R))
