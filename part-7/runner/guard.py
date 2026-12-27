"""Lets one SELECT or WITH statement through, on one schema or on one semantic view. Everything else is refused, in words the AI can use."""
import re

TOKEN = re.compile(r"""
    (?P<space>\s+) | (?P<comment>--[^\n]*|//[^\n]*|/\*.*?\*/)
  | (?P<text>'(?:[^'\\]|\\.|'')*')
  | (?P<quoted>"(?:[^"]|"")*")
  | (?P<number>(?<![\w])\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\w*)
  | (?P<word>[^\W\d]\w*)
  | (?P<sign><>|!=|<=|>=|=>|\|\||->|::|[-+*/%=<>.,()\[\]:?|;{}])
""", re.X | re.S)
WRITES = {"insert", "update", "delete", "merge", "create", "drop", "alter", "truncate", "into", "grant", "revoke", "call", "execute", "copy", "put"}
TABLE_FUNCTIONS = {"generator", "flatten", "split_to_table"}
CLOSED = re.compile(r"^(ai_\w+|get_ddl|result_scan|infer_schema|external_\w+|query_history\w*|get_presigned_url|build_\w*file_url|get_stage_location|to_file|cortex\w*|complete|embed_\w+|identifier)$")
SCHEMAS = {"acme_raw", "acme_clean", "acme_star", "acme_view", "acme_ontology", "information_schema", "snowflake", "snowflake_sample_data", "public", "account_usage", "cortex"}
ENDS_FROM = {"where", "group", "order", "having", "limit", "union", "intersect", "except", "minus", "select", "window", "qualify", "offset", "fetch", "metrics", "dimensions", "facts"}
FROM_INSIDE = {"extract", "trim", "ltrim", "rtrim", "substring", "substr", "position"}


class NotAllowed(Exception):
    pass


def tokens(sql):
    out, at = [], 0
    while at < len(sql):
        if sql.startswith("/*", at) and "*/" not in sql[at + 2:]:
            raise NotAllowed("A comment is not closed.")
        m = TOKEN.match(sql, at)
        if not m:
            raise NotAllowed(f"The statement holds something that is not allowed here: {sql[at:at + 12]!r}")
        out.append(("space", " ") if m.lastgroup == "comment" else (m.lastgroup, m.group()))
        at = m.end()
    return out


def check(sql, place):
    """Gives back the statement without comments and without the last semicolon, or raises NotAllowed.
    place: a schema such as acme_star, or one semantic view such as acme_view.insurance."""
    if not isinstance(sql, str) or not sql.strip():
        raise NotAllowed("The reply holds no SQL statement.")
    if len(sql) > 20_000:
        raise NotAllowed("The statement is too long.")
    schema, _, view = place.partition(".")
    only = f"Only the semantic view {place} can be read" if view else f"Only the tables of {schema} can be read"
    every = tokens(sql)
    while every and (every[-1][0] == "space" or every[-1][1] == ";"):
        every.pop()
    clean = "".join(" " if k == "space" and "\n" not in t else t for k, t in every).strip()
    t = [(k, x) for k, x in every if k != "space"]
    if not t or t[0][0] != "word" or t[0][1].lower() not in ("select", "with"):
        raise NotAllowed("Only one SELECT statement, or WITH and SELECT, is allowed.")
    low = [x.lower() if k == "word" else x[1:-1].replace('""', '"').lower() if k == "quoted" else x for k, x in t]
    kind = [k for k, _ in t]
    if ";" in [x for k, x in t if k == "sign"]:
        raise NotAllowed("Only one statement at a time is allowed.")

    def is_name(i):
        return 0 <= i < len(t) and kind[i] in ("word", "quoted")

    def sign(i, s):
        return 0 <= i < len(t) and kind[i] == "sign" and t[i][1] == s

    def path(i):
        """The name that starts here, in parts, and where it ends."""
        parts = [low[i]]
        while sign(i + 1, ".") and is_name(i + 2):
            parts.append(low[i + 2])
            i += 2
        return parts, i

    def is_view(parts):
        return parts[-1] == view and parts[:-1] in ([], [schema], ["acme", schema])
    own = {low[i] for i in range(len(t)) if is_name(i) and (low[i + 1:i + 2] == ["as"] and sign(i + 2, "(") or sign(i + 1, "("))}      # WITH name AS ( , WITH name (columns)
    for i, x in enumerate(low):
        after_dot = sign(i - 1, ".")
        if kind[i] == "word" and x in WRITES and not after_dot and not sign(i + 1, "("):
            raise NotAllowed(f"{x.upper()} is not allowed. The data can only be read.")
        if is_name(i) and sign(i + 1, "(") and CLOSED.match(x):
            raise NotAllowed(f"The function {x} is not allowed.")
        if is_name(i) and x in SCHEMAS and x != schema and sign(i + 1, ".") and not after_dot:
            raise NotAllowed(f"{only}, not {x}.")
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
                parts, i = path(i)
                if sign(i + 1, "("):
                    if parts == ["semantic_view"]:
                        inner = path(i + 2)[0] if is_name(i + 2) else []
                        if not view or not inner or not is_view(inner):
                            raise NotAllowed(f"{only}{', not ' + '.'.join(inner) if inner else ''}.")
                    elif parts == ["table"] and low[i + 2:i + 3] and low[i + 2] in TABLE_FUNCTIONS or parts[-1:] == ["values"] or len(parts) == 1 and parts[0] in TABLE_FUNCTIONS:
                        level["from"] = level["from"] and parts[-1] != "values"
                    else:
                        raise NotAllowed(f"{'.'.join(parts)} cannot be read from.")
                elif view:
                    if not is_view(parts) and not (len(parts) == 1 and parts[0] in own):
                        raise NotAllowed(f"{only}, not {'.'.join(parts)}.")
                elif len(parts) == 2 and parts[0] != schema or len(parts) == 3 and parts[:2] != ["acme", schema] or len(parts) > 3:
                    raise NotAllowed(f"{only}, not {'.'.join(parts)}.")
                if parts[-1] == "values":        # rows typed by hand: the commas after it are not tables
                    level["from"] = False
                i += 1
                continue
            if kind[i] in ("text", "number"):
                raise NotAllowed("After FROM there has to be the name of a table.")
        if sign(i, "("):
            levels.append({"from": False, "opener": low[i - 1] if is_name(i - 1) else ""})
            if level["from"] and i and (low[i - 1] in ("from", "join", ",", "lateral") or sign(i - 1, "(")):
                levels[-1]["from"] = want = not (i + 1 < len(t) and low[i + 1] in ("select", "with", "values"))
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
            elif x in ENDS_FROM:
                level["from"] = False
        i += 1
    return clean
