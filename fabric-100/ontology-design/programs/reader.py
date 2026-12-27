"""What our program does with the definition: the entries, the search (rule of words.py), the text of an opened entry. Works on model.yml as it is written."""
import json, math, re, sys
from pathlib import Path
import yaml
sys.dont_write_bytecode = True
P = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(P / "databricks-100/ontology"), str(P / "fabric-100/ontology")]
from plain import plain, words as in_words
from words import words_of
M = yaml.safe_load((P / "fabric-100/ontology-design/model.yml").read_text(encoding="utf-8"))
spaced = lambda name: re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name)
first = lambda text: text.split("\n\n", 1)[0]
def description(x): return " ".join(t for t in (x.get("new"), x.get("text")) if t)
def shown(x): return x.get("title") or spaced(x["name"])
def bare(x): return f"{x['name']}{' (key)' if x.get('is_key') else ''}"
ENTRIES = {}
def entry(x, kind, definition, near, rest=""):
    ENTRIES[shown(x)] = dict(name=shown(x), fabric=x["name"], kind=kind, summary=first(description(x)), synonyms=x.get("synonyms", []), definition=definition, formula=x.get("worked_out"), neighbours=near, rest=rest)
def rule_near(place, prop=None):
    return [dict(reads="rule", name=shown(r), summary=first(description(r))) for r in M["rules"] if place in r.get("links", {}) and (prop is None or prop in r["links"][place])]
def rel_text(r): return " ".join(t for t in (first(description(r)), r["how_many"]) if t)
for t in M["types"]:
    lines = [f"- {spaced(p['name'])}" + (" (key)" if p["name"] == t["key"] else "") + (f" ({p['unit']})" if p.get("unit") else "") + ": " + description(p).replace("\n\n", " ").replace("\n", " ") for p in t["properties"]]
    near = [dict(reads=r["name"], name=r["to"], summary=rel_text(r)) for r in M["relationships"] if r["from"] == t["name"]] + [dict(reads=r["reads_back"], name=r["from"], summary=r["how_many"]) for r in M["relationships"] if r["to"] == t["name"]]
    entry(t, "entity type", description(t) + f"\n\nOne {t['name']} is {t['one_is']}.\n\nWhat is recorded of it:\n" + "\n".join(lines), near + rule_near(t["name"]), " ".join(lines))
    for p in t["properties"]:
        if p.get("synonyms"):
            entry(p, f"property {spaced(p['name'])} of {t['name']}", description(p), [dict(reads="is recorded of", name=shown(t), summary=first(description(t)))] + rule_near(t["name"], p["name"]))
for r in M["relationships"]:
    if r.get("synonyms"):
        entry(r, f"relationship: {r['from']} {r['name']} {r['to']}", description(r) + "\n\n" + r["how_many"], [dict(reads="from", name=r["from"], summary=""), dict(reads="to", name=r["to"], summary=first(description(next(t for t in M["types"] if t["name"] == r["to"]))))] + [dict(reads="rule", name=shown(x), summary=first(description(x))) for x in M["rules"] if r["name"] in x.get("link_relationships", [])])
for r in M["rules"]:
    by = {t["name"]: t for t in M["types"]}
    entry(r, "rule", description(r), [dict(reads="is about", name=shown(by[t]), summary=first(description(by[t]))) for t in r["links"]])
INDEX = {}
for n, e in ENTRIES.items():
    for text, points in ((n + " " + spaced(e["fabric"]), 6), (" ".join(e["synonyms"]), 5), (e["summary"], 3), (e["definition"] + " " + e["rest"], 1)):
        for w in words_of(text): INDEX.setdefault(w, {}).setdefault(n, 0); INDEX[w][n] = max(INDEX[w][n], points)
def search(question):
    asked, score = set(words_of(question)), {}
    for w in asked & set(INDEX):
        for n, p in INDEX[w].items(): score[n] = score.get(n, 0) + p * math.log(1 + 40 / len(INDEX[w]))
    for n in score:
        whole = [len(words_of(s)) for s in ENTRIES[n]["synonyms"] + [n] if words_of(s) and set(words_of(s)) <= asked]
        score[n] += 8 * max(whole, default=0)
    return [ENTRIES[n] for n in sorted(score, key=lambda n: (-round(score[n], 9), n))][:10]
def search_text(found): return "\n".join(f"- {e['name']}" + (f" (also called: {', '.join(e['synonyms'])})" if e["synonyms"] else "") + f". {e['summary']}" for e in found)
def open_text(name, layer=True):
    e = next(v for k, v in ENTRIES.items() if k.lower() == name.lower())
    d, f = (e["definition"], e["formula"]) if layer else (plain(e["definition"]), in_words(e["formula"] or "") or None)
    out = [f"{e['name']} ({e['kind'].lower()})", d] + ([f"How it is worked out: {f}"] if f else [])
    return "\n\n".join(out + ["Connected with:\n" + "\n".join(f"- {n['reads']}: {n['name']}." + (f" {n['summary']}" if n["summary"] else "") for n in e["neighbours"])])
