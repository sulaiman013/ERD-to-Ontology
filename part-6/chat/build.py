"""Reads the saved runs and writes clips.js for the window, clips.json for the captions and what-changed.json for the table.

    python build.py

Every word of a question, a step and an answer comes out of a saved run. Where something is left out, [...] stands there, and the program
stops if a piece is not word for word in the run.
"""
import json
import re

from pick import HERE, MODEL, PART6, QUESTIONS, load, typical

SIDES = {"layer": "without", "layer_ontology": "with"}
NAMES = {"F6": "combined-ratio", "B3": "new-orleans", "S6": "texas", "C6": "letter", "B4": "how-many-lost"}
HELPERS = {"layer": ["Coded semantic layer"], "layer_ontology": ["Coded semantic layer", "Ontology in Databricks"]}
CUT = " [...] "
# One sentence of the page that the AI opened, so that a reader sees what it read there.
READ = {"F6": "So there is no combined ratio and no commission of any agent.", "B3": "So never add up the years of one policy.",
        "S6": "If the time they point to lies after 31 December 2024, we have nothing for it.", "C6": "The day of opening is not the day of reporting.",
        "B4": "The word cost, without more, means `total_loss`"}
# Answers that are too long for the window: the pieces that stay. Empty: everything is shown.
SHORT = {
    ("S6", "layer"): ["The data only goes up to coverage year 2024, so I compared 2024 (latest) with 2023 for Texas.\n\nTexas improved a lot in 2024:\n- Loss ratio: 40.6% in 2023 \u2192 14.1% in 2024 (far more profitable)",
                      "- Total premium: $4,816,900 \u2192 $5,082,600 (up about 6%)",
                      "So Texas wrote slightly more premium and more policies in 2024, with much fewer claims and a much lower loss ratio than in 2023."],
    ("S6", "layer_ontology"): ["We have no data for 2026 (or 2025) \u2014 our records stop at 31 December 2024. The last year in our data is 2024, so that is the nearest thing to \"this year\" we can show, compared with 2023.\n\nTexas, 2024 vs 2023:\n\u2022 Premium: $5,082,600 in 2024, up from $4,816,900 in 2023.",
                               "\u2022 Loss ratio: 14.1% in 2024 vs 40.6% in 2023.",
                               "One important caveat: 2024 claims are not all in yet, so the 2024 loss, claim count and loss ratio are still incomplete and look better than they really are."],
}
MOST_NUMBERS = 3        # a request for more numbers than this shows the first ones and how many more there were
DASH = re.compile("[\u2012-\u2015]")


def pieces(text, keep):
    """The pieces in their order, [...] where words are left out."""
    out, at = "", 0
    for k in keep:
        i = text.find(k, at)
        if i < 0:
            raise ValueError(f"not word for word in the answer, or not in this order: {k!r}")
        gap = text[at:i]
        if gap.strip():
            # A cut between lines keeps its line.
            out = out.rstrip() + ("\n" if "\n" in gap and out else " " if out else "") + "[...]" + ("\n" if "\n" in gap else " ")
        else:
            out += gap
        out += k
        at = i + len(k)
    return out + (" [...]" if text[at:].strip() else "")


def plain(value):
    return ", ".join(map(str, value)) if isinstance(value, list) else str(value)


