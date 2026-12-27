"""Reads the saved runs and writes clips.js for the window, clips.json for the captions and what-changed.json for the table.

    python build.py

Every word of a question, a query and an answer comes out of a saved run. Where something is left out, [...] stands there, and the program
stops if a piece is not word for word in the run.
"""
import importlib.util
import json
import re
import statistics
import sys

from pick import FIRST, HERE, MODEL, PART7, QUESTIONS, RULE, answer, load

sys.dont_write_bytecode = True        # nothing is written into the folder of Part 3
spec = importlib.util.spec_from_file_location("part3_layout", PART7.parent / "part-3/chat/layout.py")
layout = importlib.util.module_from_spec(spec)
spec.loader.exec_module(layout)

LAYER = {"has": ["my semantic layer"], "detail": "The AI asks it for numbers by name.", "meaning": True}
STAR = {"has": ["a star schema"], "detail": "The AI sees names of tables and columns and writes its own SQL.", "meaning": False}
VIEW = {"has": ["Snowflake's semantic view"], "detail": "The AI writes SQL on that view.", "meaning": True}
EXTRAS = {"has": ["Snowflake's semantic view"], "detail": "With synonyms, sample values, instructions and verified queries.", "meaning": True}
BOTH = {"has": ["my semantic layer", "my ontology, in Snowflake tables"], "meaning": True}
# pair, question, then for each side: name, setup, run (None: the typical one), what the header says
PAIRS = [
    ("oscar", "C5", [("layer", "layer", None, LAYER), ("view", "view_from", None, VIEW)]),
    ("two-goes", "C1", [("star", "star", None, STAR), ("layer", "layer", None, LAYER)]),
    ("cover-limits", "A5", [("star", "star", None, STAR), ("view", "view_from_extras", None, EXTRAS)]),
    # The same chatbot twice. The second run is not the typical one, it is the only one of three that searched, and the header says so.
    ("floods", "F2", [("not-searched", "layer_ontology", None, {**BOTH, "detail": "It did not search the ontology, as in 2 of 3 runs."}),
                      ("searched", "layer_ontology", 2, {**BOTH, "detail": "Same chatbot. It searched the ontology, as in 1 of 3 runs."})]),
]
READ = {("F2", "2024 is not final"): "So part of the claims for 2024 cannot be in it yet."}        # one sentence of the entry the AI opened
SHORT = {        # an answer that is too long for the window: the pieces that stay
    ("A5", "view_from_extras"): ["Cover limits can't be added up from 2020 to 2024, so there is no single sum for the period. A coverage limit is the most we would pay out under one promise, and the same policies are counted again every year they are renewed \u2014 adding the years would count the same cover several times over (the five years together would give about 3.32 billion, which is not a real exposure).",
                                 "As one figure for the whole file at the end of the period, the 2024 cover limit is 656,200,000, on 944 policies."],
}
MOST_NUMBERS = 3
DASH = re.compile("[\u2012-\u2015]")
squeeze = lambda s: re.sub(r"\s+", "", s)
short_dashes = lambda s: DASH.sub("-", s)        # on the screen a long dash is printed as a hyphen, and the window says so


def pieces(text, keep):
    """The pieces in their order, [...] where words are left out."""
    out, at = "", 0
    for k in keep:
        i = text.find(k, at)
        if i < 0:
            raise ValueError(f"not word for word in the answer, or not in this order: {k!r}")
        gap = text[at:i]
        if gap.strip():
            out = out.rstrip() + ("\n" if "\n" in gap and out else " " if out else "") + "[...]" + ("\n" if "\n" in gap else " ")
        else:
            out += gap
        out += k
        at = i + len(k)
    return out + (" [...]" if text[at:].strip() else "")


def came_back(t):
    if t.get("bad"):
        return None
    n = t["row_count"]
    return f"{n:,} row{'s' if n != 1 else ''} came back"


def step(t, q, setup):
    kind = t.get("action")
    if kind == "sql":
        lines = layout.sql_lines(t["sent"], own=True)
        assert squeeze("".join(w for _, line in lines for w, _ in line)) == squeeze(t["sent"])
        return {"kind": "sql", "text": "Wrote its own SQL on the star" if setup == "star" else "Wrote SQL on the semantic view", "lines": lines, "sent": t["sent"], "after": came_back(t), "no": t.get("bad")}
    if kind == "ask_layer":
        r = t["sent"]
        more = len(r["metrics"]) - MOST_NUMBERS
        words = r["metrics"][:MOST_NUMBERS] + ([f"+{more} more"] if more > 0 else []) + [f"by {g}" for g in r.get("group_by") or []]
        words += [f"{f['field']} {f['operator']} {', '.join(map(str, f['value'])) if isinstance(f['value'], list) else f['value']}" for f in r.get("filters") or []]
        assert not r.get("then")
        return {"kind": "layer", "text": "Asked the semantic layer for", "words": words, "sent": r, "after": came_back(t), "no": t.get("bad")}
    if kind == "search_ontology":
        n = len(t["pages"])
        return {"kind": "search", "text": "Searched the ontology for", "words": [t["sent"]], "sent": t["sent"], "found": [p["title"] for p in t["pages"]], "after": f"{n} entries found"}
    if kind == "open_entry":
        said = READ[q, t["sent"]]
        assert said in t["back"]
        return {"kind": "page", "text": "Opened the entry", "words": [t["sent"]], "sent": t["sent"], "read": said}
    assert kind in ("answer", "ask", "cannot"), kind
    return None


