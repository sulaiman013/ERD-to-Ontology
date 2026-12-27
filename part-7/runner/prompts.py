"""What the AI reads. One text for all setups; only the source, the list of actions and the knowledge differ."""
import json

from common import CLEAN, EXTRAS, EXTRAS_FROM, PLACES, RAW, ROUND_2, SETUPS, STAR, VIEW, VIEW_NOTE, load, module

STEPS = 8
SHOWN = 50        # rows of a result that the AI sees
TODAY = "Today is 27 December 2026."
ENDINGS = ("answer", "ask", "cannot")
PLACE = {"star_note": STAR, "view_note": VIEW_NOTE, "raw": RAW, "raw_ontology": RAW, "clean": CLEAN, "star_ontology": STAR, "star": STAR, "star_described": STAR, "view": VIEW, "view_extras": EXTRAS, "view_ontology": EXTRAS,
         "view_from": VIEW, "view_from_extras": EXTRAS_FROM, "view_from_ontology": EXTRAS_FROM}        # where own SQL may read
ONTOLOGY_IN = ("layer_ontology", "view_ontology", "view_from_ontology", "raw_ontology", "star_ontology")
ACTIONS = {s: (("search_ontology", "open_entry") if s in ONTOLOGY_IN else ()) + (("sql",) if s in PLACE else ("ask_layer",)) for s in SETUPS}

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
    "sql": '{"action": "sql", "sql": "<one Snowflake SQL statement that starts with SELECT or WITH>"}',
    "ask_layer": '{"action": "ask_layer", "request": {<a request to the semantic layer, as described below>}}',
    "search_ontology": '{"action": "search_ontology", "query": "<what you want to know about a word, a rule or a thing in this company>"}',
    "open_entry": '{"action": "open_entry", "entry": "<the name of an entry from a search>"}',
}
ONTOLOGY = """The company also keeps an ontology: entries about its words, its rules, who is who, and what it does not have, and how they are connected. A search shows names and short descriptions. Open an entry to read all of it, with the entries it is connected to. It holds knowledge, not numbers: numbers come from the {source}.{same}

"""
VIEW_HELP = """# The semantic view

You ask for numbers through one semantic view in Snowflake, `{view}`. It holds every number that the company has agreed on and every detail to split by, and Snowflake works them out. You cannot read the tables behind it. Its definition stands below, as Snowflake gives it back.

## How to ask

```sql
SELECT * FROM SEMANTIC_VIEW(
  {view}
  DIMENSIONS agent.agent
  METRICS claim_amount.total_loss, loss_ratio
  WHERE location.state IN ('Texas', 'Kansas') AND coverage_year.coverage_year >= 2019
)
WHERE loss_ratio > 0.5
ORDER BY loss_ratio DESC
LIMIT 5
```

- `METRICS`: the numbers you want, from the part `metrics` of the definition. Leave it out to get only a list of names or dates.
- `DIMENSIONS`: what one row of the answer is, from the part `dimensions`. Leave it out for one grand total.
- `WHERE` inside the brackets: a filter on dimensions, applied before adding up. A test on a metric goes outside the brackets, on the finished rows.
- Inside the brackets a name carries its table, as in the definition. A metric that stands there without a table is written without one. Outside the brackets, names have no table.

Good to know:

- Text has to be spelled as in the data, with the same capitals. Dates are written as DATE '2019-06-30'.
- Metrics with "Not by claim details" cannot be split or filtered by the dimensions of claim, catastrophe, amount_type, event_calendar, opened_calendar and closed_calendar.
- An empty number means that nothing was found: for a count or a sum that is 0. A group with nothing in it can be missing.

## Your own arithmetic

You can use the rows in more SQL around the view, with a subquery or WITH. Use it for what the view has no metric for: a share of the total, the change between two years, the number of rows that pass a test.

- Never add up or average a ratio or an average. For several rows together, ask for the two metrics it is made of, add up each one, and then divide.
- A policy can count in more than one year, so do not add up policy counts over years. Ask the view for the total.
- Use only numbers that come from the view. Do not type in numbers from somewhere else.

## The definition

```sql
{ddl}
```
"""

# Round 2: the same help, only the part on how to ask is another one. Every line of it is the line above in the other form, or comes from
# https://docs.snowflake.com/en/user-guide/views-semantic/querying (names, AGG, HAVING, no joins and no window functions on the view itself).
HOW_TO_ASK_FROM = """## How to ask

```sql
SELECT agent, AGG(total_loss) AS loss, AGG(loss_ratio) AS ratio
FROM {view}
WHERE state IN ('Texas', 'Kansas') AND coverage_year >= 2019
GROUP BY agent
HAVING AGG(loss_ratio) > 0.5
ORDER BY ratio DESC
LIMIT 5
```

- The numbers you want come from the part `metrics` of the definition. Each one stands in `AGG(...)`, and the result gets a name of its own, not the name of the metric. Leave them out to get only a list of names or dates.
- What one row of the answer is comes from the part `dimensions`: name it in SELECT and in GROUP BY. Leave it out for one grand total.
- `WHERE` is a filter on dimensions, applied before adding up. A test on a metric goes into `HAVING`, on the finished rows.
- A name can be written alone or with its table, as in the definition. A metric that stands there without a table is written without one.
- The view itself cannot be joined, and window functions do not work on it directly. Put the query into WITH or a subquery first.

"""
_start, _end = VIEW_HELP.index("## How to ask"), VIEW_HELP.index("Good to know:")
VIEW_HELP_FROM = VIEW_HELP[:_start] + HOW_TO_ASK_FROM + VIEW_HELP[_end:]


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
    name = f"part7_layer_{part}"
    import sys
    return sys.modules.get(name) or module(name, PLACES["layer"] / f"{part}.py")


def note():
    """Round 4. The sentence that only the described star had: the second one of the description of dim_date, word for word."""
    first, sentence = context()["comments"]["dim_date"]["description"].split(". ", 1)
    return sentence


def with_note(setup, text):
    """Where the calendar is, there the sentence stands. "It" is the calendar in every one of the three."""
    if setup == "star_note":
        at = "## dim_date\n"
        return text.replace(at, f"{at}{note()}\n\n")
    at = "### Calendar\n\nThe calendar goes by"
    end = text.index("\n", text.index(at) + len(at))
    return f"{text[:end]} {note()}{text[end:]}"


def system_prompt(setup):
    if setup in ("star_note", "layer_note"):
        return with_note(setup, system_prompt(setup.removesuffix("_note")))
    start = START.format(today=TODAY, steps=STEPS, fetch="\n".join(FETCH[a] for a in ACTIONS[setup]))
    if setup in ("raw", "star", "star_described"):
        return start + names(PLACE[setup], setup == "star_described")
    if setup in ("clean", "raw_ontology", "star_ontology"):        # put together from the parts of the other setups
        more = ONTOLOGY.format(source="tables", same="") if setup in ONTOLOGY_IN else ""
        return start + more + names(PLACE[setup], setup == "star_ontology")
    if setup in PLACE:
        view = PLACE[setup]
        source = (VIEW_HELP_FROM if setup in (*ROUND_2, "view_note") else VIEW_HELP).format(view=view, ddl=context()["views"][view].strip())
        more = ONTOLOGY.format(source="semantic view", same=" Where an entry speaks of the semantic layer, the same names stand in the semantic view.")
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
