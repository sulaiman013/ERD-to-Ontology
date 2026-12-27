import re, importlib
from reader import *
import words as W
t=(P/"fabric-100/ontology-design/checks.sql").read_text(encoding="utf-8")
qs=re.findall(r"^-- (Q\d\d) [^.]*\. (.*?)\s+needs: (.*?)\s+good:",t,flags=re.M)
new=old=0; titles={n.lower():n for n in ENTRIES}
def known(needs, names):
    s=needs.lower(); return [n for n in names if n.lower() in s or n.lower().split(" (")[0] in re.split(r", (?!which|this|none|retention)",s)]
score={"new":[0,0,0],"old":[0,0,0]}
for q,text,needs in qs:
    a=[e["name"] for e in search(text)]; b=W.by_hand(text)
    ka=known(needs,ENTRIES); kb=known(needs,W.NUMBER)
    for k,found,want in (("new",a,ka),("old",b,kb)):
        at=[found.index(x) for x in want if x in found]
        m=min(at) if at else 99
        score[k][0]+=m==0; score[k][1]+=m<3; score[k][2]+=m<10
    print(q,ka,"|",a[:3],"|",b[:3])
print(len(qs),score)
