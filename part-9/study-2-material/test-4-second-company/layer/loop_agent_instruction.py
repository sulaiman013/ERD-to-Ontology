"""What the old bot reads. Copied word for word from part-7/runner/prompts.py, only the parts of the setup "layer_text".

What is other here: the kind of company, the day of today, and where the files are.
"""
import json
from pathlib import Path

import describe

PAGES = Path(__file__).resolve().parent.parent / "ontology" / "pages.json"
STEPS = 8
SHOWN = 50        # rows of a result that the AI sees
TODAY = "Today is Saturday, 1 September 2018."
ENDINGS = ("answer", "ask", "cannot")

START = """{today}

You are the data assistant of an online marketplace. People type questions to you and you answer them from the company's data.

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
    "ask_layer": '{"action": "ask_layer", "request": {<a request to the semantic layer, as described below>}}',
}


def page_text(page):
    """One page in words, for layer_text. The same shape as in Part 6."""
    parts = [f"## {page.get('title')}"]
    if page.get("synonyms"):
        parts.append("Also called: " + ", ".join(page["synonyms"]))
    return "\n\n".join(one for one in [*parts, page.get("description") or "", page.get("content") or ""] if one).strip()      # the original had a description on every page, here it can be missing


def system_prompt():
    """The setup "layer_text" of the original: the instruction, the page about the layer, all pages about the words."""
    start = START.format(today=TODAY, steps=STEPS, fetch=FETCH["ask_layer"])
    source = describe.describe().strip() + "\n"
    pages = json.loads(PAGES.read_text(encoding="utf-8"))
    return start + source + "\n# What the words mean in this company\n\n" + "\n\n".join(page_text(p) for p in pages) + "\n"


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
