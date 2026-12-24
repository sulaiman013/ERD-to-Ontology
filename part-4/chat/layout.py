"""Breaks a query into short lines for the screen. SQL and DAX go through the layout of Part 3, SPARQL is laid out here.

Only spaces and line breaks change. If one other character would change, the query is shown exactly as it came.
A line is [indent, [[text, mark], ...]]. The mark 'name' stands on a name of our ontology, 'own' on a sum or count that the AI wrote itself,
'measure' on a measure of the Power BI model.
"""
import importlib.util
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("part3_layout", HERE.parents[1] / "part-3/chat/layout.py")
part3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(part3)

WIDTH = 66
TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'|<[^<>"{}|^`\\\s]*>|[?$]\w+|[A-Za-z][\w-]*:[\w-]*|:[\w-]+|\w+(?:\.\w+)?|&&|\|\||\^\^|[!<>]=|\s+|.', re.S)
OWN = {"SUM", "COUNT", "AVG"}        # MIN and MAX often only pick a value
START = {"SELECT", "ASK", "WHERE", "GROUP", "ORDER", "HAVING", "LIMIT", "OFFSET", "FILTER", "OPTIONAL", "BIND", "VALUES", "MINUS"}        # these start a line
BEFORE_GROUP = {"WHERE", "OPTIONAL", "UNION", "EXISTS", "MINUS", "ASK"}
squeeze = lambda s: re.sub(r"\s+", "", s)


def ontology_names(folder):
    """Every name that insurance.ttl and rules.ttl define: the ones with ':Name a ...' at the start of a line."""
    return {n for f in ("insurance.ttl", "rules.ttl") for n in re.findall(r"^(:\w+) a ", (folder / f).read_text(encoding="utf-8"), re.M)}


def pieces(sparql, names):
    """The query as [text, mark, had a space before it]."""
    out, space = [], False
    for m in TOKEN.finditer(sparql.strip()):
        if m[0].isspace():
            space = True
            continue
        out.append([m[0], "name" if m[0] in names else "", space])
        space = False
    for i, (t, _, _) in enumerate(out):
        if t.upper() in OWN and out[i + 1:i + 2] and out[i + 1][0] == "(":
            deep = 0
            for k in range(i + 1, len(out)):
                deep += (out[k][0] == "(") - (out[k][0] == ")")
                if deep == 0:
                    if not any(p[1] for p in out[i:k + 1]):
                        for p in out[i:k + 1]:
                            p[1] = "own"
                    break
    return out


def tree(items):
    """What stands in { } becomes a list of its own: ["{", space before it, content, space before the }]."""
    root = []
    stack = [root]
    for p in items:
        if p[0] == "{":
            group = ["{", p[2], [], False]
            stack[-1].append(group)
            stack.append(group[2])
        elif p[0] == "}":
            stack.pop()
            if not stack:
                raise ValueError("a } too many")
            stack[-1][-1][3] = p[2]
        else:
            stack[-1].append(p)
    if len(stack) > 1:
        raise ValueError("a { too many")
    return root


is_group = lambda p: len(p) == 4


def flat(items):
    out = []
    for p in items:
        out += [["{", "", p[1]], *flat(p[2]), ["}", "", p[3]]] if is_group(p) else [p]
    return out


def words(items):
    """One line as [[text, mark], ...]."""
    line = []
    for i, (t, mark, space) in enumerate(flat(items)):
        gap = " " if space and i else ""
        if line and line[-1][1] == mark == "own" or line and line[-1][1] == mark == "":
            line[-1][0] += gap + t
        else:
            if gap:
                line.append([gap, ""]) if line[-1][1] else line[-1].__setitem__(0, line[-1][0] + gap)
            line.append([t, mark])
    return line


size = lambda items: sum(len(t) for t, _ in words(items))


def statements(items):
    """Cuts at every full stop, before every keyword of START, and around a { } that stands alone."""
    parts, now, deep = [], [], 0
    for i, p in enumerate(items):
        before = now[-1] if now else None
        word = "" if is_group(p) else p[0].upper()
        if is_group(p):
            alone = before is not None and deep == 0 and (is_group(before) or (before[0].upper() not in BEFORE_GROUP and now[0][0].upper() != "VALUES"))
        else:
            closed = before is not None and (is_group(before) or (before[0] == ")" and now[0][0].upper() in ("FILTER", "BIND")))
            alone = before is not None and deep == 0 and (word in START or (closed and word not in ("UNION", ".")))
        if alone:
            parts.append(now)
            now = []
        now.append(p)
        if not is_group(p):
            deep += (p[0] == "(") - (p[0] == ")")
            if word == "." and deep == 0:
                parts.append(now)
                now = []
    return parts + ([now] if now else [])


def lay(items, indent):
    if indent + size(items) <= WIDTH:
        return [[indent, words(items)]]
    cuts = [i + 1 for i, p in enumerate(items[:-1]) if p[0] == ";"]
    if cuts:        # one thing with several properties: a line for each
        return [line for a, z in zip([0, *cuts], [*cuts, len(items)]) for line in lay(items[a:z], indent + (2 if a else 0))]
    out, now = [], []
    for p in items:
        if is_group(p) and indent + size([*now, p]) > WIDTH:
            out.append([indent, words([*now, ["{", "", p[1]]])])
            for part in statements(p[2]):
                out += lay(part, indent + 2)
            now = [["}", "", p[3]]]
        else:
            now.append(p)
    return out + ([[indent, words(now)]] if now else [])


def sparql_lines(sparql, names=frozenset()):
    """names: the names to mark. Empty for the graph without meaning."""
    try:
        out = [line for part in statements(tree(pieces(sparql, names))) for line in lay(part, 0)]
        if squeeze("".join(t for _, line in out for t, _ in line)) == squeeze(sparql) and "#" not in re.sub(r"<[^<>\s]*>", "", sparql):
            return out
    except ValueError:
        pass
    return part3.as_it_came(sparql)


def lines(setup, sent, measures, names):
    if not isinstance(sent, str) or not sent.strip():
        return None
    if setup == "page":
        return part3.sql_lines(sent, own=True)
    if setup == "powerbi":
        return part3.dax_lines(sent, measures)
    return sparql_lines(sent, names if setup == "ontology" else frozenset())
