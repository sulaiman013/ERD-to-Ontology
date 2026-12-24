"""Asks the graph.

    from engine import Graph
    graph = Graph()              # the ontology version; Graph(plain=True) for the plain one
    graph.run("SELECT ...")      # {"columns": [...], "rows": [[...], ...]}

Only questions (SELECT and ASK). At most 30 seconds, 200,000 rows and 1 GB of memory. A mistake raises QueryError.

Each question runs in a helper process of its own, for one reason: a question that takes too long can
then be stopped for real, while others go on. The helpers open the graph read only and are used again.
Any number of threads may call run() at the same time.
"""
import atexit
import ctypes
import difflib
import json
import os
import queue
import re
import subprocess
import sys
import threading
import time
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
SECONDS = 30
ROWS = 200_000
MEMORY = 1_000_000_000
HELPERS = 12

NAMESPACES = {True: "http://data.world/schema/insurance/", False: "https://example.org/insurance/"}
OTHER_PREFIXES = {
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "owl": "http://www.w3.org/2002/07/owl#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
}


class QueryError(Exception):
    """The question could not be answered. The message says what to change."""


# ---------------------------------------------------------------------------------------------
# The side that is asked
# ---------------------------------------------------------------------------------------------

class Graph:
    def __init__(self, plain=False):
        self.plain = plain
        self._free = queue.LifoQueue()
        for _ in range(HELPERS):
            self._free.put(None)  # a place for a helper, which starts when it is needed
        self._running = set()
        self._closed = False
        atexit.register(self.close)
        self._free.put(self._checked_first_helper())

    def _checked_first_helper(self):
        """Starts one helper at once, so that a missing graph is noticed here and not later."""
        self._free.get()
        helper = _Helper(self.plain)
        self._running.add(helper)
        return helper

    def run(self, sparql):
        if self._closed:
            raise RuntimeError("This graph is closed.")
        helper = self._free.get()
        try:
            if helper is None:
                helper = _Helper(self.plain)
                self._running.add(helper)
            answer = helper.ask(sparql)
        except BaseException:
            if helper is not None:
                helper.stop()
                self._running.discard(helper)
            helper = None
            raise
        finally:
            self._free.put(helper)
        if "error" in answer:
            raise QueryError(answer["error"])
        return answer

    def close(self):
        self._closed = True
        for helper in list(self._running):
            helper.stop()
        self._running.clear()


