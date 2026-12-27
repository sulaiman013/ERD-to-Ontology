"""Sends the ontology to Fabric, reads it back in both ways, compares every text with model.yml, and saves what the run uses.

    python ontology/live.py --trial A      Policy, Coverage Year, "belongs to policy", the rule Active policy. Made, read, compared, removed
    python ontology/live.py --trial B      Person and Policy with two relationships between the same two types. Made, read, compared, removed
    python ontology/live.py --make         the real one, acme_insurance_ontology. As late as possible, because an Eventhouse comes with it
    python ontology/live.py --read         getDefinition and the two listing tools, compares letter for letter, saves live.json with date and hash
    python ontology/live.py --state        is the live one still the saved one? And what do the items beside it do?
    python ontology/live.py --remove       deletes the real one. The Eventhouse, its database and the empty graph go with it

ask_ontology is never called: an AI of Microsoft runs in it. The listing tools and getDefinition only read.
"""
import base64
import copy
import datetime
import hashlib
import json
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import fabric
import tmdl

ITEM, LIVE = "acme_insurance_ontology", HERE / "live.json"
READ_ONLY = ("list_ontology_entities", "list_ontology_rules")


def where(tail=""):
    return f"{fabric.FABRIC}workspaces/{fabric.workspace()}/ontologies{tail}"


def find(item):
    return next((o["id"] for o in fabric.call("GET", where())[0]["value"] if o["displayName"] == item), None)


def package(files):
    fill = lambda t: t.replace("<workspace>", fabric.workspace()).replace("<lakehouse>", fabric.item(fabric.LAKEHOUSE, "Lakehouse"))
    return {"parts": [{"path": p, "payloadType": "InlineBase64", "payload": base64.b64encode(fill(t).encode("utf-8")).decode()} for p, t in files.items()]}


def send(item, files, about):
    start, there = time.time(), find(item)
    if there:
        fabric.operation(fabric.call("POST", where(f"/{there}/updateDefinition"), {"definition": package(files)}))
    else:
        fabric.operation(fabric.call("POST", where(), {"displayName": item, "description": about, "definition": package(files)}, tries=(None,)))
    return round(time.time() - start, 1)


def definition(item):
    start = time.time()
    got = fabric.operation(fabric.call("POST", where(f"/{find(item)}/getDefinition"), {}), pause=0.5)
    return {p["path"]: base64.b64decode(p["payload"]).decode("utf-8").replace("\r\n", "\n") for p in got["definition"]["parts"]}, round(time.time() - start, 1)


def tool(item, name, arguments):
    """One call of a listing tool of the ontology's own server."""
    if name not in READ_ONLY:
        raise ValueError(f"{name} is not a tool that only reads")
    ask = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": arguments}}
    raw = fabric.call("POST", f"{fabric.FABRIC}mcp/dataPlane/workspaces/{fabric.workspace()}/items/{find(item)}/ontologyEndpoint", ask, raw=True, headers={"Accept": "application/json, text/event-stream"})[0].decode("utf-8")
    answer = json.loads(([line[5:] for line in raw.splitlines() if line.startswith("data:")] or [raw])[-1])
    if "result" not in answer:
        raise fabric.FabricError(json.dumps(answer)[:500])
    answer = answer["result"]
    if answer.get("isError"):
        raise fabric.FabricError(json.dumps(answer)[:500])
    return answer["structuredContent"]["values"] if "structuredContent" in answer else json.loads(answer["content"][0]["text"])["values"]


def remove(item):
    there = find(item)
    if there:
        fabric.call("DELETE", where(f"/{there}"))
    for _ in range(12):
        left = [i["displayName"].split("_eh_")[0].split("_graph_")[0] + "." + i["type"] for i in fabric.call("GET", f"{fabric.FABRIC}workspaces/{fabric.workspace()}/items")[0]["value"] if i["displayName"].startswith(item)]
        if not left:
            return "removed, with everything that came with it"
        time.sleep(5)
    return f"still there: {left}"


def show(found, most=12):
    for place, a, b in found[:most]:
        print("  OTHER", place, "\n     sent:", repr(a)[:230], "\n     back:", repr(b)[:230])


