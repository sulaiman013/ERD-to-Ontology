"""Turns a choice of measures, columns, filters and sort order into one DAX query. For the level 'measures_only'.

    python translate.py --check     sends one harmless query of every kind to the open model, to prove that the DAX is valid

It never repairs a choice and never guesses. Anything it does not know is a ChoiceError, and the chatbot gets its one retry with that text.
The filters are the ones Power BI itself has: "In", "NotIn" and the conditions of its advanced filter, on a column or on a measure.
https://learn.microsoft.com/javascript/api/overview/powerbi/control-report-filters
"""
import argparse
import datetime
import json
import pathlib
import re
import sys
from decimal import Decimal

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_context import dax_column, load_engine, load_model, offered  # noqa: E402

COMPARE = ("=", "<>", "<", "<=", ">", ">=")
TEXT_ONLY = ("contains", "does not contain", "starts with", "does not start with")
OPERATORS = COMPARE + ("in", "not in") + TEXT_ONLY + ("is blank", "is not blank")
KEYS = {"action", "message", "measures", "group_by", "filters", "order", "limit"}


class ChoiceError(Exception):
    pass


def fail(text):
    raise ChoiceError(text)


def literal(value, kind, label):
    """A value as DAX. It must already have the type of the column: "2022" is not 2022."""
    number = isinstance(value, (int, float)) and not isinstance(value, bool)
    if kind in ("integer", "decimal"):
        return format(Decimal(repr(value)), "f") if number else fail(f"{label} holds numbers, but the value {json.dumps(value)} is not a number.")
    if kind == "boolean":
        return ("TRUE()" if value else "FALSE()") if isinstance(value, bool) else fail(f"{label} is true or false, but the value is {json.dumps(value)}.")
    if not isinstance(value, str):
        return fail(f"{label} holds {'dates' if kind == 'date' else 'text'}, but the value {json.dumps(value)} is not in quotes.")
    if kind == "date":
        try:
            d = datetime.date.fromisoformat(value) if re.fullmatch(r"\d{4}-\d\d-\d\d", value) else None
        except ValueError:
            d = None
        return f"DATE({d.year}, {d.month}, {d.day})" if d else fail(f"{label} holds dates. Write the value as YYYY-MM-DD, not {json.dumps(value)}.")
    return '"' + value.replace('"', '""') + '"'


def condition(ref, kind, operator, value, label):
    """One filter as a DAX condition on ref."""
    if operator in ("is blank", "is not blank"):
        if value is not None:
            fail(f"The operator '{operator}' takes no value.")
        return f"ISBLANK({ref})" if operator == "is blank" else f"NOT (ISBLANK({ref}))"
    if operator in ("in", "not in"):
        if not isinstance(value, list) or not value:
            fail(f"The operator '{operator}' needs a list of values.")
        inside = f"{ref} IN {{{', '.join(literal(v, kind, label) for v in value)}}}"
        return inside if operator == "in" else f"NOT ({inside})"
    if isinstance(value, (list, dict)) or value is None:
        fail(f"The operator '{operator}' needs one value.")
    if operator in COMPARE:
        return f"{ref} {operator} {literal(value, kind, label)}"
    if kind != "text":
        fail(f"The operator '{operator}' works on text only, and {label} holds no text.")
    if operator in ("contains", "does not contain"):
        exact = literal(re.sub(r"([~*?])", r"~\1", value) if isinstance(value, str) else value, kind, label)       # * and ? would be wildcards
        test = f"CONTAINSSTRING({ref}, {exact})"
    else:
        test = f"LEFT({ref}, LEN({literal(value, kind, label)})) = {literal(value, kind, label)}"
    return f"NOT ({test})" if operator.startswith("does not") else test


