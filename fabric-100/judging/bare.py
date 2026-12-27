"""Takes out of a reply what tells who wrote it, without touching what it says. The same for both AIs, before any judge sees it.

    from bare import bare
    python bare.py          the tests
"""
import re
import sys
import unicodedata

# Whole sentences that are only manners. A sentence with a digit in it is never taken out.
MANNERS = re.compile(r"^(hi|hello|hey|sure|of course|certainly|absolutely|great question|good question|thanks|thank you|happy to help|glad to help|you'?re welcome|no problem|here you go|here it is|here they are"
                     r"|i hope (this|that) helps|hope (this|that) helps|let me know if (you|there)\b.*|feel free to\b.*|just let me know\b.*|(please )?don'?t hesitate\b.*)( there| so much| for asking)?[,!.:]*$", re.I)
OPENING = re.compile(r"^(hi|hello|hey|sure|sure thing|of course|certainly|absolutely|great question|good question|thanks|thank you)( there| so much| for asking)?\s*[,!.:]\s+", re.I)


def bare(text):
    t = unicodedata.normalize("NFKC", text or "").replace("\u200b", "")
    t = t.translate(str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2212": "-", "\u2010": "-", "\u2011": "-", "\u2248": "about ", "\u2022": "-", "\u25cf": "-", "\u00d7": "x"}))
    t = re.sub(r"```\w*|`|\*\*|__", "", t)
    t = re.sub(r"(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])", r"\1", t)        # *slanted*
    t = re.sub(r"\[([^\]\n]+)\]\((?:https?:)?[^)\s]*\)", r"\1", t)
    t = re.sub(r"(?<=\d)\s*[\u2013\u2014]\s*(?=\$?\d)", " to ", t)        # 2020 to 2024
    t = re.sub(r"\s*[\u2013\u2014]\s*", ", ", t)
    t = "".join(c for c in t if not unicodedata.category(c) == "So")        # little pictures
    lines = []
    for line in t.split("\n"):
        line = line.strip()
        if re.fullmatch(r"[|\s:-]*", line):        # empty, or the line under the head of a table
            if not line and lines:
                lines.append("")
            continue
        line = re.sub(r"^(#{1,6}\s+|>\s+|[-*+]\s+|\d{1,2}[.)]\s+)+", "", line)
        if line.startswith("|") or line.endswith("|"):
            line = ", ".join(c.strip() for c in line.strip("|").split("|"))
        lines.append(re.sub(r"(?<=\w)\s+-\s+(?=\S)|(?<=[)\"%])\s+-\s+(?=\S)", ", ", line))
    t = ""
    gap = False
    for line in lines:        # one running text. A line that ends without a mark gets a semicolon, a paragraph a full stop
        if line:
            t += line if not t else (" " if t[-1] in ".:;,!?" else ". " if gap else "; ") + line
        gap = not line
    t = OPENING.sub("", re.sub(r"\s+", " ", t).strip())
    parts = re.split(r"(?<=[.!?]) (?=[A-Z\"])", t)
    kept = [p for p in parts if re.search(r"\d", p) or not MANNERS.match(p.strip())]
    t = " ".join(kept or parts)
    return t[:1].upper() + t[1:]


def test():
    same = lambda a, b: a == b or sys.exit(f"not the same:\n{a}\n{b}")
    same(bare("Sure! **944** policies were in force.\n\n- Texas: 12\n- Kansas: 3\n\nLet me know if you need more."), "944 policies were in force. Texas: 12; Kansas: 3.")
    same(bare("Premium 2020\u20132024 \u2014 all states: $1,234.50"), "Premium 2020 to 2024, all states: $1,234.50")
    same(bare("| State | Loss |\n|---|---|\n| Texas | 5 |"), "State, Loss; Texas, 5")
    same(bare("1. The first\n2. The second"), "The first; The second")
    same(bare("We have no quotes, so no hit rate."), "We have no quotes, so no hit rate.")
    same(bare("Do you mean paid or incurred?"), "Do you mean paid or incurred?")
    same(bare("-5.2% against 2023, 3*4 = 12"), "-5.2% against 2023, 3*4 = 12")
    same(bare("Hello"), "Hello")
    print("ok")


if __name__ == "__main__":
    test()
