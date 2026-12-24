"""Breaks a DAX query into short lines and marks two things in it: a sum the chatbot wrote itself, and a measure of the model.

Only spaces and line breaks change. If one other character would change, the query is shown exactly as it came.
What counts as an own sum, and what as a measure, is the rule of the test: it is imported from score.py.
"""
import re

from score import OWN_SUM, TOKEN, inside, measures_used

NEW_LINE = {"DEFINE", "MEASURE", "VAR", "RETURN", "EVALUATE", "ORDER"}        # these start a line of their own
OPEN, CLOSE = {"(": ")", "{": "}"}, {")", "}"}


def squeeze(text):
    return re.sub(r"\s+", "", text)


def pieces(dax, measures):
    """The query as [text, mark, had a space before it]."""
    used, tables = {m.casefold() for m in measures_used(dax, measures)}, {m["name"].casefold(): m["table"].casefold() for m in measures}
    found = [(m.group(0), bool(m.start()) and dax[m.start() - 1].isspace()) for m in TOKEN.finditer(dax)]
    out = []
    for i, (t, space) in enumerate(found):
        before, after = found[i - 1][0] if i else "", found[i + 1][0] if i + 1 < len(found) else ""
        mark = ""
        if t.upper() in OWN_SUM and after == "(":
            mark = "own"
        elif t.startswith("[") and inside(t) in used:
            glued = not space and (before.startswith("'") or re.fullmatch(r"\w+", before))        # Table[Column], and not a measure
            if not glued or inside(before if before.startswith("'") else f"'{before}'") == tables[inside(t)]:
                mark = "measure"
        out.append([t, mark, space])
    return out


def flat(items):
    """The pieces on one line, as [[text, mark], ...]. A sum that fits on one line is marked as a whole, from its name to its last bracket."""
    line, deep, own_until = [], 0, None
    for i, (t, mark, space) in enumerate(items):
        gap = " " if space and i and items[i - 1][0] not in OPEN and t not in CLOSE and t != "," else ""
        if t in OPEN:
            deep += 1
        if mark == "own" and own_until is None and closes(items, i + 1) is not None:
            own_until = closes(items, i + 1)
            line.append([gap, ""])
            line.append([t, "own"])
        elif own_until is not None:
            line[-1][0] += gap + t
            if i == own_until:
                own_until = None
        else:
            line.append([gap + t, ""] if not mark else [t, mark])
            if mark and gap:
                line.insert(-1, [gap, ""])
    joined = []
    for text, mark in line:
        if joined and joined[-1][1] == mark == "":
            joined[-1][0] += text
        elif text:
            joined.append([text, mark])
    return joined


def closes(items, start):
    """Index of the bracket that closes the one at start."""
    deep = 0
    for i in range(start, len(items)):
        deep += (items[i][0] in OPEN) - (items[i][0] in CLOSE)
        if deep == 0:
            return i
    return None


def size(items):
    return sum(len(t) for t, _ in flat(items))


def split_arguments(items):
    parts, deep, now = [], 0, []
    for it in items:
        deep += (it[0] in OPEN) - (it[0] in CLOSE)
        now.append(it)
        if it[0] == "," and deep == 0:
            parts.append(now)
            now = []
    return parts + ([now] if now else [])


def lay(items, indent, width, tail=()):
    """Lines as [indent, [[text, mark], ...]]. tail are closing brackets that belong at the end of the last line."""
    if size(list(items) + list(tail)) + indent <= width:
        return [[indent, flat(list(items) + list(tail))]]
    # the last bracket group that is too long to stay on one line
    i, best = 0, None
    while i < len(items):
        if items[i][0] in OPEN:
            end = closes(items, i)
            if end is None:
                break
            if best is None or end - i > best[1] - best[0]:
                best = (i, end)
            i = end
        i += 1
    if best is None or best[1] == best[0] + 1:
        return [[indent, flat(list(items) + list(tail))]]
    a, b = best
    rest = list(items[b:]) + list(tail)
    if any(t not in CLOSE for t, _, _ in rest):        # something follows the group, as in FILTER(...), [x] = 1
        only_comma = all(t in CLOSE or t == "," for t, _, _ in rest)
        if not only_comma:
            return lay(items[: b + 1], indent, width) + lay(items[b + 1:], indent, width, tail)
    head, args = list(items[: a + 1]), split_arguments(items[a + 1: b])
    # a short name in quotes stays on the first line, and a name stays next to what it names
    if len(args) > 1 and len(args[0]) == 2 and args[0][0][0].startswith('"') and size(head + args[0]) + indent <= width:
        head, args = head + args[0], args[1:]
    rows, i = [], 0
    while i < len(args):
        pair = args[i] + args[i + 1] if i + 1 < len(args) and len(args[i]) == 2 and args[i][0][0].startswith('"') else None
        if pair and size(pair) + indent + 4 <= width:
            rows.append(pair)
            i += 2
        else:
            rows.append(args[i])
            i += 1
    lines = [[indent, flat(head)]]
    for k, row in enumerate(rows):
        lines += lay(row, indent + 2, width, rest if k == len(rows) - 1 else ())
    return lines


def lines(dax, measures, width=66):
    items, parts, deep, now = pieces(dax, measures), [], 0, []
    if any(t.startswith(("//", "--", "/*")) for t, _, _ in items):
        return [[0, [[line, ""]]] for line in dax.splitlines()]
    for it in items:
        if deep == 0 and it[0].upper() in NEW_LINE and now and not (it[0].upper() == "MEASURE" and now[-1][0].upper() == "DEFINE"):
            parts.append(now)
            now = []
        deep += (it[0] in OPEN) - (it[0] in CLOSE)
        now.append(it)
    out = [line for part in parts + [now] for line in lay(part, 0, width)]
    if squeeze("".join(t for _, words in out for t, _ in words)) != squeeze(dax):
        return [[0, [[line, ""]]] for line in dax.splitlines()]
    return out
