"""Writes what the chatbot sees at each of the four levels, from context/model.json. Nobody edits the result by hand.

    python build_context.py                 also asks the open model which columns hold no values
    python build_context.py --keep-empty    uses the saved list, for when the model is closed

Writes context/model.md, model_page.md, model_measures.md, measures_only.md and empty_columns.json.

- model: every table, every column and every relationship. Hidden columns are in it too and are not marked: the sums need them.
- model_page: the same text, plus the page of definitions of Part 1, word for word, under the heading and in the place it had there. No measures.
- model_measures: the text of model, plus every description and every measure.
- measures_only: the visible measures, the visible columns of visible tables, and the descriptions.
- Measure code and number formats are not shown at any level.
"""
import argparse
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
LEVELS = ("model", "model_page", "model_measures", "measures_only")
PAGE = HERE / "../part-1/context/independent.md"        # the page that gave 56 of 60 in round 3
KINDS = {"string": "text", "text": "text", "int64": "integer", "integer": "integer", "wholenumber": "integer", "double": "decimal", "decimal": "decimal",
         "decimalnumber": "decimal", "fixeddecimalnumber": "decimal", "currency": "decimal", "datetime": "date", "date": "date", "boolean": "boolean", "truefalse": "boolean"}
MADE_BY_POWER_BI = re.compile(r"^(LocalDateTable_|DateTableTemplate_|RowNumber-)")


# ------------------------------------------------------------------ reading model.json
class ModelError(Exception):
    pass


def field(thing, *names):
    """One value, whatever the spelling of its key: from_table, fromTable and 'from table' are the same. Stops when it is missing."""
    keys = {re.sub(r"[^a-z]", "", k.lower()): v for k, v in thing.items()}
    for name in names:
        if name in keys:
            return keys[name]
    raise ModelError(f"model.json: no '{names[0]}' in {json.dumps(thing)[:200]}")


def flag(thing, *names):
    v = field(thing, *names)
    if not isinstance(v, bool):
        raise ModelError(f"model.json: '{names[0]}' must be true or false in {json.dumps(thing)[:200]}")
    return v


def line(text):
    return " ".join(str(text or "").split())


def ends(relationship):
    """('many', 'one') from 'many-to-one', 'ManyToOne', '*:1' and the like."""
    given = str(field(relationship, "cardinality"))
    found = re.findall(r"one|many|1|\*", given.lower())
    if len(found) < 2:
        raise ModelError(f"model.json: cannot read the cardinality '{given}'")
    return tuple({"1": "one", "*": "many"}.get(x, x) for x in found[:2])


def both_ways(relationship):
    given = str(field(relationship, "crossfilterdirection", "crossfilteringbehavior", "crossfilter", "direction")).lower()
    if "both" in given:
        return True
    if "single" in given or "one" in given:
        return False
    raise ModelError(f"model.json: cannot read the cross-filter direction '{given}'")


