"""Proofs on the finished files, not on the generator."""
import csv, json, re
from collections import Counter
from reader import *
from plain import END, plain
from relations import RELATIONS
PAGES=json.loads((P/"databricks-100/ontology/pages.json").read_text(encoding="utf-8"))
def stm(text):
    out=[]
    for l in text.split("\n"):
        l=re.sub(r"^(- |\d\. )","",l)
        out+=END.split(l) if l else []
    return out
els=[(k,e) for k in ("types","relationships","rules") for e in M[k]]
els+=[("property",dict(p,owner=t["name"])) for t in M["types"] for p in t["properties"]]
a=Counter(s for p in PAGES for s in stm(p["description"]+"\n\n"+p["content"]))
b=Counter(s for _,e in els for s in stm(e.get("text","")))
print("statements in pages",sum(a.values()),"in the ontology",sum(b.values()),"equal, letter for letter and as often:",a==b, (a-b),(b-a))
def pl(texts): return Counter(s for t in texts for s in stm(plain(t)))
print("same after plain.py:", pl([p["description"]+"\n\n"+p["content"] for p in PAGES])==pl([e["text"] for _,e in els if e.get("text")]))
print("synonyms equal:", Counter(s for p in PAGES for s in p["synonyms"])==Counter(s for _,e in els for s in e.get("synonyms",[])), sum(len(p["synonyms"]) for p in PAGES))
new=[(k,e.get("owner","")+"."+e["name"],f,e[f]) for k,e in els for f in ("new","one_is","how_many","reads_back","unit") if e.get(f)]
bad=[n for n in new if re.search(r"[`_\u2013\u2014]|\bdim\b|\bfact\b|table|column|\blayer\b|acme",n[3])]
print("new texts",len(new),"with names of tables or a dash:",bad)
size=lambda t: len(t)
print("letters of the pages",sum(len(p["title"])+len(p["description"])+len(p["content"])+sum(map(len,p["synonyms"])) for p in PAGES),"letters new",sum(len(n[3]) for n in new), Counter(n[2] for n in new))
print("longest description or statement",max((len(description(e)),e["name"]) for _,e in els),"most synonyms",max(len(e.get("synonyms",[])) for _,e in els),"longest synonym",max(len(s) for _,e in els for s in e.get("synonyms",[])), "longest also_called", max(len("; ".join(e.get("synonyms",[]))) for k,e in els if k=="rules"))
names=Counter(e["name"].lower() for k,e in els if k!="property"); print("names twice:",[n for n,c in names.items() if c>1])
typ={}
for k,e in els:
    if k=="property": typ.setdefault(e["name"],set()).add(e["type"])
print("same property name, other type:",[n for n,t in typ.items() if len(t)>1], "used twice:",[n for n,c in Counter(e["name"] for k,e in els if k=="property").items() if c>1])
print("rule names safe:",all(re.fullmatch(r"[A-Za-z0-9 ]+",r["name"]) for r in M["rules"]))
# the 55 links of the pages
where={}
for k,e in els:
    where[(e.get("title") or spaced(e["name"])).lower()]=(k,e)
def touches(k,e):
    if k=="types": return {e["name"]}
    if k=="property": return {e["owner"]}
    if k=="relationships": return {e["from"],e["to"]}
    return set(e["links"])|{x for r in e.get("link_relationships",[]) for q in M["relationships"] if q["name"]==r for x in (q["from"],q["to"])}
lost=[(x,t,y) for x,t,y,_ in RELATIONS if not touches(*where[x.lower()])&touches(*where[y.lower()])]
print("links of the pages",len(RELATIONS),"whose two ends do not meet at a type:",lost)
for f in ("model.yml","pages-to-ontology.csv","DESIGN.md","checks.sql"):
    q=P/"fabric-100/ontology-design"/f
    if q.exists():
        t=q.read_text(encoding="utf-8-sig"); print(f,len(t),"dashes:",len(re.findall("[\u2013\u2014]",t)))