class _Helper:
    def __init__(self, plain):
        environment = {**os.environ, "PYTHONUTF8": "1"}
        venv = HERE.parent / ".venv" / "Scripts" / "python.exe"  # it has the graph library
        self.process = subprocess.Popen(
            [str(venv if venv.exists() else sys.executable), str(HERE / "engine.py"), "--helper", "plain" if plain else "full"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, encoding="utf-8", env=environment, cwd=HERE)
        ready = json.loads(self.process.stdout.readline() or '{"error": "The helper did not start."}')
        if "error" in ready:
            self.stop()
            raise RuntimeError(ready["error"])

    def ask(self, sparql):
        too_late = threading.Event()

        def give_up():
            too_late.set()
            self.process.kill()

        timer = threading.Timer(SECONDS, give_up)
        timer.start()
        try:
            self.process.stdin.write(json.dumps(sparql) + "\n")
            self.process.stdin.flush()
            line = self.process.stdout.readline()
        except OSError:
            line = ""
        finally:
            timer.cancel()
        if too_late.is_set():
            raise QueryError(f"Stopped after {SECONDS} seconds. Start from fewer things, avoid two patterns that share "
                             "no variable, and calculate sums in subqueries.")
        if not line:
            raise QueryError("Stopped, because the question needed too much memory. Start from fewer things, and avoid two "
                             "patterns that share no variable.")
        return json.loads(line)

    def stop(self):
        self.process.kill()
        self.process.wait()
        for pipe in (self.process.stdin, self.process.stdout):
            try:
                pipe.close()
            except OSError:
                pass


# ---------------------------------------------------------------------------------------------
# The helper process
# ---------------------------------------------------------------------------------------------

# Text, addresses and comments: what stands inside them is not part of the query itself.
QUIET = re.compile(r'\\.|"""(?:[^"\\]|\\.|"(?!""))*"""|\'\'\'(?:[^\'\\]|\\.|\'(?!\'\'))*\'\'\''
                   r'|"(?:[^"\\\n]|\\.)*"|\'(?:[^\'\\\n]|\\.)*\'|<[^<>"{}|^`\\\s]*>|#[^\n]*', re.S)


def loses_equal_values(bare):
    """Is there a path like :a|:b outside of ( )+ ?

    SPARQL says that :a|:b finds a value twice if both lead to it. Oxigraph 0.5.14 finds it once, and two equal
    amounts of money become one. Inside ( )+ and ( )* nothing is ever counted twice, so there it does no harm.
    """
    for bar in re.finditer(r"(?<!\|)\|(?!\|)", bare):
        depth, harmless = 0, False
        for place in range(bar.end(), len(bare)):
            if bare[place] == "(":
                depth += 1
            elif bare[place] == ")":
                depth -= 1
                if depth < 0:  # the end of a group around the bar
                    depth = 0
                    harmless = harmless or bare[place + 1:place + 2] in ("+", "*")
            elif bare[place] in "{};":
                break
        start = bare.rfind("(", 0, bar.start())
        if not harmless and not (start > 0 and bare[:start].rstrip().endswith("!")):
            return True
    return False


class _Reader:
    def __init__(self, folder, namespace):
        import pyoxigraph
        self.ox = pyoxigraph
        self.namespace = namespace
        self.prefixes = {"": namespace, **OTHER_PREFIXES}
        self.store = pyoxigraph.Store.read_only(str(folder))
        self.functions = {pyoxigraph.NamedNode(namespace + "daysBetween"): self.days_between}
        self.words = {"daysBetween": "Function"}
        for kind in ("Class", "ObjectProperty", "DatatypeProperty"):
            for fact in self.store.quads_for_pattern(None, None, pyoxigraph.NamedNode(OTHER_PREFIXES["owl"] + kind)):
                if fact.subject.value.startswith(namespace):
                    self.words[fact.subject.value.removeprefix(namespace)] = kind

    def days_between(self, first, second):
        """:daysBetween(?from, ?to), a whole number. SPARQL has no function for it."""
        try:
            days = date.fromisoformat(second.value[:10]) - date.fromisoformat(first.value[:10])
        except (AttributeError, ValueError):
            return None
        return self.ox.Literal(days.days)

    # Before the question runs

    def check(self, sparql):
        if not isinstance(sparql, str) or not sparql.strip():
            raise QueryError("The query is empty.")
        if re.search(r"\\u", sparql, re.I):
            raise QueryError("Write the character itself instead of a \\u code.")
        bare = QUIET.sub(lambda m: {"<": "<>", "#": " ", "\\": "\\"}.get(m[0][0], '""'), sparql)
        if "\\" in bare:
            raise QueryError("Leave out the backslash: names here do not need it.")
        used = {word.upper() for word in re.findall(r"(?<![\w?$:\-])[A-Za-z]+(?![\w:\-])", bare)}
        if "SERVICE" in re.sub(r"[?$:][\w\-]+", " ", bare).upper():  # without variables and names, wherever it stands
            raise QueryError("SERVICE is not allowed: this graph does not ask other servers.")
        if used & {"FROM", "GRAPH"}:
            raise QueryError("There is only one graph. Leave out FROM and GRAPH.")
        if used & {"INSERT", "DELETE", "LOAD", "CLEAR", "DROP", "CREATE", "COPY", "MOVE", "ADD"}:
            raise QueryError("This graph can only be read. Use SELECT or ASK.")
        if not used & {"SELECT", "ASK"} or used & {"CONSTRUCT", "DESCRIBE"}:
            raise QueryError("Only SELECT and ASK are possible.")
        if "ASK" not in used and not re.search(r"\bSELECT\s+DISTINCT\b", bare, re.I) and loses_equal_values(bare):
            raise QueryError("Write UNION instead of |, for example { ?x :a ?y } UNION { ?x :b ?y }. Behind | this graph "
                             "counts equal values only once, so a sum would come out too low.")
        self.check_names(sparql, bare)

    def check_names(self, sparql, bare):
        """An unknown name is no mistake in SPARQL, it just finds nothing. Here it is one."""
        quiet = re.sub(r"#[^\n<>]*(?=\n|$)", " ", sparql)
        declared = dict(self.prefixes)
        for prefix, address in re.findall(r"PREFIX\s+([\w\-]*)\s*:\s*<([^>]*)>", quiet, re.I):
            if prefix in self.prefixes and address != self.prefixes[prefix]:
                raise QueryError(f"The prefix {prefix}: stands for <{self.prefixes[prefix]}> here. "
                                 "It is set already, so leave out the PREFIX line.")
            declared[prefix] = address
        body = re.sub(r"PREFIX\s+[\w\-]*\s*:\s*<>", " ", bare, flags=re.I)
        names = {name for prefix, name in re.findall(r"(?<![\w?$:\-])([A-Za-z][\w\-]*)?:([A-Za-z_][\w\-]*)", body)
                 if declared.get(prefix) == self.namespace}
        for part in QUIET.finditer(sparql):
            if part[0].startswith("<" + self.namespace):
                names.add(part[0][1:-1].removeprefix(self.namespace))
        for name in sorted(names - {""}):
            if name not in self.words and not self.exists(name):
                raise QueryError(self.unknown(name))
        for prefix in re.findall(r"(?<![\w?$:\-])([A-Za-z][\w\-]*):[A-Za-z_]", body):
            if prefix not in declared:
                raise QueryError(f"The prefix {prefix}: is unknown. All names of this graph begin with a colon only, "
                                 "for example :Policy. Set already: : rdf: rdfs: owl: xsd:")

    def exists(self, name):
        thing = self.ox.NamedNode(self.namespace + name)
        return next(iter(self.store.quads_for_pattern(thing, None, None)), None) is not None

    def unknown(self, name):
        if re.fullmatch(r"[A-Za-z]+-[\w\-]+", name):
            return f"There is no :{name} in the graph. Look for it by a number or a name instead."
        lower = {word.lower(): word for word in self.words}
        near = difflib.get_close_matches(name.lower(), lower, n=3, cutoff=0.6)
        hint = " Did you mean " + " or ".join(":" + lower[word] for word in near) + "?" if near else ""
        return f"The graph has no class or property :{name}.{hint}"

    # The question itself

    def answer(self, sparql):
        self.check(sparql)
        try:
            result = self.store.query(sparql, prefixes=self.prefixes, custom_functions=self.functions)
        except SyntaxError as error:
            raise QueryError(self.explain(str(error), sparql)) from None
        if isinstance(result, self.ox.QueryBoolean):
            return {"columns": ["answer"], "rows": [[bool(result)]]}
        if not isinstance(result, self.ox.QuerySolutions):
            raise QueryError("Only SELECT and ASK are possible.")
        columns = [variable.value for variable in result.variables]
        rows = []
        for solution in result:
            if len(rows) == ROWS:
                raise QueryError(f"More than {ROWS:,} rows. Count or add up in the query, or use LIMIT.")
            rows.append([self.plain_value(solution[column]) for column in columns])
        return {"columns": columns, "rows": rows}

    def explain(self, error, sparql):
        """The library only gives a place. Show the line, and name the usual reasons."""
        if "unbound" in error:
            return ("The query is not correct SPARQL: a variable in SELECT has no value for a whole group. Every variable in "
                    "SELECT must be in GROUP BY, or inside COUNT, SUM, MIN, MAX, AVG or SAMPLE. To group by a calculation, "
                    "name it in GROUP BY: SELECT ?year (COUNT(*) AS ?n) WHERE { ... } GROUP BY (YEAR(?day) AS ?year)")
        message = "The query is not correct SPARQL."
        place = re.search(r"at (\d+):(\d+)", error)
        lines = sparql.splitlines()
        if place and 0 < int(place[1]) <= len(lines):
            line, column = lines[int(place[1]) - 1], int(place[2]) - 1
            message += f"\nThe mistake is in line {place[1]}, at the mark or just before it: {line[:column].strip()} >>> {line[column:].strip()}"
        else:
            message += f" {error[:200]}"
        if sparql.count("{") != sparql.count("}"):
            message += "\nThe number of { and } is not the same."
        elif sparql.count("(") != sparql.count(")"):
            message += "\nThe number of ( and ) is not the same."
        return message

    def plain_value(self, term):
        """A value as Python has it: number, text, yes or no. A day is text: 2024-12-31. A time span is days."""
        if term is None:
            return None
        if isinstance(term, self.ox.NamedNode):
            for prefix, address in self.prefixes.items():
                if term.value.startswith(address):
                    return f"{prefix}:{term.value.removeprefix(address)}"
            return term.value
        if not isinstance(term, self.ox.Literal):
            return str(term)
        kind = term.datatype.value.removeprefix(OTHER_PREFIXES["xsd"])
        try:
            if kind == "integer":
                return int(term.value)
            if kind in ("decimal", "double", "float"):
                number = float(term.value)
                return int(number) if kind == "decimal" and number.is_integer() else number
            if kind == "dayTimeDuration" and (span := re.fullmatch(r"(-?)P(\d+)D|PT0S", term.value)):
                return int((span[1] or "") + (span[2] or "0"))
        except ValueError:
            pass
        return term.value == "true" if kind == "boolean" else term.value


def memory_used():
    if sys.platform != "win32":
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024)

    class Counters(ctypes.Structure):
        _fields_ = [("size", ctypes.c_ulong), ("faults", ctypes.c_ulong)] + [(f"n{i}", ctypes.c_size_t) for i in range(8)]

    counters = Counters(size=ctypes.sizeof(Counters))
    this_process = ctypes.c_void_p(-1)
    ctypes.windll.kernel32.K32GetProcessMemoryInfo(this_process, ctypes.byref(counters), counters.size)
    return counters.n6  # what this process has reserved for itself


