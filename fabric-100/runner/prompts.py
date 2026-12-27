"""What the AI reads. One text for all setups; only the source, the list of actions and the knowledge differ."""
import json

from common import CLEAN, EXTRAS, PLACES, RAW, ROUND_4, SETUPS, STAR, VIEW, VIEW_NOTE, VIEWS, load, module

STEPS = 8
SHOWN = 50        # rows of a result that the AI sees
TODAY = "Today is 27 December 2026."
ENDINGS = ("answer", "ask", "cannot")
PLACE = {"star_note": STAR, "view_note": VIEW_NOTE, "raw": RAW, "raw_ontology": RAW, "clean": CLEAN, "star_ontology": STAR, "star": STAR, "star_described": STAR, "view_from": VIEW, "view_from_extras": EXTRAS, "view_from_ontology": EXTRAS}        # where own SQL may read
ONTOLOGY_IN = ("layer_ontology", "view_from_ontology", "raw_ontology", "star_ontology")
ACTIONS = {s: (("search_ontology", "open_entry") if s in ONTOLOGY_IN else ()) + (("sql",) if s in PLACE else ("ask_layer",)) for s in SETUPS + ROUND_4}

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
    "sql": '{"action": "sql", "sql": "<one T-SQL statement that starts with SELECT or WITH>"}',
    "dax": '{"action": "sql", "sql": "<one DAX query that starts with EVALUATE or DEFINE>"}',        # for the semantic model. The action keeps its name, because the loop is the same on every platform
    "ask_layer": '{"action": "ask_layer", "request": {<a request to the semantic layer, as described below>}}',
    "search_ontology": '{"action": "search_ontology", "query": "<what you want to know about a word, a rule or a thing in this company>"}',
    "open_entry": '{"action": "open_entry", "entry": "<the name of an entry from a search>"}',
}
ONTOLOGY = """The company also keeps an ontology: entries about its words, its rules, who is who, and what it does not have, and how they are connected. A search shows names and short descriptions. Open an entry to read all of it, with the entries it is connected to. It holds knowledge, not numbers: numbers come from the {source}.{same}

"""
# The help of Part 7, round 2, in the words of a Power BI model. What differs comes from https://learn.microsoft.com/dax/dax-queries,
# https://learn.microsoft.com/dax/summarizecolumns-function-dax and /treatas-function, and from the form of the model: DAX, one model, names with their table.
VIEW_HELP = """# The semantic model

You ask for numbers through one semantic model in Power BI, `{model}`. It holds every number that the company has agreed on and every detail to split by, and Power BI works them out. You cannot read the tables behind it. Its definition stands below, as Fabric gives it back.

## How to ask

```dax
DEFINE
  VAR by_agent =
    SUMMARIZECOLUMNS(
      agent[agent],
      TREATAS({{"Texas", "Kansas"}}, place[state]),
      FILTER(ALL(coverage_calendar[coverage_year]), coverage_calendar[coverage_year] >= 2019),
      "loss", [total_loss],
      "ratio", [loss_ratio]
    )
EVALUATE
  TOPN(5, FILTER(by_agent, [ratio] > 0.5), [ratio], DESC)
ORDER BY [ratio] DESC
```

- The numbers you want come from the `measure` entries of the definition. Each one stands in square brackets, with a name of its own in quotes before it. Leave them out to get only a list of names or dates.
- What one row of the answer is comes from the `column` entries: name them first in SUMMARIZECOLUMNS, always with their table. Leave them out for one grand total.
- A filter on columns stands between the two, applied before adding up: TREATAS for a list of values, FILTER over ALL(...) of the column for a test. A test on a number goes around the finished rows, with FILTER.
- Columns with `isHidden` cannot be used. The measures already use them.

Good to know:

- Text has to be spelled as in the data. Dates are written as DATE(2019, 6, 30).
- Measures with "Not by claim details" cannot be split or filtered by the columns of claim, catastrophe, amount_type, event_calendar, opened_calendar and closed_calendar.
- An empty number means that nothing was found: for a count or a sum that is 0. A group with nothing in it can be missing.

## Your own arithmetic

You can use the rows in more DAX around them, with VAR, ADDCOLUMNS or GROUPBY. Use it for what the model has no measure for: a share of the total, the change between two years, the number of rows that pass a test.

- Never add up or average a ratio or an average. For several rows together, ask for the two measures it is made of, add up each one, and then divide.
- A policy can count in more than one year, so do not add up policy counts over years. Ask the model for the total.
- Use only numbers that come from the model. Do not type in numbers from somewhere else.

## The definition

```tmdl
{definition}
```
"""