def step(t, q):
    """One step as parts for the screen: plain words, and the real words of the AI."""
    kind = t.get("action")
    if kind == "search_ontology":
        n = len(t["pages"])
        return {"kind": "search", "text": "Searched the ontology for", "words": [t["sent"]], "came_back": [p["title"] for p in t["pages"]],
                "after": f"{n} page{'s' if n != 1 else ''} found" if n else "nothing found"}
    if kind == "open_page":
        out = {"kind": "page", "text": "Opened the page", "words": [t["pages"][0]["title"]]}
        said = READ[q]
        if said in t["back"]:
            end = t["back"][t["back"].index(said) + len(said):][:1]
            out["read"] = said + ("" if said[-1] in ".!?" else " [...]")
            assert end in ("", " ", "\n", ":")
        return out
    if kind == "ask_layer":
        r = t["sent"]
        more = len(r["metrics"]) - MOST_NUMBERS
        words = list(r["metrics"])[:MOST_NUMBERS] + ([f"+{more} more"] if more > 0 else []) + [f"by {g}" for g in r.get("group_by") or []]
        words += [f"{f['field']} {f['operator']} {plain(f['value'])}" for f in r.get("filters") or []]
        out = {"kind": "layer", "text": "Asked the semantic layer for", "words": words, "request": r}
        if r.get("then"):
            sums = re.search(r"\S+ / \S+ AS \w+", r["then"])
            out["then"] = sums[0] if sums else r["then"]
        if t.get("bad"):
            head = "The layer says no. "
            assert t["bad"].startswith(head)
            out["no"] = t["bad"].removeprefix(head)
        return out
    return None


def clips():
    out = []
    for q, name in NAMES.items():
        for setup, side in SIDES.items():
            d, why = typical(q, setup)
            assert d["question"] == QUESTIONS[q]["text"] and d["history"] is None
            steps = [s for s in (step(t, q) for t in d["steps"]) if s]
            shown = pieces(d["message"], SHORT[q, setup]) if (q, setup) in SHORT else d["message"]
            out.append({"id": f"{name}-{side}", "pair": name, "question_id": q, "side": side, "setup": setup, "helpers": HELPERS[setup], "model": d["model"], "question": d["question"],
                        **why, "steps": steps, "answer": d["message"], "answer_shown": shown, "shortened": shown != d["message"], "long_dashes_in_answer": len(DASH.findall(d["message"])),
                        "model_seconds": d["model_seconds"], "cost_usd": round(d["cost_usd"], 6), "right_answer": QUESTIONS[q]["right_answer"]})
    return out


FLOORS = {"raw": "Raw tables", "star": "Star schema", "star_described": "Star schema with descriptions", "layer": "Coded semantic layer", "layer_ontology": "Semantic layer with the ontology"}
TELLING = load(HERE / "cores.json")


def changed():
    out = []
    for q, floors in TELLING.items():
        one = QUESTIONS[q]
        row = {"question_id": q, "question": one["text"], "said_before": one["history"], "right_answer": one["right_answer"], "floors": []}
        for setup, label in FLOORS.items():
            d, why = typical(q, setup)
            row["floors"].append({"setup": setup, "label": label, "core": pieces(d["message"], floors[setup]), "asks_back": d["action"] == "ask", **why,
                                  "long_dashes_in_core": len(DASH.findall(" ".join(floors[setup]))), "full_answer": d["message"]})
        out.append(row)
    return out


if __name__ == "__main__":
    c = clips()
    write = lambda name, x: (HERE / name).write_text(x, encoding="utf-8", newline="\n")
    write("clips.js", "window.CLIPS = " + json.dumps(c, ensure_ascii=False, indent=1) + ";\n")
    rule = "Of the three runs, the verdict that most of them got, and of those runs the one with the lowest number."
    files = HERE / "clips.sizes.json"
    sizes = load(files) if files.exists() else {}
    write("clips.json", json.dumps({"model": MODEL, "rule_for_the_run": rule, "clips": [{**x, "files": sizes.get(x["id"])} for x in c]}, ensure_ascii=False, indent=1) + "\n")
    write("what-changed.json", json.dumps({"model": MODEL, "rule_for_the_run": rule, "left_out": "[...] stands where words of the answer are left out. All other words are the AI's own.", "questions": changed()}, ensure_ascii=False, indent=1) + "\n")
    for x in c:
        print(x["id"], "run", x["run"], x["verdict"], x["verdicts_of_all_runs"], "second judge:", x["second_judge"], "dashes:", x["long_dashes_in_answer"], "shortened:", x["shortened"])
