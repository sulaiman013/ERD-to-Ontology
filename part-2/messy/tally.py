import json,collections as C,sys
def load(s):
    mp=json.load(open(f"judge-map/{s}.json")); v=json.load(open(f"judge/verdicts-{s}.json",encoding="utf-8")); assert len(v)==len(mp)==len({x["code"] for x in v})
    return [(mp[x["code"]].split("/")[1],json.load(open(mp[x["code"]],encoding="utf-8")),x["verdict"],x["why"],x["code"]) for x in v]
if __name__=="__main__":
    s=sys.argv[1]; R=load(s); V=["good","asked","no_data","misleading","useless"]
    print("way".ljust(8),*(x.rjust(11) for x in V))
    for w in("bare","plain","helped"):
        c=C.Counter(v for a,_,v,_,_ in R if a==w); print(w.ljust(8),*(str(c[x]).rjust(11) for x in V),"| fine:",c["good"]+c["asked"]+c["no_data"],"of",sum(c.values()))
    kinds=list(dict.fromkeys(d["kind"] for _,d,_,_,_ in sorted(R,key=lambda r:r[1]["id"])))
    for k in kinds: print(k.ljust(9),{w:(lambda c:f'{c["good"]+c["asked"]+c["no_data"]} fine, {c["misleading"]} misleading, {c["useless"]} useless')(C.Counter(v for a,d,v,_,_ in R if a==w and d["kind"]==k)) for w in("bare","plain","helped")})
    print("\nnot fine:")
    for w in("plain","helped"):
        for a,d,v,why,c in sorted(R,key=lambda r:(r[1]["id"],r[1]["run"])):
            if a==w and v in("misleading","useless"): print(" ",w,d["id"],repr(d["line"]),v,"|",why,"|",(d["message"] or "")[:150],"| notes:",[n[:80] for n in (d.get("notes") or [])] if w=="helped" else "")
