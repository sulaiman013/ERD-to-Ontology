"""The two doors to Fabric: queries for reading (T-SQL on the tables, DAX on the semantic model), and search and open in Fabric's own ontology,
read once before the freeze. Both keep what they got and never ask the same thing twice, as on every platform.

When the service is gone or a limit is reached, Stop is raised. It is never handed to the AI as an error of its own.
Every real call is one line in usage.jsonl, with its time.
"""
import concurrent.futures as cf
import json
import re
import sys
import threading
import time

import guard
from common import CLEAN, EXTRAS, OURS, PLACES, RAW, STAR, VIEW, VIEW_NOTE, VIEWS, WITHOUT_LAYER, Stop, digest, load, module, save

_plain = module("plain", OURS / "ontology/plain.py")        # the same program on every platform
plain, words = _plain.plain, _plain.words
tsql = module("tsql", OURS / "layer/tsql.py")

ROW_LIMIT = 10_000
SECONDS = 90            # for one statement
AT_ONCE = 4             # as on Databricks
LAYER = ("layer", "layer_ontology", "layer_text", "layer_note")        # their SQL is written by the semantic layer, and tsql.py turns it into T-SQL
SHOWN = 10             # entries of one search at most, as on Snowflake


class Failed(Exception):
    """The statement or the search did not work, and the AI may read why."""


def fabric():
    if str(OURS) not in sys.path:
        sys.path.append(str(OURS))
    import fabric as found
    return found


def make_model():
    return sys.modules.get("make_model") or module("make_model", OURS / "model/make_model.py")


def hidden():
    m = make_model()
    shown = {(t, n) for t, n, *_ in m.details()}
    return {t: {c for c in columns if (t, c) not in shown} for t, columns in m.HIDDEN.items()}


class Kept:
    """Results on disk. Two threads that ask the same thing at the same time cause one call."""

    def __init__(self, name):
        self.folder, self.lock, self.busy = PLACES["home"] / "cache" / name, threading.Lock(), {}

    def get(self, key, make):
        path = self.folder / f"{digest(key)[:40]}.json"
        with self.lock:
            mine = self.busy.setdefault(path.name, threading.Lock())
        with mine:
            if path.exists():
                return load(path)["value"], True
            value = make()
            save(path, {"key": key, "value": value})
            return value, False


def note_use(**line):
    path = PLACES["home"] / "usage.jsonl"
    with note_use.lock:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({"at": round(time.time(), 1), **line}) + "\n")


note_use.lock = threading.Lock()


def really_run(statement, place, most, seconds):
    """DAX for a model, T-SQL for a schema."""
    return fabric().dax(statement, place, most) if place in VIEWS else fabric().run(statement, place, most, seconds)