def load_model(path):
    """The model as plain lists. Tables and columns that Power BI makes for itself are left out and named in 'dropped'."""
    raw = json.loads(pathlib.Path(path).read_text(encoding="utf-8-sig"))
    model = {"tables": [], "relationships": [], "measures": [], "dropped": []}
    for t in field(raw, "tables"):
        name = field(t, "name")
        if MADE_BY_POWER_BI.match(name):
            model["dropped"].append(name)
            continue
        columns = []
        for c in field(t, "columns"):
            kind = KINDS.get(re.sub(r"[^a-z0-9]", "", str(field(c, "type", "datatype")).lower()))
            if MADE_BY_POWER_BI.match(field(c, "name")):
                model["dropped"].append(f"{name}[{field(c, 'name')}]")
            elif not kind:
                raise ModelError(f"model.json: unknown column type '{field(c, 'type', 'datatype')}' in {name}")
            else:
                columns.append({"table": name, "name": field(c, "name"), "kind": kind, "description": line(field(c, "description")), "hidden": flag(c, "hidden", "ishidden")})
        model["tables"].append({"name": name, "description": line(field(t, "description")), "hidden": flag(t, "hidden", "ishidden"), "columns": columns})
    for r in field(raw, "relationships"):
        r = {"from": (field(r, "fromtable"), field(r, "fromcolumn")), "to": (field(r, "totable"), field(r, "tocolumn")), "ends": ends(r), "both": both_ways(r), "active": flag(r, "active", "isactive")}
        if any(MADE_BY_POWER_BI.match(r[end][0]) for end in ("from", "to")):
            model["dropped"].append(f"relationship {r['from'][0]} to {r['to'][0]}")
        else:
            model["relationships"].append(r)
    for m in field(raw, "measures"):
        model["measures"].append({"name": field(m, "name"), "table": field(m, "table"), "description": line(field(m, "description")), "hidden": flag(m, "hidden", "ishidden"), "expression": str(field(m, "expression") or "")})
    known = {(c["table"], c["name"]) for t in model["tables"] for c in t["columns"]}
    for r in model["relationships"]:
        for end in ("from", "to"):
            if r[end] not in known:
                raise ModelError(f"model.json: a relationship uses {r[end]}, which is not a column of the model")
    return model


def offered(model):
    """What 'measures_only' may use: visible measures, and visible columns of visible tables."""
    return [m for m in model["measures"] if not m["hidden"]], [c for t in model["tables"] if not t["hidden"] for c in t["columns"] if not c["hidden"]]


# ------------------------------------------------------------------ columns that hold no values
def dax_table(name):
    return "'" + name.replace("'", "''") + "'"


def dax_column(table, name):
    return dax_table(table) + "[" + name.replace("]", "]]") + "]"


def find_empty(model, run_dax):
    """Columns where every row is blank or an empty text. Counted in the model, so it does not matter what the builder called them."""
    empty = {}
    for t in model["tables"]:
        if not t["columns"]:
            continue
        counts = ", ".join(f'"c{i}", COUNTROWS(FILTER(VALUES({dax_column(t["name"], c["name"])}), {dax_column(t["name"], c["name"])} & "" <> "")) + 0' for i, c in enumerate(t["columns"]))
        row = run_dax(f"EVALUATE ROW({counts})", timeout=60)["rows"][0]
        blank = [c["name"] for c, n in zip(t["columns"], row) if not n]
        if blank:
            empty[t["name"]] = blank
    return empty


# ------------------------------------------------------------------ the four texts
def note(text):
    return f": {text}" if text else ""


def tables_text(model, descriptions):
    out = []
    for t in model["tables"]:
        head = dax_table(t["name"]) + (note(t["description"]) if descriptions else "")
        out.append("\n".join([head] + [f"  [{c['name'].replace(']', ']]')}] {c['kind']}" + (note(c["description"]) if descriptions else "") for c in t["columns"]]))
    return "# Tables and columns\n\n" + "\n\n".join(out) + "\n"


def relationships_text(model):
    out = []
    for r in model["relationships"]:
        a, b = dax_table(r["from"][0]), dax_table(r["to"][0])
        link = f"{dax_column(*r['from'])} = {dax_column(*r['to'])}"
        one, many = (b, a) if r["ends"][1] == "one" else (a, b)
        if r["ends"] == ("many", "many"):
            text = f"{a} and {b} are many to many: {link}."
        elif r["ends"] == ("one", "one"):
            text = f"One {b} has at most one {a}: {link}."
        else:
            text = f"One {one} has zero, one or many {many}: {link}."
        text += " Filters pass both ways." if r["both"] or r["ends"] == ("one", "one") else f" A filter on {one} also filters {many}."
        out.append("- " + text + ("" if r["active"] else " This relationship is not active: a query must ask for it with USERELATIONSHIP."))
    return "\n# Relationships\n\n" + "\n".join(out) + "\n"


