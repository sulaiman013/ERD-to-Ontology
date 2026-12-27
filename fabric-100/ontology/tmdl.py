"""Turns ../ontology-design/model.yml into the files of a Fabric ontology (new format, TMDL), and reads what Fabric gives back into the same shape.

    parts(model, name)      {path: text}, ready to be sent. <workspace> and <lakehouse> stand for the two ids
    from_definition(back)   the parts of getDefinition -> {"types", "relationships", "rules"} with the words only
    from_tools(e, r)        the answers of list_ontology_entities and list_ontology_rules -> the same shape, without relationships, because no tool lists them

Nothing is worded here. Every text comes from model.yml.
"""
import json
import re
import uuid
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
MODEL = yaml.safe_load((HERE.parent / "ontology-design" / "model.yml").read_text(encoding="utf-8"))
TYPES = {"string": "string", "integer": "int64", "double": "double", "datetime": "dateTime", "boolean": "boolean"}
SOURCE = "LakehouseSource"
NOTES = ("title", "one_is", "how_many", "reads_back", "unit", "worked_out")        # kept as annotations


def tag(*what):
    """A fixed lineage tag for each thing, made of its name, so that sending again changes it in place."""
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "acme-insurance-ontology/" + "/".join(what)))


def name(text):
    return text if re.fullmatch(r"\w+", text) else "'" + text.replace("'", "''") + "'"


def value(text):
    """A text on one line. In quotes when it starts with a quote."""
    assert "\n" not in text
    return '"' + text.replace('"', '""') + '"' if text.startswith('"') or text != text.strip() else text


def said(thing):
    return " ".join(t for t in (thing.get("new"), thing.get("text")) if t)


def spoken(text, tabs):
    """A description: /// lines above the object, an empty line for a new paragraph."""
    return [f"{tabs}/// {line}".rstrip() for line in text.split("\n")] if text else []


def block(key, text, tabs):
    """A long text as the value of a key, between three backticks, one more tab."""
    return [f"{tabs}{key} = ```", *[f"{tabs}\t\t{line}".rstrip() for line in text.split("\n")], f"{tabs}\t\t```"]


def notes(thing, tabs, also=()):
    out = [f"{tabs}synonym {name(s)}" for s in thing.get("synonyms", [])] if not also else []
    out += [f"{tabs}annotation {key} = {value(thing[key])}" for key in NOTES if thing.get(key)]
    return out + ([f"{tabs}annotation also_called = {value('; '.join(also))}"] if also else [])


def short(table):
    return table.split(".")[1]


def parts(model=MODEL, item="acme_insurance_ontology", statement=block):
    out, columns, home = {}, {}, {}
    for t in model["types"]:
        home[short(t["table"])] = t["table"]
        for p in t["properties"]:
            columns.setdefault(short(t["table"]), {})[p["column"]] = TYPES[p["type"]]
    joins = []
    for r in model["relationships"]:
        (many, a), (one, b) = (side.strip().split(".") for side in r["join"].split("="))
        columns[many].setdefault(a, columns[one][b])
        again = any({many, one} == {j[1], j[3]} for j in joins)
        joins.append((r["name"].replace(" ", "_"), many, a, one, b, again))
    for table, found in columns.items():
        lines = [f"table {table}", f"\tlineageTag: {tag('table', table)}", ""]
        for column, kind in found.items():
            lines += [f"\tcolumn {column}", f"\t\tdataType: {kind}", f"\t\tlineageTag: {tag('column', table, column)}", f"\t\tsourceColumn: {column}", ""]
        out[f"tables/{table}.tmdl"] = "\n".join([*lines, f"\tpartition {table} = entity", "\t\tmode: directLake", "\t\tsource", f"\t\t\tentityName: {table}", f"\t\t\tschemaName: {home[table].split('.')[0]}", f"\t\t\texpressionSource: {SOURCE}", ""])
    out["relationships.tmdl"] = "\n".join(f"relationship {j}\n" + ("\tisActive: false\n" if again else "") + f"\tfromColumn: {many}.{a}\n\ttoColumn: {one}.{b}\n" for j, many, a, one, b, again in joins)
    for t in model["types"]:
        table = short(t["table"])
        lines = [*spoken(said(t), ""), f"entity {name(t['name'])}", f"\tlineageTag: {tag('entity', t['name'])}", f"\tbackingTable: {table}", f"\tkeyProperty: {t['key']}", *notes(t, "\t"), ""]
        for p in t["properties"]:
            lines += [*spoken(said(p), "\t"), f"\tproperty {name(p['name'])}", f"\t\tdataType: {TYPES[p['type']]}", f"\t\tlineageTag: {tag('property', t['name'], p['name'])}", *notes(p, "\t\t"), "", "\t\tbackingConfiguration", f"\t\t\tvalueColumn: {table}.{p['column']}", ""]
        out[f"entities/{t['name']}.tmdl"] = "\n".join(lines)
    lines = []
    for r in model["relationships"]:
        lines += [*spoken(said(r), ""), f"entityRelationship {name(r['name'])}", f"\tlineageTag: {tag('link', r['name'])}", f"\tfromEntity: {name(r['from'])}", f"\ttoEntity: {name(r['to'])}", *notes(r, "\t"), "", "\tbackingConfiguration", f"\t\trelationship: {r['name'].replace(' ', '_')}", ""]
    out["entityRelationships.tmdl"] = "\n".join(lines)
    for r in model["rules"]:
        lines = [f"rule {name(r['name'])}", f"\tlineageTag: {tag('rule', r['name'])}", *statement("statement", r["text"], "\t")]
        for entity, wanted in r["links"].items():
            lines += [f"\truleReferencedEntity {name(entity)}", *(["\t\tpropertyScope: specific", *[f"\t\truleReferencedProperty {name(p)}" for p in wanted]] if wanted else [])]
        lines += [f"\truleReferencedRelationship {name(x)}" for x in r.get("link_relationships", [])]
        out[f"rules/{r['name']}.tmdl"] = "\n".join([*lines, *notes(r, "\t", also=r["synonyms"]), ""])
    ref = lambda kind, names: "".join(f"ref {kind} {name(n)}\n" for n in names) + "\n"
    out["model.tmdl"] = "model Model\n\n" + ref("table", columns) + ref("entity", [t["name"] for t in model["types"]]) + "ref namespace default\n\n" + ref("rule", [r["name"] for r in model["rules"]])
    out["namespaces/default.tmdl"] = "namespace default\n\tlineageTag: default\n"
    out["expressions.tmdl"] = f'expression {SOURCE} =\n\t\tlet\n\t\t    Source = AzureStorage.DataLake("https://onelake.dfs.fabric.microsoft.com/<workspace>/<lakehouse>", [HierarchicalNavigation=true])\n\t\tin\n\t\t    Source\n\tlineageTag: {tag("source")}\n'
    out["database.tmdl"] = "database\n\tcompatibilityLevel: 1000000\n"
    out[".platform"] = json.dumps({"$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json", "metadata": {"type": "Ontology", "displayName": item}, "config": {"version": "2.0", "logicalId": "00000000-0000-0000-0000-000000000000"}}, indent=2)
    return out