def clips():
    out = []
    for pair, q, sides in PAIRS:
        for side, setup, run, head in sides:
            d, why = answer(q, setup, run)
            assert d["question"] == QUESTIONS[q]["text"] and d["history"] is None
            steps = [s for s in (step(t, q, setup) for t in d["steps"]) if s] or [{"kind": "none", "text": "Sent no request to the layer."}]
            shown = pieces(d["message"], SHORT[q, setup]) if (q, setup) in SHORT else d["message"]
            out.append({"id": f"{pair}-{side}", "pair": pair, "question_id": q, "side": side, "setup": setup, **head, "model": d["model"], "question": d["question"], **why, "steps": steps,
                        "answer": d["message"], "answer_shown": short_dashes(shown), "long_dashes_printed_short": bool(DASH.search(shown)), "shortened": shown != d["message"], "long_dashes_in_answer": len(DASH.findall(d["message"])),
                        "model_seconds": d["model_seconds"], "cost_usd": round(d["cost_usd"], 6), "right_answer": QUESTIONS[q]["right_answer"]})
    return out


FLOORS = {"star": "Star schema", "star_described": "Star schema with descriptions", "layer": "My semantic layer", "layer_ontology": "My semantic layer and my ontology, in Snowflake tables",
          "view_from": "Snowflake's semantic view", "view_from_extras": "Snowflake's semantic view with its extras", "view_from_ontology": "Snowflake's semantic view with its extras and my ontology, in Snowflake tables"}
FIXED = [q for _, q, _ in PAIRS]
# F3 would come first, but only because the judge of round 2 was milder there than the one of round 1 (RESULTS.md, round 2).
LEFT_OUT = {"F3": "differs only because the judge of round 2 called a true no without our own number good and the judge of round 1 called it fair"}


def spread(q):
    """How far the setups are apart: the variance of the number of good answers."""
    return statistics.pvariance([sum(r["verdict"] == "good" for r in FIRST[q, s].values()) for s in FLOORS])


def changed():
    others = sorted((q for q in QUESTIONS if q not in FIXED and q not in LEFT_OUT), key=lambda q: (-spread(q), q))[:4]
    cores, out = load(HERE / "cores.json"), []
    assert set(cores) == set(FIXED + others), (others, set(cores))
    for q in FIXED + others:
        one = QUESTIONS[q]
        row = {"question_id": q, "question": one["text"], "said_before": one["history"], "right_answer": one["right_answer"], "floors": []}
        for setup, label in FLOORS.items():
            d, why = answer(q, setup)
            row["floors"].append({"setup": setup, "label": label, "core": pieces(d["message"], cores[q][setup]), "asks_back": d["action"] == "ask", **why,
                                  "long_dashes_in_core": len(DASH.findall(" ".join(cores[q][setup]))), "full_answer": d["message"]})
        out.append(row)
    return out


if __name__ == "__main__":
    c = clips()
    write = lambda name, x: (HERE / name).write_text(x, encoding="utf-8", newline="\n")
    write("clips.js", "window.CLIPS = " + json.dumps(c, ensure_ascii=False, indent=1) + ";\n")
    files = HERE / "clips.sizes.json"
    sizes = load(files) if files.exists() else {}
    write("clips.json", json.dumps({"model": MODEL, "rule_for_the_run": RULE, "not_by_the_rule": "floods-searched: the only one of three runs that searched the ontology", "clips": [{**x, "files": sizes.get(x["id"])} for x in c]}, ensure_ascii=False, indent=1) + "\n")
    for x in c:
        print(x["id"], "run", x["run"], "typical" if x["typical"] else "NOT TYPICAL", x["verdict"], x["verdicts_of_all_runs"], "second look:", x["second_look"], "dashes:", x["long_dashes_in_answer"], "shortened:", x["shortened"])
    table = changed()
    write("what-changed.json", json.dumps({"model": MODEL, "rule_for_the_run": RULE, "rule_for_the_last_four_questions": "Largest variance of the number of good answers between the seven setups.", "left_out_questions": LEFT_OUT,
                                           "left_out": "[...] stands where words of the answer are left out. All other words are the AI's own.", "questions": table}, ensure_ascii=False, indent=1) + "\n")
    for row in table:
        print("\n#", row["question_id"], row["question"])
        for f in row["floors"]:
            print("  ", f["setup"], "run", f["run"], f["verdict"], f["runs_with_this_verdict"], "|", repr(f["core"]), "DASH" if f["long_dashes_in_core"] else "")
