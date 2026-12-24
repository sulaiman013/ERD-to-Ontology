"""Read the benchmark's own questions and official SQL out of its Turtle file."""
import os
import re

from common import ACME

PATH = os.path.join(ACME, "investigation", "acme-benchmark.ttl")
STRING = r'"((?:[^"\\]|\\.)*)"'
ESCAPES = {"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\", "'": "'"}


def unescape(text):
    return re.sub(r"\\(.)", lambda m: ESCAPES[m.group(1)], text)


def load():
    """List of (number, question, [official SQL, ...]) in file order."""
    with open(PATH, encoding="utf-8") as f:
        blocks = re.split(r"\n\s*\n(?=dwt:)", f.read())
    sql, asked = {}, []
    for block in blocks:
        name = re.match(r"\s*(dwt:\S+)", block)
        if not name:
            continue
        if "QandA:Inquiry " in block:
            prompt = re.search(r"QandA:prompt\s+" + STRING, block).group(1)
            expects = re.search(r"QandA:expects\s+(.*?) ;", block, re.S).group(1)
            asked.append((unescape(prompt).strip(), [e.strip() for e in expects.split(",")]))
        elif "QandA:SQL" in block:
            sql[name.group(1)] = unescape(re.search(r"QandA:queryText\s+" + STRING, block).group(1))
    return [(i, q, [sql[e] for e in expects if e in sql]) for i, (q, expects) in enumerate(asked, 1)]


def find(start):
    """The one official SQL for the question that starts with this text."""
    hits = [s for _, q, s in load() if q.startswith(start)]
    assert len(hits) == 1, start
    return hits[0][0]