def trial(which):
    model = copy.deepcopy(tmdl.MODEL)
    keep = ("Policy", "Coverage Year") if which == "A" else ("Person", "Policy")
    model["types"] = [t for t in model["types"] if t["name"] in keep]
    model["relationships"] = [r for r in model["relationships"] if r["from"] in keep and r["to"] in keep]
    model["rules"] = [r for r in model["rules"] if which == "A" and r["name"] == "Active policy"]
    for r in model["rules"]:
        r["links"] = {k: v for k, v in r["links"].items() if k in keep}
        r["link_relationships"] = [x for x in r.get("link_relationships", []) if x in [y["name"] for y in model["relationships"]]]
    item = f"acme_trial_{which}"
    print(f"trial {which}: {[t['name'] for t in model['types']]}, {[r['name'] for r in model['relationships']]}, {[r['name'] for r in model['rules']]}")
    try:
        print("  made in", send(item, tmdl.parts(model, item), "A trial with made-up data."), "s")
    except fabric.FabricError as error:
        print("  REFUSED:", str(error)[:1500])
        return print(" ", remove(item))
    try:
        back, seconds = definition(item)
        (HERE / "trial").mkdir(exist_ok=True)
        (HERE / "trial" / f"trial-{which}.tmdl").write_text(fabric.clean("\n\n".join(f"==== {p}\n{t.strip()}" for p, t in sorted(back.items()))), encoding="utf-8", newline="\n")
        wanted = tmdl.words_only(model)
        found = tmdl.differences(wanted, tmdl.from_definition(back))
        print(f"  getDefinition {seconds} s: {'letter for letter the same' if not found else f'{len(found)} differences'}")
        show(found)
        start = time.time()
        tools = tmdl.from_tools(tool(item, "list_ontology_entities", {}), tool(item, "list_ontology_rules", {}))
        print("  the listing tool also shows columns that are no properties:", without_columns(tools, tmdl.from_definition(back)))
        found = tmdl.differences(wanted, tools, ("types", "rules"))
        print(f"  the two listing tools {time.time() - start:.1f} s: {'letter for letter the same' if not found else f'{len(found)} differences'}")
        show(found)
    finally:
        print(" ", remove(item))


def without_columns(tools, whole):
    """list_ontology_entities also names columns that only serve a join, as if they were properties. They stand in no definition, so they go. Says which."""
    mine, gone = {t["name"]: {p["name"] for p in t["properties"]} for t in whole["types"]}, []
    for t in tools["types"]:
        gone += [f"{t['name']}.{p['name']}" for p in t["properties"] if p["name"] not in mine[t["name"]]]
        t["properties"] = [p for p in t["properties"] if p["name"] in mine[t["name"]]]
    return gone


def digest(words):
    return hashlib.sha256(json.dumps(words, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def fetch():
    """The words of the live ontology. Types and rules from the two listing tools, relationships and the order of things from getDefinition."""
    back, _ = definition(ITEM)
    whole = tmdl.from_definition(back)
    tools = tmdl.from_tools(tool(ITEM, "list_ontology_entities", {}), tool(ITEM, "list_ontology_rules", {}))
    print("columns that are no properties, left out:", without_columns(tools, whole))
    both = tmdl.differences(whole, tools, ("types", "rules"))
    types, rules = ({x["name"]: x for x in tools[k]} for k in ("types", "rules"))
    order = lambda t: {**types[t["name"]], "properties": [next(p for p in types[t["name"]]["properties"] if p["name"] == q["name"]) for q in t["properties"]]}
    return {"types": [order(t) for t in whole["types"]], "relationships": whole["relationships"], "rules": [rules[r["name"]] for r in whole["rules"]]}, both, back


def read():
    words, both, back = fetch()
    found = tmdl.differences(tmdl.words_only(), words)
    print(f"{len(words['types'])} types, {sum(len(t['properties']) for t in words['types'])} properties, {len(words['relationships'])} relationships, {len(words['rules'])} rules")
    print("the listing tools against getDefinition:", "the same" if not both else f"{len(both)} differences")
    show(both)
    print("against model.yml:", "letter for letter the same" if not found else f"{len(found)} differences")
    show(found)
    LIVE.write_text(json.dumps({"read": datetime.datetime.now().isoformat(timespec="seconds"), "from": "list_ontology_entities, list_ontology_rules, and getDefinition for the relationships and the order", "hash": digest(words), "words": words}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    (HERE / "given-back.tmdl").write_text(fabric.clean("\n\n".join(f"==== {p}\n{t.strip()}" for p, t in sorted(back.items()))) + "\n", encoding="utf-8", newline="\n")
    return 1 if found or both else 0


def state():
    items = [i for i in fabric.call("GET", f"{fabric.FABRIC}workspaces/{fabric.workspace()}/items")[0]["value"] if i["displayName"].startswith(ITEM)]
    print("items:", [i["type"] for i in items] or "none")
    if find(ITEM) and LIVE.exists():
        print("the live one is the saved one:", digest(fetch()[0]) == json.loads(LIVE.read_text(encoding="utf-8"))["hash"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--trial" in sys.argv:
        trial(sys.argv[sys.argv.index("--trial") + 1])
    elif "--make" in sys.argv:
        print("sent in", send(ITEM, tmdl.parts(item=ITEM), tmdl.MODEL["ontology"]["description"]), "s")
    elif "--read" in sys.argv:
        sys.exit(read())
    elif "--state" in sys.argv:
        state()
    elif "--remove" in sys.argv:
        print(remove(ITEM))
    else:
        print(__doc__)