# ------------------------------------------------------------------ the way back

def unquote(text):
    text = text.strip()
    if len(text) > 1 and text[0] == text[-1] == "'":
        return text[1:-1].replace("''", "'")
    if len(text) > 1 and text[0] == text[-1] == '"':
        return text[1:-1].replace('""', '"')
    return text


def read_blocks(text):
    """The objects of one file: [{"kind", "name", "description", "keys": [(key, value)]}]. Properties and referenced entities are objects of their own, with a depth."""
    out, spoke, lines, i = [], [], text.replace("\r\n", "\n").split("\n"), 0
    owner = lambda depth: next(x for x in reversed(out) if x["depth"] < depth)        # Fabric writes the synonyms and annotations of a type behind its properties, so the depth says whose they are
    while i < len(lines):
        line = lines[i]
        depth, bare = len(line) - len(line.lstrip("\t")), line.strip()
        i += 1
        if not bare:
            continue
        if bare.startswith("///"):
            spoke.append(bare[4:] if bare.startswith("/// ") else bare[3:])
            continue
        long = re.fullmatch(r"(\w+(?: \S+)?) =\s*(```)?", bare)
        if long:        # a long value: the deeper lines that follow
            held, fence = [], long[2]
            while i < len(lines) and (fence and lines[i].strip() != "```" or not fence and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip("\t")) > depth)):
                held.append(lines[i])
                i += 1
            i += bool(fence)
            cut = min((len(h) - len(h.lstrip("\t")) for h in held if h.strip()), default=0)
            text_ = "\n".join(h[cut:] if h.strip() else "" for h in held).strip("\n")
            key, _, what = long[1].partition(" ")
            owner(depth)["keys"].append((key, (what, text_) if what else text_))
            continue
        m = re.match(r"(entityRelationship|entity|property|rule|ruleReferencedEntity|table|column|partition|relationship|expression|model|namespace|database) (?!=)(.+)$", bare)
        if m and not (m[1] == "relationship" and ":" in bare.split(" ")[0]):
            out.append({"kind": m[1], "name": unquote(m[2]), "depth": depth, "description": "\n".join(spoke), "keys": []})
            spoke = []
            continue
        if m := re.match(r"annotation (\S+) = (.*)$", bare):
            owner(depth)["keys"].append(("annotation", (m[1], unquote(m[2]))))
        elif m := re.match(r"(synonym|ruleReferencedProperty|ruleReferencedRelationship) (.*)$", bare):
            owner(depth)["keys"].append((m[1], unquote(m[2])))
        elif m := re.match(r"(\w+): (.*)$", bare):
            owner(depth)["keys"].append((m[1], unquote(m[2])))
    return out