def context():
    return load(PLACES["context"])


def names(schema, described=False):
    """The tables of one schema: names, keys where there are any, and the comments where they are given."""
    c = context()
    out = [f"# The tables in {schema}", ""]
    for table, about in c["tables"][schema].items():
        words = c["comments"][table] if described else None
        to = {k["column"]: f"{k['table']}.{k['to']}" for k in about["foreign"]}
        out += [f"## {about['name']}", *([words["description"], ""] if words else [])]
        for column in about["columns"]:
            key = ", ".join(x for x in ("primary key" if column in about["primary"] else "", f"points to {to[column]}" if column in to else "") if x)
            note = words["columns"][column] if words else c["reported_date"] if schema in (CLEAN, STAR) and column == "reported_date" else ""        # the one sentence that every setup from the clean tables upwards gets
            out.append(f"- {column}{f' ({key})' if key else ''}{': ' + note if note else ''}")
        out.append("")
    return "\n".join(out)


def page_text(page):
    """One page in words, for layer_text. The same shape as in Part 6."""
    parts = [f"## {page.get('title')}"]
    if page.get("synonyms"):
        parts.append("Also called: " + ", ".join(page["synonyms"]))
    return "\n\n".join([*parts, page.get("description") or "", page.get("content") or ""]).strip()


def layer_module(part):
    name = f"fabric100_layer_{part}"
    import sys
    return sys.modules.get(name) or module(name, PLACES["layer"] / f"{part}.py")


def note():
    """Round 4. The sentence that only the described star had: the second one of the description of dim_date, word for word."""
    first, sentence = context()["comments"]["dim_date"]["description"].split(". ", 1)
    return sentence


def with_note(setup, text):
    """Where the calendar is, there the sentence stands. "It" is the calendar. In view_note it stands in the model itself, see ../model/make_model.py."""
    if setup == "star_note":
        at = "## dim_date\n"
        return text.replace(at, f"{at}{note()}\n\n")
    at = "### Calendar\n\nThe calendar goes by"
    end = text.index("\n", text.index(at) + len(at))
    return f"{text[:end]} {note()}{text[end:]}"


def system_prompt(setup):
    if setup in ("star_note", "layer_note"):
        return with_note(setup, system_prompt(setup.removesuffix("_note")))
    start = START.format(today=TODAY, steps=STEPS, fetch="\n".join(FETCH["dax" if a == "sql" and PLACE[setup] in VIEWS else a] for a in ACTIONS[setup]))
    if setup in ("raw", "star", "star_described"):
        return start + names(PLACE[setup], setup == "star_described")
    if setup in ("clean", "raw_ontology", "star_ontology"):        # put together from the parts of the other setups
        more = ONTOLOGY.format(source="tables", same="") if setup in ONTOLOGY_IN else ""
        return start + more + names(PLACE[setup], setup == "star_ontology")
    if setup in PLACE:
        source = VIEW_HELP.format(model=PLACE[setup], definition=context()["views"][PLACE[setup]])
        more = ONTOLOGY.format(source="semantic model", same=" Where an entry speaks of the semantic layer, the same names stand in the semantic model.")
    else:
        source = layer_module("describe").describe().strip() + "\n"
        more = ONTOLOGY.format(source="semantic layer", same="")
    if setup in ONTOLOGY_IN:
        return start + more + source
    if setup == "layer_text":
        return start + source + "\n# What the words mean in this company\n\n" + "\n\n".join(page_text(p) for p in load(PLACES["pages"])) + "\n"
    return start + source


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
    return "\n".join(f"- {e['name']}" + (f" (also called: {', '.join(e['synonyms'])})" if e["synonyms"] else "") + f". {e['summary']}" for e in found) or "Nothing was found."


def entry_text(entry):
    parts = [f"{entry['name']} ({entry['kind'].lower()})", entry["definition"]]
    if entry["formula"]:
        parts.append(f"How it is worked out: {entry['formula']}")
    if entry["neighbours"]:
        parts.append("Connected with:\n" + "\n".join(f"- {n['reads']}: {n['name']}. {n['summary']}" for n in entry["neighbours"]))
    return "\n\n".join(parts)
