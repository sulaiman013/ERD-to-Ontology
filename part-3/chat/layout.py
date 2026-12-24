"""Breaks a query into short lines for the screen. DAX goes through Part 2's layout.py, SQL is laid out here.

Only spaces and line breaks change. If one other character would change, the query is shown exactly as it came.
A line is [indent, [[text, mark], ...]]. The mark 'own' stands on a sum or count that the AI wrote itself.
"""
import importlib.util
import pathlib
import re
import sys

PART2 = pathlib.Path(__file__).resolve().parents[2] / "part-2"
if str(PART2) not in sys.path:
    sys.path.insert(0, str(PART2))
spec = importlib.util.spec_from_file_location("part2_layout", PART2 / "chat/layout.py")
part2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(part2)
dax_lines = part2.lines

TOKEN = re.compile(r"'(?:[^']|'')*'|\"(?:[^\"]|\"\")*\"|--[^\n]*|/\*.*?\*/|\w+|\s+|<=|>=|<>|!=|::|\|\||.", re.S)
OWN = {"SUM", "COUNT", "AVG", "MEAN", "MEDIAN"}        # MIN and MAX often only pick a name
CLAUSE = {"WITH", "SELECT", "FROM", "WHERE", "GROUP", "HAVING", "ORDER", "LIMIT", "QUALIFY", "UNION", "EXCEPT", "INTERSECT"}
JOIN = {"LEFT", "RIGHT", "FULL", "INNER", "CROSS", "JOIN"}


def as_it_came(sql):
    out = []
    for line in sql.strip("\n").splitlines():
        text = line.lstrip(" \t")
        out.append([len(line) - len(text), [[text.rstrip(), ""]]])
    return out


def sql_lines(sql, own=False, width=66):
    words = [t for t in TOKEN.findall(sql.strip())]
    if any(t.startswith(("--", "/*")) for t in words) or (not own and sql.strip().count("\n") > 2):
        return as_it_came(sql)        # our engine lays out its SQL itself
    items = [(t, i > 0 and words[i - 1].isspace()) for i, t in enumerate(words) if not t.isspace()]
    up = [t.upper() for t, _ in items]
    lines, now, indent, stack, own_until = [], [], 0, [], None

    def end(new_indent):
        nonlocal now, indent
        if now:
            lines.append([indent, now])
        now, indent = [], new_indent

    def closing(start):
        deep = 0
        for k in range(start, len(items)):
            deep += (items[k][0] == "(") - (items[k][0] == ")")
            if deep == 0:
                return k
        return None

    level = lambda: 2 * sum(stack)
    for i, (t, space) in enumerate(items):
        here = not stack or stack[-1]        # a clause starts a line at the top and in a subquery, not inside a function
        before = up[i - 1] if i else ""
        if here and i and (up[i] in CLAUSE or (up[i] in JOIN and before not in JOIN and before != "OUTER")) and not (up[i] == "SELECT" and before in ("ALL", "DISTINCT")):
            end(level())
        elif here and up[i] == "AND" and "BETWEEN" not in up[max(0, i - 4):i] and sum(len(x) for x, _ in now) > width * 0.6:
            end(level() + 2)
        if t == ")" and stack:
            if stack[-1]:
                stack.pop()
                end(level())
            else:
                stack.pop()
        if own_until is None and own and up[i] in OWN and up[i + 1:i + 2] == ["("] and closing(i + 1) is not None:
            own_until = closing(i + 1)
        mark, gap = "own" if own_until is not None else "", " " if space and now else ""
        if now and now[-1][1] == mark and (mark or True):
            now[-1][0] += gap + t
        else:
            if gap:
                now[-1:] = [[now[-1][0] + gap, now[-1][1]]] if not now[-1][1] else [now[-1], [gap, ""]]
            now.append([t, mark])
        if own_until == i:
            own_until = None
        if t == "(":
            stack.append(up[i + 1:i + 2] in (["SELECT"], ["WITH"]))
            if stack[-1]:
                end(level())
        if t == "," and here and stack == [s for s in stack if s]:
            closes_cte = i and items[i - 1][0] == ")" and up[0] == "WITH" and not stack and up[i + 2:i + 3] == ["AS"]
            nxt = next((k for k in range(i + 1, len(items)) if items[k][0] == ","), len(items))
            if closes_cte or sum(len(x) for x, _ in now) + sum(len(x) + 1 for x, _ in items[i + 1:nxt]) > width:
                end(level() + (0 if closes_cte else 2))
    end(0)
    squeeze = lambda s: re.sub(r"\s+", "", s)
    if squeeze("".join(t for _, line in lines for t, _ in line)) != squeeze(sql):
        return as_it_came(sql)
    return [[n, [w for w in line if w[0]]] for n, line in lines]


def short_select(sql, width=58):
    """The SELECT of the calculator in as few lines as possible. A new line only before a clause at the top that no longer fits.
    The page wraps what is still too long. The mark 'own' stands on every sum or count."""
    tokens = TOKEN.findall(sql.strip())
    if any(t.startswith(("--", "/*")) for t in tokens):
        return as_it_came(sql)
    parts, deep, own = [[]], 0, None        # one part for each clause at the top
    for i, t in enumerate(tokens):
        if deep == 0 and i and t.upper() in CLAUSE - {"SELECT", "WITH"}:
            parts.append([])
        if own is None and t.upper() in OWN and tokens[i + 1:i + 2] == ["("]:
            own = deep
        parts[-1].append([" " if t.isspace() else t, "own" if own is not None else ""])
        deep += (t == "(") - (t == ")")
        if t == ")" and own == deep:
            own = None
    lines = []
    for part in parts:
        words = []
        for t, mark in part:
            if words and words[-1][1] == mark:
                words[-1][0] += t
            else:
                words.append([t, mark])
        size = lambda line: sum(len(t) for t, _ in line)
        if lines and size(lines[-1][1]) + size(words) <= width:
            lines[-1][1] += words
        else:
            lines.append([0, words])
    squeeze = lambda x: re.sub(r"\s+", "", x)
    return lines if squeeze("".join(t for _, line in lines for t, _ in line)) == squeeze(sql) else as_it_came(sql)


def marked(query, written):
    """Marks the sums that stand word for word in metrics.yml. Longest first, so that no part of one is marked alone."""
    find = re.compile("|".join(re.escape(w) for w in sorted(written, key=len, reverse=True))) if written else None
    out = []
    for indent, line in query:
        text, words, at = "".join(t for t, _ in line), [], 0
        for m in find.finditer(text) if find and not text.startswith("--") else ():
            words += [[text[at:m.start()], ""], [m.group(0), "written"]]
            at = m.end()
        out.append([indent, [w for w in words + [[text[at:], ""]] if w[0]]])
    return out


def first_sum(query):
    """Where the part begins that adds up a metric. The lines before it only read the source tables."""
    start = None
    for i, (indent, line) in enumerate(query):
        text = "".join(t for t, _ in line)
        if indent == 0 and re.match(r"(WITH )?\w+ AS \(", text):
            start = i if "--" not in text else None
        elif start is not None and any(mark == "written" for _, mark in line):
            return start
    return 0


def lines(setup, sent, sql, measures, written=()):
    """The query to show: the AI's own, or the one our engine made."""
    if setup == "layer":
        return marked(sql_lines(sql), written) if sql else None
    if not isinstance(sent, str) or not sent.strip():
        return None
    return sql_lines(sent, own=True) if setup == "sql" else dax_lines(sent, measures)