class Translator:
    def __init__(self, model):
        measures, columns = offered(model)
        self.measures = {m["name"].casefold(): m for m in measures}
        self.columns = {f"{c['table']}[{c['name']}]".casefold(): c for c in columns}

    # DAX itself ignores upper and lower case and the quotes round a table name, so these two are ways to write a name, not repairs.
    def measure(self, name):
        plain = name.strip()
        plain = plain[1:-1] if plain.startswith("[") and plain.endswith("]") else plain
        return self.measures.get(plain.casefold())

    def column(self, name):
        return self.columns.get(re.sub(r"^'((?:[^']|'')+)'\[", lambda m: m.group(1).replace("''", "'") + "[", name.strip()).casefold())

    def names(self, choice, key, find, what):
        given = choice.get(key) or []
        if not isinstance(given, list) or not all(isinstance(n, str) for n in given):
            fail(f"'{key}' must be a list of names.")
        found = []
        for n in given:
            thing = find(n) or fail(f"There is no {what} called {json.dumps(n, ensure_ascii=False)} in the list.")
            if thing in found:
                fail(f"{json.dumps(n, ensure_ascii=False)} is named twice in '{key}'.")
            found.append(thing)
        return found

    def items(self, choice, key, wanted, optional=()):
        given = choice.get(key) or []
        if not isinstance(given, list) or not all(isinstance(i, dict) for i in given):
            fail(f"'{key}' must be a list of objects.")
        for i in given:
            if extra := set(i) - set(wanted) - set(optional):
                fail(f"'{key}' has a key that is not known: {', '.join(sorted(extra))}.")
            if missing := set(wanted) - set(i):
                fail(f"'{key}' needs the key {', '.join(sorted(missing))}.")
            if not isinstance(i["field"], str):
                fail(f"In '{key}', field must be one name.")
        return given

    def translate(self, choice):
        if extra := set(choice) - KEYS:
            fail(f"These keys are not known: {', '.join(sorted(extra))}.")
        measures, groups = self.names(choice, "measures", self.measure, "measure"), self.names(choice, "group_by", self.column, "column")
        if not measures and not groups:
            fail("Choose at least one measure or one column.")
        ref = lambda c: dax_column(c["table"], c["name"])
        # The '@' keeps the result column apart from the measure of the same name.
        result = lambda m: "[@" + m["name"].replace("]", "]]") + "]"

        def chosen(name, key):
            """A field to filter or sort by: a chosen measure or a column."""
            if m := self.measure(name):
                return ("measure", m) if m in measures else fail(f"'{key}' uses the measure {json.dumps(name, ensure_ascii=False)}. Add it to 'measures' first.")
            c = self.column(name) or fail(f"There is no measure or column called {json.dumps(name, ensure_ascii=False)} in the list.")
            return "column", c

        before, after, filtered = {}, [], []
        for f in self.items(choice, "filters", ("field", "operator"), ("value",)):
            if f["operator"] not in OPERATORS:
                fail(f"The operator {json.dumps(f['operator'])} is not known. Use one of: {', '.join(OPERATORS)}.")
            what, thing = chosen(f["field"], "filters")
            if what == "measure":
                after.append(condition(result(thing), "decimal", f["operator"], f.get("value"), thing["name"]))
            else:
                filtered.append(thing)
                before.setdefault(ref(thing), []).append(condition(ref(thing), thing["kind"], f["operator"], f.get("value"), f"{thing['table']}[{thing['name']}]"))
        if not measures and len({c["table"] for c in groups + filtered}) > 1:
            fail("Without a measure, all columns must come from one table, because nothing says how to connect the tables. Add a measure.")

        parts = [ref(c) for c in groups]
        parts += [f"FILTER(VALUES({column}), {' && '.join(tests)})" for column, tests in before.items()]
        parts += ['"@' + m["name"].replace('"', '""') + '", [' + m["name"].replace("]", "]]") + "]" for m in measures]
        query = "SUMMARIZECOLUMNS(\n  " + ",\n  ".join(parts) + "\n)"
        if after:
            query = f"FILTER(\n{query},\n{' && '.join(after)}\n)"

        order = []
        for o in self.items(choice, "order", ("field", "direction")):
            what, thing = chosen(o["field"], "order")
            if what == "column" and thing not in groups:
                fail(f"'order' uses {json.dumps(o['field'], ensure_ascii=False)}. Add it to 'group_by' first.")
            if o["direction"] not in ("asc", "desc"):
                fail("The direction must be asc or desc.")
            order.append((result(thing) if what == "measure" else ref(thing), o["direction"].upper()))
        limit = choice.get("limit")
        if limit is not None:
            if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
                fail("'limit' must be a whole number above zero, or null.")
            if not order:
                fail("'limit' needs 'order': without it, nobody can say which rows stay.")
            query = f"TOPN({limit}, {query}, {', '.join(f'{e}, {d}' for e, d in order)})"
        dax = "EVALUATE\n" + query + ("\nORDER BY " + ", ".join(f"{e} {d}" for e, d in order) if order else "")
        return {"dax": dax, "columns": [f"{c['table']}[{c['name']}]" for c in groups] + [m["name"] for m in measures]}


def samples(translator):
    """One choice of every kind, made from the names in the model and nothing else."""
    first = next(iter(translator.measures.values()))["name"]
    value = {"text": "a", "integer": 1, "decimal": 1.5, "date": "2020-02-29", "boolean": True}
    kinds = {}
    for c in translator.columns.values():
        kinds.setdefault(c["kind"], f"{c['table']}[{c['name']}]")
    yield "every measure alone", [{"measures": [m["name"]]} for m in translator.measures.values()]
    for kind, name in kinds.items():
        for op in OPERATORS:
            if op in TEXT_ONLY and kind != "text":
                continue
            v = None if "blank" in op else [value[kind]] if op in ("in", "not in") else value[kind]
            yield f"{kind} {op}", [{"measures": [first], "group_by": [name], "filters": [{"field": name, "operator": op, "value": v}]}]
        yield f"{kind} without a measure", [{"group_by": [name]}]
        yield f"{kind} sorted and cut", [{"measures": [first], "group_by": [name], "order": [{"field": first, "direction": "desc"}, {"field": name, "direction": "asc"}], "limit": 3}]
    for op in COMPARE + ("in", "not in", "is blank", "is not blank"):
        v = None if "blank" in op else [0, 1] if op in ("in", "not in") else 0
        yield f"measure {op}", [{"measures": [first], "group_by": [next(iter(kinds.values()))], "filters": [{"field": first, "operator": op, "value": v}]}]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--check", action="store_true", required=True)
    a.add_argument("--home", default=str(HERE))
    a = a.parse_args()
    translator, run_dax, bad, n = Translator(load_model(pathlib.Path(a.home) / "context/model.json")), load_engine(a.home), [], 0
    for label, choices in samples(translator):
        for choice in choices:
            n, dax = n + 1, translator.translate(choice)["dax"]
            try:
                run_dax(dax, timeout=30)
            except Exception as e:
                bad.append(f"{label}: {str(e)[:300]}\n{dax}")
    print(f"{n} queries, {len(bad)} failed")
    if bad:
        raise SystemExit("\n\n".join(bad))


if __name__ == "__main__":
    main()
