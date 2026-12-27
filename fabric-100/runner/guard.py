"""Lets one query through and refuses everything else, in words the AI can use. Two languages:

check(sql, schema, tables)    one T-SQL statement, SELECT or WITH, on the tables of one schema
check_dax(query, hidden)      one DAX query on a semantic model, EVALUATE or DEFINE, without the hidden columns

The checks on T-SQL are those of the Databricks folder with the words of T-SQL. One thing is new: T-SQL has no "USE SCHEMA". On Snowflake and
Databricks a table can be named without its schema, so here this program writes the schema in front when it is left out."""
import re

TOKEN = re.compile(r"""
    (?P<space>\s+) | (?P<comment>--[^\n]*)
  | (?P<text>[nN]?'(?:[^']|'')*')
  | (?P<quoted>\[(?:[^\]]|\]\])*\]|"(?:[^"]|"")*")
  | (?P<number>(?<![\w])\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\w*)
  | (?P<word>[^\W\d]\w*)
  | (?P<sign><>|!=|<=|>=|!<|!>|\|\||::|[-+*/%=<>!.,(){}:?&|^~;])
""", re.X | re.S)
WRITES = {"insert", "update", "delete", "merge", "create", "drop", "alter", "truncate", "into", "exec", "execute", "declare", "use", "grant", "deny", "revoke", "waitfor", "shutdown", "backup", "restore", "dbcc", "kill", "copy", "bulk"}
TABLE_FUNCTIONS = {"values", "generate_series", "string_split", "openjson"}
CLOSED = re.compile(r"^(ai_\w+|openrowset|openquery|opendatasource|openxml|xp_\w+|sp_\w+|fn_\w+|object_definition|has_perms_by_name|suser_\w+|user_name|original_login)$")
SCHEMAS = {"acme_raw", "acme_clean", "acme_star", "acme_parts", "acme_ontology", "sys", "information_schema", "queryinsights", "dbo", "guest", "master"}
ENDS_FROM = {"where", "group", "order", "having", "union", "intersect", "except", "select", "window", "qualify", "option", "for", "offset", "fetch"}
FROM_INSIDE = {"extract", "trim", "ltrim", "rtrim", "substring"}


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


def check(sql, schema, tables=()):
    """Gives back the statement without comments and without the last semicolon, every table with its schema, or raises NotAllowed."""
    if not isinstance(sql, str) or not sql.strip():
        raise NotAllowed("The reply holds no SQL statement.")
    if len(sql) > 20_000:
        raise NotAllowed("The statement is too long.")
    every = tokens(sql)
    while every and (every[-1][0] == "space" or every[-1][1] == ";"):
        every.pop()
    place = [n for n, (k, _) in enumerate(every) if k != "space"]        # where each word stands in the whole statement
    t = [every[n] for n in place]
    if not t or t[0][0] != "word" or t[0][1].lower() not in ("select", "with"):
        raise NotAllowed("Only one SELECT statement, or WITH and SELECT, is allowed.")
    low = [x.lower() if k == "word" else x[1:-1].replace("]]", "]").replace('""', '"').lower() if k == "quoted" else x for k, x in t]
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
            raise NotAllowed(f"Only the tables of {schema} can be read, not {x}.")
    own = {low[i] for i in range(len(t)) if is_name(i) and i + 2 < len(t) and low[i + 1] == "as" and sign(i + 2, "(")}        # names given in WITH
    own |= {low[i] for i in range(len(t)) if is_name(i) and sign(i + 1, "(") and any(sign(j, ")") and j + 2 < len(t) and low[j + 1] == "as" and sign(j + 2, "(") and not any(sign(k, "(") for k in range(i + 2, j)) for j in range(i + 2, min(i + 60, len(t))))}
    known, front = {x.lower() for x in tables}, []
    levels, want = [{"from": False, "opener": ""}], False        # want: a table has to come next
    i = 0
    while i < len(t):
        x, level = low[i], levels[-1]
        if want:
            want = False
            if is_name(i) and x not in ("select", "with"):
                parts, first = [x], i
                while sign(i + 1, ".") and is_name(i + 2):
                    parts.append(low[i + 2])
                    i += 2
                if sign(i + 1, "("):
                    if len(parts) > 1 or parts[0] not in TABLE_FUNCTIONS:
                        raise NotAllowed(f"{'.'.join(parts)} cannot be read from.")
                elif len(parts) == 2 and parts[0] != schema or len(parts) > 2:
                    raise NotAllowed(f"Only the tables of {schema} can be read, not {'.'.join(parts)}.")
                elif len(parts) == 1 and x not in own and x in known:
                    front.append(place[first])
                if x == "values":        # rows typed by hand: the commas after it are not tables
                    level["from"] = False
                i += 1
                continue
            if kind[i] in ("text", "number"):
                raise NotAllowed("After FROM there has to be the name of a table.")
        if sign(i, "("):
            levels.append({"from": False, "opener": low[i - 1] if is_name(i - 1) else ""})
            if level["from"] and i and (low[i - 1] in ("from", "join", ",", "apply") or sign(i - 1, "(")):
                levels[-1]["from"] = want = not (i + 1 < len(t) and low[i + 1] in ("select", "with"))
        elif sign(i, ")"):
            if len(levels) > 1:
                levels.pop()
        elif sign(i, ",") and level["from"]:
            want = True
        elif kind[i] == "word" and not sign(i - 1, "."):
            if x == "from" and level["opener"] not in FROM_INSIDE and low[i - 1] != "distinct":
                level["from"] = want = True
            elif x in ("join", "apply"):
                level["from"] = want = True
            elif x in ENDS_FROM:
                level["from"] = False
        i += 1
    front = set(front)
    return "".join((f"{schema}." if n in front else "") + (" " if k == "space" and "\n" not in x else x) for n, (k, x) in enumerate(every)).strip()


DAX_TOKEN = re.compile(r"""(?P<comment>//[^\n]*|--[^\n]*|/\*.*?\*/) | (?P<text>"(?:[^"]|"")*") | (?P<column>(?:'(?:[^']|'')+'|[^\W\d]\w*)?\s*\[(?:[^\]]|\]\])+\]) | (?P<word>[^\W\d][\w.]*) | (?P<rest>.)""", re.X | re.S)


def check_dax(query, hidden):
    """hidden: {table: names of the hidden columns}. Gives back the query without comments, or raises NotAllowed."""
    if not isinstance(query, str) or not query.strip():
        raise NotAllowed("The reply holds no DAX query.")
    if len(query) > 20_000:
        raise NotAllowed("The query is too long.")
    every = [(m.lastgroup, m.group()) for m in DAX_TOKEN.finditer(query)]
    clean = "".join(" " if k == "comment" else x for k, x in every).strip()
    if not re.match(r"(EVALUATE|DEFINE)\b", clean, re.I):
        raise NotAllowed("Only one DAX query is allowed, and it starts with EVALUATE or DEFINE.")
    given = {x[1:-1].lower() for k, x in every if k == "text"}        # names that the query itself gives
    everywhere = {c for names in hidden.values() for c in names}
    for k, x in every:
        if k == "word" and x.upper().startswith("INFO."):
            raise NotAllowed(f"The function {x} is not allowed.")
        if k == "column":
            table, _, name = x.rpartition("[")
            table, name = table.strip().strip("'").lower(), name[:-1].strip().lower()
            if table in hidden and name in hidden[table] or not table and name in everywhere and name not in given:
                raise NotAllowed(f"The column {name} is hidden and cannot be used. Take the numbers from the measures.")
    return clean