def empty_text(tables, empty):
    """The same words as the list every level of Part 1 was given."""
    lines = [f"- {t}: {', '.join(n for n in names if n in empty.get(t, []))}" for t, names in tables if any(n in empty.get(t, []) for n in names)]
    return "\n# Columns that hold no values\n\nThese columns exist, but every row is empty:\n\n" + "\n".join(lines) + "\n" if lines else ""


def build(model, empty):
    page = "\n# What the business words mean\n\n" + PAGE.read_text(encoding="utf-8")
    every = empty_text([(t["name"], [c["name"] for c in t["columns"]]) for t in model["tables"]], empty)
    measures = "\n# Measures\n\n" + "\n".join(f"- [{m['name'].replace(']', ']]')}]{note(m['description'])}" for m in model["measures"]) + "\n"
    visible, columns = offered(model)
    blocks = []
    for t in model["tables"]:
        mine = [c for c in columns if c["table"] == t["name"]]
        if mine:
            blocks.append("\n".join([t["name"] + note(t["description"])] + [f"  {t['name']}[{c['name']}] {c['kind']}{note(c['description'])}" for c in mine]))
    return {
        "model": tables_text(model, False) + relationships_text(model) + every,
        "model_page": tables_text(model, False) + relationships_text(model) + page + every,
        "model_measures": tables_text(model, True) + relationships_text(model) + measures + every,
        "measures_only": "# Measures\n\n" + "\n".join(f"- {m['name']}{note(m['description'])}" for m in visible) + "\n\n# Columns you can group by or filter by\n\n" + "\n\n".join(blocks) + "\n"
                         + empty_text([(t["name"], [c["name"] for c in columns if c["table"] == t["name"]]) for t in model["tables"]], empty),
    }


def code_shown(model, texts):
    """Measures whose code can be read in one of the texts. Must be none. Very short code, such as a single number, is not looked for."""
    squeeze = lambda s: re.sub(r"\s+", "", s).lower()
    return [f"{m['name']} in {level}" for level, text in texts.items() for m in model["measures"] if len(squeeze(m["expression"])) > 8 and squeeze(m["expression"]) in squeeze(text)]


def load_engine(folder):
    spec = importlib.util.spec_from_file_location("pilot_engine", pathlib.Path(folder) / "engine.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_dax


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--home", default=str(HERE), help="the folder that holds context/ and engine.py")
    a.add_argument("--keep-empty", action="store_true")
    a = a.parse_args(argv)
    folder = pathlib.Path(a.home) / "context"
    model, stamp = load_model(folder / "model.json"), hashlib.sha256((folder / "model.json").read_bytes()).hexdigest()
    saved = folder / "empty_columns.json"
    if a.keep_empty:
        old = json.loads(saved.read_text(encoding="utf-8"))
        if old["model_json_sha256"] != stamp:
            raise SystemExit("model.json changed after the empty columns were counted. Open the model and run this without --keep-empty.")
        empty = old["empty"]
    else:
        empty = find_empty(model, load_engine(a.home))
        saved.write_text(json.dumps({"model_json_sha256": stamp, "empty": empty}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    texts = build(model, empty)
    if shown := code_shown(model, texts):
        raise SystemExit("Measure code can be read in a context: " + "; ".join(shown))
    for level, text in texts.items():
        (folder / f"{level}.md").write_text(text, encoding="utf-8", newline="\n")
    visible, columns = offered(model)
    total = sum(len(t["columns"]) for t in model["tables"])
    print(f"tables {len(model['tables'])}, columns {total} ({total - len(columns)} hidden), relationships {len(model['relationships'])}, measures {len(model['measures'])} ({len(model['measures']) - len(visible)} hidden)")
    print("empty columns:", empty or "none")
    print("left out, made by Power BI itself:", ", ".join(model["dropped"]) or "none")
    print("visible but without a description:", ", ".join([m["name"] for m in visible if not m["description"]] + [f"{c['table']}[{c['name']}]" for c in columns if not c["description"]]) or "none")
    print("characters:", ", ".join(f"{level} {len(text):,}" for level, text in texts.items()))


if __name__ == "__main__":
    main()
