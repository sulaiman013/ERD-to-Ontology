"""My ontology for setups that have no semantic layer: the same 40 pages, but the field names of the layer do not reach the chatbot.

The pages were written next to the layer. 35 of them use its field names, and on the raw tables and on the star these names do not exist.
There is one set of pages on every platform, and every search runs over the same entries. This program works at the moment a page is opened,
by a fixed rule and without knowing a question:

  1. A sentence that begins with "In the semantic layer" goes. It says how to ask the layer.
  2. In any other sentence, the part before or after the colon that names the layer goes ("the semantic layer", "the layer", "seen there").
     The other part stays. Without a colon the sentence goes.
  3. A field name that is left becomes plain words: the name itself without the underscores. total_loss is then total loss.
  4. Nothing else is changed and nothing is added.

Shared by all platforms: it needs nothing but ../layer/metrics.yml. Its fingerprint is in ../../four-platforms-version.json.

    from plain import plain, words        plain(text of a page), words(formula)
    python plain.py                       every sentence that is changed or taken out
"""
import re
import sys
from pathlib import Path

import yaml

LAYER = re.compile(r"semantic layer|\bthe layer\b|\bseen there\b", re.I)
FILE = yaml.safe_load((Path(__file__).resolve().parent.parent / "layer/metrics.yml").read_text(encoding="utf-8"))
NAMES = {*FILE["metrics"], *(d for group in FILE["dimensions"].values() for d in group)}
NAME = re.compile(r"`(\w+)`|\b(" + "|".join(sorted((n for n in NAMES if "_" in n), key=len, reverse=True)) + r")\b")
END = re.compile(r"(?<=[.?!]) (?=[A-Z\"0-9`])")        # between two sentences of a line


def words(text):
    """Rule 3."""
    def one(m):
        name = m[1] or m[2]
        if name not in NAMES:
            raise ValueError(f"{name} is not a name of the layer")
        return name.replace("_", " ")
    out = NAME.sub(one, text)
    return out[:1].upper() + out[1:] if text[:1] == "`" else out


def sentence(text):
    """Rules 1 and 2. None when nothing is left."""
    if not LAYER.search(text):
        return text
    if text.lower().startswith("in the semantic layer") or ": " not in text:
        return None
    before, after = text.split(": ", 1)
    if LAYER.search(before):
        return None if LAYER.search(after) else after[:1].upper() + after[1:]
    return before + "."


def plain(text, log=None):
    lines = []
    for line in text.split("\n"):
        mark = re.match(r"(- |\d\. )?", line)[0]        # a point of a list keeps its mark
        kept = []
        for s in END.split(line[len(mark):]) if line[len(mark):] else []:
            left = sentence(s)
            new = words(left) if left else None
            if log is not None and new != s:
                log.append((s, new, "out" if new is None else "shorter" if left != s else "names"))
            if new:
                kept.append(new)
        lines.append(mark + " ".join(kept) if kept else "" if line else None)
    text = "\n".join(l if l is not None else "\0" for l in lines)        # "\0": an empty line of the page
    text = re.sub(r"(?:^|(?<=\n))\n", "", text)        # a line that lost everything
    return re.sub(r"\n?\0(?:\n?\0)*\n?", "\n\n", text).strip()


if __name__ == "__main__":
    import json
    sys.stdout.reconfigure(encoding="utf-8")
    for p in json.loads((Path(__file__).resolve().parent / "pages.json").read_text(encoding="utf-8")):
        log = []
        plain(f"{p['description']}\n\n{p['content']}", log)
        for was, new, what in log:
            print(f"{what:8}{p['title']} | {was} -> {new}")
