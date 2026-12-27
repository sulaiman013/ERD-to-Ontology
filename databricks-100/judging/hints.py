"""Replies with a word that hints at what the chatbot was given: "the view", "query", a column name. The judges are not told the setup, but such a word can tell it.

    from hints import hint            hint(reply) is True or False
    python hints.py                   how many in round 3, by setup

The word list was fixed on 2026-12-27 at 16:47, before any verdict of round 3 was looked at. It is wide on purpose. compare.py counts everything a second time without these replies.
"""
import re
import sys
from pathlib import Path

WORDS = re.compile(r"\b(semantic (view|layer|model)s?|the (view|layer)|ontolog\w+|agreed (numbers?|metrics?|definitions?)|metrics?|SQL|quer(y|ies)|schema|(dim|fact|acme)_\w+|raw tables?|(this|the|our|no|any) (tables?|columns?)|snowflake|databricks|entry|entries|\w+_\w+)\b", re.I)


def hint(reply):
    return bool(WORDS.search(reply or ""))


if __name__ == "__main__":
    HERE = Path(__file__).resolve().parent
    sys.path[:0] = [str(HERE), str(HERE.parent / "runner")]
    from bare import bare
    from common import TWELVE, load
    for s in TWELVE:
        x = [hint(bare(load(p)["message"])) for p in (HERE.parent / "runner/runs-hundred").glob(f"*/{s}/*.json")]
        print(f"| `{s}` | {sum(x)} of {len(x)} |")