class Sql:
    """run_ is really_run, or a fake in the tests. stamp: a fingerprint of the data, so that old results are not used after a rebuild."""

    def __init__(self, run_=None, stamp=None, pause=time.sleep):
        self.run_, self.pause = run_ or really_run, pause
        self.stamp = stamp if stamp is not None else self.state()
        self.kept, self.slots, self.stopped, self.hidden = Kept("sql"), threading.Semaphore(AT_ONCE), "", None

    def state(self):
        """Fingerprints of every table, from the log that Delta keeps beside it (a change of the data is a new file there), and of the models as Fabric gives them back. Costs no query."""
        out, f = {}, fabric()
        try:
            def one(place):
                log = f"Tables/{place}/_delta_log"
                return [place] + [name for name, _ in sorted(f.folder(log)) if name.endswith(".json")] + [digest(f.download(f"{log}/{'0' * 20}.json"))]
            f.item(f.LAKEHOUSE, "Lakehouse"), f.token("onelake")        # once, before the threads start
            with cf.ThreadPoolExecutor(8) as pool:
                for schema in (RAW, CLEAN, STAR, "acme_parts"):
                    tables = [f"{schema}/{name}" for name, is_folder in sorted(f.folder(f"Tables/{schema}")) if is_folder]
                    out[schema] = digest("\n".join(x for marks in pool.map(one, tables) for x in marks))[:16]
            kinds = {name: kind for kind, name in make_model().MODELS.items()}
            for model in VIEWS:
                out[model] = digest(make_model().read_back(kinds[model]))[:16]
        except f.FabricError as error:
            if error.gone:
                self.stop(f"Fabric does not go on: {str(error)[:200]}")
            raise
        return out

    def stop(self, why):
        self.stopped = why
        raise Stop(why)

    def names(self, place):
        c = load(PLACES["context"]) if PLACES["context"].exists() else {"tables": {}}
        return {about["name"] for about in c["tables"].get(place, {}).values()}

    def run(self, statement, place, who=""):
        """{"columns", "rows", "more", "ms", "kept"}. Raises Failed with a text for the AI, guard.NotAllowed, or Stop."""
        if place in VIEWS:
            self.hidden = self.hidden or hidden()
            clean = guard.check_dax(statement, self.hidden)
        else:
            clean = guard.check(tsql.translate(statement) if who in LAYER else statement, place, self.names(place))
        found = self.ask(clean, place, who)
        return tsql.typed(found) if who in LAYER else found

    def ask(self, clean, place, who):
        stamp = self.stamp.get(place, "") + (f" {self.stamp.get(STAR)} {self.stamp.get('acme_parts')}" if place in VIEWS else "")
        value, kept = self.kept.get(f"{place}\n{stamp}\n{clean}", lambda: self.really(clean, place, who))
        if value.get("error"):
            raise Failed(value["error"])
        return {**value, "kept": kept}

    def really(self, statement, place, who):
        with self.slots:
            said = ""
            for wait in (3, 10, 30, None):
                if self.stopped:
                    raise Stop(self.stopped)
                start = time.time()
                kind = "dax" if place in VIEWS else "sql"
                try:
                    a = self.run_(statement, place, ROW_LIMIT, SECONDS)
                    note_use(kind=kind, who=who, ms=a["ms"], ok=True, statement=digest(statement)[:12])
                    return {"columns": a["columns"], "rows": a["rows"], "more": a["more"], "ms": a["ms"]}
                except Exception as error:
                    said = " ".join(str(error).split())
                    note_use(kind=kind, who=who, ms=round((time.time() - start) * 1000), ok=False, statement=digest(statement)[:12])
                    if getattr(error, "limit", False):
                        self.stop(f"a limit of the capacity or of the sign-in: {said[:200]}")
                    if self.missing(said, place):
                        self.stop(f"the data is not there: {said[:200]}")
                    if getattr(error, "slow", False):
                        return {"error": f"The query ran longer than {SECONDS} seconds and was stopped."}
                    if not getattr(error, "gone", False):
                        return {"error": said[:700]}
                if wait is None:
                    break
                self.pause(wait)
            self.stop(f"Fabric does not answer: {said[:200]}")

    def missing(self, text, schema):
        """A table that belongs there is missing: somebody is building the data again. That is not a mistake of the AI. Capitals count here."""
        name = re.search(r"Invalid object name '" + schema + r"\.(\w+)'", text)
        return bool(name) and name[1] in self.names(schema)

    def dates(self, schema, columns):
        """First and last day of every date in the schema, in one statement. columns: [(table, column)], both in small letters as everywhere in the texts."""
        if not columns:
            return []
        about = load(PLACES["context"])["tables"][schema]
        real = lambda t, c: next(x for x in about[t]["columns"] if x.lower() == c)
        one = "SELECT '{0}.{1}' AS name, CAST(MIN({2}) AS varchar(10)) AS first_day, CAST(MAX({2}) AS varchar(10)) AS last_day FROM {3}.{4}"
        return self.run(" UNION ALL ".join(one.format(t, c, real(t, c), schema, about[t]["name"]) for t, c in columns), schema, "dates")["rows"]


class Ontology:
    """Fabric's own ontology (Fabric IQ): search and open. Its words were read once from Fabric, before the freeze, and stand in ../ontology/live.json with
    their hash (../ontology/live.py). Fabric has no search without an AI of Microsoft, so the search is ours (../ontology/reader.py), by the same rule as on
    Snowflake. Names of tables, columns and joins are not in the words, so they reach nobody.
    What is the same on every platform: nothing is asked twice, and a setup without a layer does not read the layer's field names."""

    def __init__(self, sql, look=None, read=None, stamp=None):
        if look is None and PLACES["live"].exists():
            self.book, stamp = module("reader_of_the_ontology", OURS / "ontology/reader.py").book(PLACES["live"])
            look, read = self.book.look, self.book.read
        self.sql, self.look, self.read, self.stamp, self.kept = sql, look, read, stamp, Kept("ontology")

    def ready(self):
        return bool(self.look and self.read and self.stamp)

    def really(self, what, words_, who):
        if not self.ready():
            self.sql.stop("the words of Fabric's ontology are not there, see ../ontology/live.py")
        note_use(kind="ontology", who=who, tool=what, ms=0, ok=True)
        return (self.look if what == "search" else self.read)(words_)

    def search(self, query, who=""):
        found, kept = self.kept.get(json.dumps([self.stamp, "search", query], ensure_ascii=False), lambda: self.really("search", query, who))
        return found[:SHOWN], kept

    def open(self, name, who=""):
        found, kept = self.kept.get(json.dumps([self.stamp, "open", name.lower()], ensure_ascii=False), lambda: self.really("open", name, who))
        if not found:
            raise Failed(f"There is no entry called {name}. A search shows the names.")
        if who in WITHOUT_LAYER:        # this setup has no semantic layer, so it does not read its field names. who: the setup that asks
            found = {**found, "definition": plain(found["definition"]), "formula": words(found["formula"] or "") or None}
        return found, kept
