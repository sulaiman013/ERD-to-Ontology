"""What the AI reads. One text for all six setups; only the source, the list of actions and the knowledge differ."""
import json

from common import PLACES, RAW, STAR, load, module

STEPS = 8
SHOWN = 50        # rows of a result that the AI sees
TODAY = "Today is 27 December 2026."
ENDINGS = ("answer", "ask", "cannot")
SCHEMA = {"raw": RAW, "star": STAR, "star_described": STAR}
ACTIONS = {"raw": ("sql",), "star": ("sql",), "star_described": ("sql",), "layer": ("ask_layer",), "layer_ontology": ("search_ontology", "open_page", "ask_layer"), "layer_text": ("ask_layer",)}

START = """{today}

You are the data assistant of an insurance company. People type questions to you and you answer them from the company's data.

You work in steps, at most {steps}. In every step you reply with one JSON object and nothing else. Then you see what came back, and you take the next step. The last step has to be one of the three endings.

Steps that fetch something:
{fetch}

Endings:
{{"action": "answer", "message": "<your answer>"}}
{{"action": "ask", "message": "<one question back>"}}
{{"action": "cannot", "message": "<why it cannot be answered>"}}

- The person sees only the message of the ending. They do not see your steps or your results. So the message has to hold the numbers or names they asked for, and say in plain business words what they are.
- If something fails, you have one more try. An empty result is worth one check.
- You may ask one question back when the question can mean clearly different things. You may answer in words when no data is needed. You may say that something cannot be answered, and why.
- Take every number from a result. Never make one up.

"""
FETCH = {
    "sql": '{"action": "sql", "sql": "<one Databricks SQL statement that starts with SELECT or WITH>"}',
    "ask_layer": '{"action": "ask_layer", "request": {<a request to the semantic layer, as described below>}}',
    "search_ontology": '{"action": "search_ontology", "query": "<what you want to know about a word, a rule or a thing in this company>"}',
    "open_page": '{"action": "open_page", "page": "<the name of a page from a search, such as pages/123>"}',
}
ONTOLOGY = """The company also keeps an ontology in Databricks: pages about its words, its rules, who is who, and what it does not have. A search shows titles, short descriptions and other notes. Open a page to read all of it. It holds knowledge, not numbers: numbers come from the semantic layer.

"""


def names(schema, descriptions=None):
    """The tables of one schema: names, keys where there are any, and descriptions where they are given."""
    out = [f"# The tables in {schema}", ""]
    for table, about in load(PLACES["schema"])[schema].items():
        words = (descriptions or {}).get(table)
        to = {k["columns"][0]: f"{k['table']}.{k['to'][0]}" for k in about["foreign"]}
        out += [f"## {table}", *([words["description"], ""] if words else [])]
        for column in about["columns"]:
            key = ", ".join(x for x in ("primary key" if column in about["primary"] else "", f"points to {to[column]}" if column in to else "") if x)
            out.append(f"- {column}{f' ({key})' if key else ''}{': ' + words['columns'][column] if words else ''}")
        out.append("")
    return "\n".join(out)


def page_text(page):
    """One page of the ontology in words. The same shape for the file and for what Databricks gives back."""
    parts = [f"## {page.get('title')}"]
    if page.get("synonyms"):
        parts.append("Also called: " + ", ".join(page["synonyms"]))
    return "\n\n".join([*parts, page.get("description") or "", page.get("content") or ""]).strip()


def layer_module(part):
    name = f"part6_layer_{part}"
    import sys
    return sys.modules.get(name) or module(name, PLACES["layer"] / f"{part}.py")


def system_prompt(setup):
    start = START.format(today=TODAY, steps=STEPS, fetch="\n".join(FETCH[a] for a in ACTIONS[setup]))
    if setup == "raw":
        return start + names(RAW)
    if setup == "star":
        return start + names(STAR)
    if setup == "star_described":
        return start + names(STAR, load(PLACES["descriptions"]))
    layer = layer_module("describe").describe().strip() + "\n"
    if setup == "layer_ontology":
        return start + ONTOLOGY + layer
    if setup == "layer_text":
        return start + layer + "\n# What the words mean in this company\n\n" + "\n\n".join(page_text(p) for p in load(PLACES["pages"])) + "\n"
    return start + layer


def question_text(question, history):
    return (f"Earlier in this conversation: {history}\n\n" if history else "") + f"Question: {question}"


def step_prompt(question, history, steps):
    """Everything so far, as one text. Both models read it the same way, and nothing depends on a chat memory."""
    out = [question_text(question, history)]
    for n, s in enumerate(steps, 1):
        out.append(f"Step {n}, you sent:\n{s['said']}\n\nWhat came back:\n{s['back']}")
    now = len(steps) + 1
    if now >= STEPS:
        out.append(f"This is step {now} of {STEPS}, the last one. Reply with one of the three endings: answer, ask or cannot.")
    elif steps and steps[-1].get("closed"):
        out.append(f"This is step {now} of {STEPS}. Reply with one of the three endings: answer, ask or cannot.")
    else:
        out.append(f"This is step {now} of {STEPS}. Reply with one JSON object.")
    return "\n\n".join(out)


def cell(v):
    if v is None:
        return "(empty)"
    if isinstance(v, float):
        return str(int(v)) if v == int(v) and abs(v) < 2 ** 53 else f"{v:.10g}"
    return str(v).replace("\n", " ").replace("|", "/")


def result_text(got):
    rows = got["rows"]
    head = "1 row" if len(rows) == 1 else f"{len(rows):,}{' or more' if got.get('more') else ''} rows"
    lines = [head + (f", the first {SHOWN} are shown" if len(rows) > SHOWN else "") + ":", " | ".join(map(str, got["columns"]))]
    lines += [" | ".join(cell(v) for v in row) for row in rows[:SHOWN]]
    return "\n".join(lines) + (f"\nNote: {got['note']}" if got.get("note") else "")


def search_text(found):
    out = []
    for p in found.get("pages") or []:
        out.append(f"- Page {p.get('name')}: {p.get('display_name')}" + (f" (also called: {', '.join(p['synonyms'])})" if p.get("synonyms") else "") + (f". {p['description']}" if p.get("description") else ""))
    for s in found.get("snippets") or []:
        source = (s.get("source") or {}).get("asset_name")
        out.append(f"- Note{f' from {source}' if source else ''}: {s.get('headline') or ''} {s.get('text') or ''}".strip())
    return "\n".join(out) or "Nothing was found."


def opened(found):
    """The text of a page. ontology_get_asset_info gives back the body only: title and synonyms are in the search."""
    return (found.get("knowledge_page") or {}).get("body") or ""


def opened_text(found):
    return opened(found) or json.dumps(found, ensure_ascii=False)[:20_000]