def dressed(thing, found):
    """Adds what stands in annotations and synonyms."""
    keys = dict(v for k, v in found["keys"] if k == "annotation")
    thing.update({k: keys[k] for k in NOTES if k in keys})
    names = [v for k, v in found["keys"] if k == "synonym"] or (keys["also_called"].split("; ") if "also_called" in keys else [])
    return {**thing, **({"synonyms": names} if names else {})}


def from_definition(back):
    order = {kind: [unquote(x) for x in re.findall(rf"^ref {kind} (.+)$", back["model.tmdl"], re.M)] for kind in ("entity", "rule")}
    types, links, rules = {}, [], {}
    one = lambda found, key: next((v for k, v in found["keys"] if k == key), None)
    for path, text in back.items():
        if path.startswith("entities/"):
            entity, *props = read_blocks(text)
            types[entity["name"]] = dressed({"name": entity["name"], "key": one(entity, "keyProperty"), "text": entity["description"]}, entity) | {"properties": [dressed({"name": p["name"], "type": one(p, "dataType"), "text": p["description"]}, p) for p in props if p["kind"] == "property"]}
        elif path.startswith("rules/"):
            rule, *linked = read_blocks(text)
            keys = rule["keys"]
            got = dressed({"name": rule["name"], "text": next((v for k, v in keys if k == "statement"), None), "links": {x["name"]: [v for k, v in x["keys"] if k == "ruleReferencedProperty"] for x in linked}}, {"keys": keys})
            near = [v for k, v in keys if k == "ruleReferencedRelationship"]
            rules[rule["name"]] = {**got, **({"link_relationships": near} if near else {})}
        elif path == "entityRelationships.tmdl":
            links = [dressed({"name": r["name"], "from": one(r, "fromEntity"), "to": one(r, "toEntity"), "text": r["description"]}, r) for r in read_blocks(text)]
    return {"types": [types[n] for n in order["entity"]], "relationships": links, "rules": [rules[n] for n in order["rule"]]}


def from_tools(entities, rules):
    def dress(thing, x):
        keys = {a["name"]: a["value"] for a in x.get("annotations", [])}
        names = x.get("synonyms") or (keys["also_called"].split("; ") if "also_called" in keys else [])
        return {**thing, **{k: keys[k] for k in NOTES if k in keys}, **({"synonyms": names} if names else {})}
    types = [dress({"name": e["name"], "key": e["keyProperties"][0], "text": e.get("description", "")}, e) | {"properties": [dress({"name": p["name"], "type": p["dataType"], "text": p.get("description", "")}, p) for p in e["properties"]]} for e in entities]
    held = [dress({"name": r["name"], "text": r["statement"], "links": {x["entity"]: x.get("properties") or [] for x in r["referencedEntities"]}}, r) | ({"link_relationships": r["referencedRelationships"]} if r.get("referencedRelationships") else {}) for r in rules]
    return {"types": types, "rules": held}


def words_only(model=MODEL):
    """model.yml in the shape of the two functions above, to compare with."""
    keep = lambda x: {"name": x["name"], "text": said(x), **{k: x[k] for k in NOTES if x.get(k)}, **({"synonyms": x["synonyms"]} if x.get("synonyms") else {})}
    return {"types": [{**keep(t), "key": t["key"], "properties": [{**keep(p), "type": TYPES[p["type"]]} for p in t["properties"]]} for t in model["types"]],
            "relationships": [{**keep(r), "from": r["from"], "to": r["to"]} for r in model["relationships"]],
            "rules": [{**keep(r), "links": r["links"], **({"link_relationships": r["link_relationships"]} if r.get("link_relationships") else {})} for r in model["rules"]]}


def differences(wanted, got, parts_=("types", "relationships", "rules")):
    """Every place where a text is another one. The order of things and of properties does not count here."""
    out = []

    def look(where, a, b):
        if isinstance(a, dict) and isinstance(b, dict):
            for k in {**a, **b}:
                look(f"{where}.{k}", a.get(k), b.get(k))
        elif isinstance(a, list) and isinstance(b, list) and all(isinstance(x, dict) for x in a + b):
            left, right = {x["name"]: x for x in a}, {x["name"]: x for x in b}
            for k in {**left, **right}:
                look(f"{where}/{k}", left.get(k), right.get(k))
        elif isinstance(a, list) and isinstance(b, list) and not where.endswith(".synonyms"):
            if sorted(a) != sorted(b):
                out.append((where, a, b))
        elif a != b:
            out.append((where, a, b))
    for part in parts_:
        look(part, wanted[part], got[part])
    return out


if __name__ == "__main__":
    made = parts()
    print(len(made), "files,", sum(map(len, made.values())), "characters")
    print("our own reader gives back what model.yml says:", differences(words_only(), from_definition(made)) or "yes")
