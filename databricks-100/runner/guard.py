"""Lets one SELECT or WITH statement through, on the tables or the metric views of one schema. Everything else is refused, in words the AI can use.
The guard of Part 6, because it knows the words of Databricks. The schemas of the metric views hold nothing else, so a schema is enough here too."""
import re

CATALOG = "acme"

TOKEN = re.compile(r"""
    (?P<space>\s+) | (?P<comment>--[^\n]*)
  | (?P<raw>[rR](?:'[^']*'|"[^"]*"))
  | (?P<text>'(?:[^'\\]|\\.|'')*'|"(?:[^"\\]|\\.|"")*")
  | (?P<quoted>`(?:[^`]|``)*`)
  | (?P<number>(?<![\w])\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\w*)
  | (?P<word>[^\W\d]\w*)
  | (?P<sign><=>|<>|!=|<=|>=|\|\||->|::|[-+*/%=<>!.,()\[\]{}:?&|^~;@])
""", re.X | re.S)
WRITES = {"insert", "update", "delete", "merge", "create", "drop", "alter", "truncate", "into"}
TABLE_FUNCTIONS = {"explode", "explode_outer", "posexplode", "posexplode_outer", "inline", "inline_outer", "range", "stack", "sequence", "values"}
CLOSED = re.compile(r"^(ai_\w+|read_\w+|http_request|remote_query|(try_)?secret|list_secrets|identifier|(try_)?reflect|java_method|event_log|table_changes|vector_search|cloud_files\w*|from_\w*file|query_history|get_warehouse\w*)$")
SCHEMAS = {"acme_raw", "acme_clean", "acme_star", "acme_view", "acme_view_extras", "acme_view_note", "acme_parts", "workspace", "information_schema", "system", "samples", "default", "hive_metastore", "main"}
ENDS_FROM = {"where", "group", "order", "having", "limit", "union", "intersect", "except", "minus", "select", "window", "qualify", "sort", "cluster", "distribute", "offset"}
FROM_INSIDE = {"extract", "trim", "ltrim", "rtrim", "substring", "substr", "overlay", "position"}


class NotAllowed(Exception):
    pass


def tokens(sql):
    out, at = [], 0
    while at < len(sql):
        if sql.startswith("/*", at):        # comments can be nested
            depth, at = 1, at + 2
            while depth:
                step = re.compile(r"/\*|\*/").search(sql, at)
                if not step:
                    raise NotAllowed("A comment is not closed.")
                depth, at = depth + (1 if step.group() == "/*" else -1), step.end()
            out.append(("space", " "))
            continue
        m = TOKEN.match(sql, at)
        if not m:
            raise NotAllowed(f"The statement holds something that is not allowed here: {sql[at:at + 12]!r}")
        kind = m.lastgroup
        out.append(("space", " ") if kind == "comment" else (kind, m.group()))
        at = m.end()
    return out


def check(sql, schema):
    """Gives back the statement without comments and without the last semicolon, or raises NotAllowed."""
    what = "the metric views" if schema.startswith("acme_view") else "the tables"
    if not isinstance(sql, str) or not sql.strip():
        raise NotAllowed("The reply holds no SQL statement.")
    if len(sql) > 20_000:
        raise NotAllowed("The statement is too long.")
    every = tokens(sql)
    while every and (every[-1][0] == "space" or every[-1][1] == ";"):
        every.pop()
    clean = "".join(" " if k == "space" and "\n" not in t else t for k, t in every).strip()
    t = [(k, x) for k, x in every if k != "space"]
    if not t or t[0][0] != "word" or t[0][1].lower() not in ("select", "with"):
        raise NotAllowed("Only one SELECT statement, or WITH and SELECT, is allowed.")
    low = [x.lower() if k == "word" else x[1:-1].replace("``", "`").lower() if k == "quoted" else x for k, x in t]
    kind = [k for k, _ in t]
    if ";" in [x for k, x in t if k == "sign"]:
        raise NotAllowed("Only one statement at a time is allowed.")
    is_name = lambda i: 0 <= i < len(t) and kind[i] in ("word", "quoted")
    sign = lambda i, s: 0 <= i < len(t) and kind[i] == "sign" and t[i][1] == s
    for i, x in enumerate(low):
        after_dot = sign(i - 1, ".")
        if kind[i] == "word" and x in WRITES and not after_dot:
            raise NotAllowed(f"{x.upper()} is not allowed. The data can only be read.")
        if is_name(i) and sign(i + 1, "(") and CLOSED.match(x):
            raise NotAllowed(f"The function {x} is not allowed.")
        if is_name(i) and x in SCHEMAS and x != schema and sign(i + 1, "."):
            raise NotAllowed(f"Only {what} of {schema} can be read, not {x}.")
    levels, want = [{"from": False, "opener": ""}], False        # want: a table has to come next
    i = 0
    while i < len(t):
        x, level = low[i], levels[-1]
        if want:
            if kind[i] == "word" and x == "lateral":
                i += 1
                continue
            want = False
            if is_name(i) and x not in ("select", "with"):
                parts = [x]
                while sign(i + 1, ".") and is_name(i + 2):
                    parts.append(low[i + 2])
                    i += 2
                if sign(i + 1, "("):
                    if len(parts) > 1 or parts[0] not in TABLE_FUNCTIONS:
                        raise NotAllowed(f"{'.'.join(parts)} cannot be read from.")
                elif len(parts) == 2 and parts[0] != schema or len(parts) == 3 and parts[:2] != [CATALOG, schema] or len(parts) > 3:
                    raise NotAllowed(f"Only {what} of {schema} can be read, not {'.'.join(parts)}.")
                if x == "values":        # rows typed by hand: the commas after it are not tables
                    level["from"] = False
                i += 1
                continue
            if kind[i] in ("text", "raw", "number"):
                raise NotAllowed("After FROM there has to be the name of a table.")
        if sign(i, "("):
            levels.append({"from": False, "opener": low[i - 1] if is_name(i - 1) else ""})
            if level["from"] and i and (low[i - 1] in ("from", "join", ",", "lateral") or sign(i - 1, "(")):
                levels[-1]["from"] = want = not (i + 1 < len(t) and low[i + 1] in ("select", "with"))
        elif sign(i, ")"):
            if len(levels) > 1:
                levels.pop()
        elif sign(i, ",") and level["from"]:
            want = True
        elif kind[i] == "word" and not sign(i - 1, "."):
            if x == "from" and level["opener"] not in FROM_INSIDE and low[i - 1] != "distinct":
                level["from"] = want = True
            elif x == "join":
                level["from"] = want = True
            elif x == "table":
                want = True
            elif x in ENDS_FROM:
                level["from"] = False
        i += 1
    return clean