def watch_memory():
    """A question that sorts millions of combinations would fill the whole computer in seconds."""
    while memory_used() < MEMORY:
        time.sleep(0.1)
    os._exit(1)


def helper(version):
    def say(answer):
        print(json.dumps(answer, ensure_ascii=False), flush=True)

    folder = HERE / "graph" / version
    if not folder.exists():
        return say({"error": f"There is no graph yet. Run: python build.py {version}"})
    reader = _Reader(folder, NAMESPACES[version == "plain"])
    threading.Thread(target=watch_memory, daemon=True).start()
    say({"ready": True})
    for line in sys.stdin:
        try:
            say(reader.answer(json.loads(line)))
        except QueryError as error:
            say({"error": str(error)})
        except Exception as error:
            say({"error": f"The question failed: {error}"})


_graphs = {}


def run(sparql, plain=False):
    """The short way: run("SELECT ...")"""
    if plain not in _graphs:
        _graphs[plain] = Graph(plain)
    return _graphs[plain].run(sparql)


if __name__ == "__main__" and "--helper" in sys.argv:
    helper(sys.argv[-1])
elif __name__ == "__main__":
    # python engine.py [plain] "SELECT ..."
    answer = run(sys.argv[-1], plain="plain" in sys.argv[1:-1])
    print("\t".join(answer["columns"]))
    for row in answer["rows"]:
        print("\t".join("" if value is None else str(value) for value in row))
