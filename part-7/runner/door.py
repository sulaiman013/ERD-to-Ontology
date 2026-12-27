"""The two doors to Snowflake: SQL for reading, and search and open in my ontology. Both keep what they got and never ask the same thing twice.

When the service is gone or a limit is reached, Stop is raised. It is never handed to the AI as an error of its own.
Every real call is one line in usage.jsonl, with its time.
"""
import json
import re
import sys
import threading
import time

import guard
from common import PART7, PLACES, STAR, VIEWS, WITHOUT_LAYER, Stop, digest, load, module, save

plain, words = (getattr(module("plain", PART7 / "ontology/plain.py"), f) for f in ("plain", "words"))

ROW_LIMIT = 10_000
SECONDS = 90            # for one statement
AT_ONCE = 8
LIMIT = re.compile(r"resource monitor|exceeded its quota|quota|trial (has )?(ended|expired)|account (is )?(suspended|locked)|cannot be resumed", re.I)
SHOWN = 10              # entries that a search shows, as in Part 6


class Failed(Exception):
    """The statement or the search did not work, and the AI may read why."""


def snow():
    if str(PART7) not in sys.path:
        sys.path.append(str(PART7))
    import snow as found
    return found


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


class Sql:
    """run_ is snow.run, or a fake in the tests. stamp: a fingerprint of the data, so that old results are not used after a rebuild."""

    def __init__(self, run_=None, stamp=None, pause=time.sleep):
        self.run_, self.pause = run_ or snow().run, pause
        self.stamp = stamp if stamp is not None else self.state()
        self.kept, self.slots, self.stopped, self.here = Kept("sql"), threading.Semaphore(AT_ONCE), "", threading.local()

    def state(self):
        """Fingerprints of all rows of the raw and the clean tables, the star and the ontology, and of the views."""
        out = {}
        tables = self.run_("SELECT table_schema, table_name FROM information_schema.tables WHERE table_schema IN ('ACME_RAW', 'ACME_CLEAN', 'ACME_STAR', 'ACME_ONTOLOGY') AND table_type = 'BASE TABLE' ORDER BY 1, 2")["rows"]
        parts = [f"SELECT '{s}.{t}' AS name, HASH_AGG(*)::STRING AS mark FROM {s}.{t}" for s, t in tables]
        for name, mark in self.run_(" UNION ALL ".join(parts) + " ORDER BY 1")["rows"]:
            out.setdefault(name.split(".")[0].lower(), []).append(f"{name} {mark}")
        out = {schema: digest("\n".join(marks))[:16] for schema, marks in out.items()}
        for view in VIEWS:
            out[view] = digest(self.run_(f"SELECT GET_DDL('SEMANTIC_VIEW', '{view}', TRUE)")["rows"][0][0])[:16]
        return out

    def stop(self, why):
        self.stopped = why
        raise Stop(why)

    def run(self, statement, place, who="", values=None, inside=False):
        """{"columns", "rows", "more", "ms", "kept"}. Raises Failed with a text for the AI, guard.NotAllowed, or Stop.
        inside: a statement of our own for the ontology, which the guard does not have to see."""
        clean = statement if inside else guard.check(statement, place)
        stamp = {**self.stamp, **{v: f"{self.stamp.get(STAR)} {self.stamp.get(v)}" for v in VIEWS}}.get(place, "")
        value, kept = self.kept.get(f"{place}\n{stamp}\n{clean}\n{json.dumps(values)}", lambda: self.really(clean, place, who, values))
        if value.get("error"):
            raise Failed(value["error"])
        return {**value, "kept": kept}

    def really(self, statement, place, who, values):
        schema = place.split(".")[0]
        with self.slots:
            said = ""
            for wait in (3, 10, 30, None):
                if self.stopped:
                    raise Stop(self.stopped)
                start = time.time()
                try:
                    if getattr(self.here, "schema", None) != schema:
                        self.run_(f"USE SCHEMA {schema}")
                        self.here.schema = schema
                    a = self.run_(statement, values, ROW_LIMIT, SECONDS)
                    note_use(kind="ontology" if schema == "acme_ontology" else "sql", who=who, ms=a["ms"], ok=True, statement=digest(statement)[:12])
                    return {"columns": a["columns"], "rows": a["rows"], "more": a["more"], "ms": a["ms"]}
                except Exception as error:
                    said = " ".join(str(error).split())
                    note_use(kind="sql", who=who, ms=round((time.time() - start) * 1000), ok=False, statement=digest(statement)[:12])
                    if LIMIT.search(said):
                        self.stop(f"Snowflake does not go on: {said[:200]}")
                    if self.missing(said, schema):
                        self.stop(f"the data is not there: {said[:200]}")
                    if getattr(error, "number", None) == 604 or "timeout" in said.lower():
                        return {"error": f"The query ran longer than {SECONDS} seconds and was stopped."}
                    if not getattr(error, "gone", False):
                        return {"error": said[:700]}
                    self.here.schema = None
                if wait is None:
                    break
                self.pause(wait)
            self.stop(f"Snowflake does not answer: {said[:200]}")

    @staticmethod
    def missing(text, schema):
        """A table that belongs there is missing: somebody is building the data again. That is not a mistake of the AI."""
        name = re.search(r"Object '([^']+)' does not exist", text)
        known = load(PLACES["context"])["tables"].get(schema, {}) if name and PLACES["context"].exists() else {}
        return bool(name) and name[1].split(".")[-1].strip('"').lower() in known

    def dates(self, schema, columns):
        """First and last day of every date in the schema, in one statement. columns: [(table, column)]"""
        if not columns:
            return []
        one = "SELECT '{0}.{1}' AS name, CAST(MIN({1}) AS STRING) AS first, CAST(MAX({1}) AS STRING) AS last FROM {2}.{0}"
        return self.run(" UNION ALL ".join(one.format(t, c, schema) for t, c in columns), schema, "dates")["rows"]


class Ontology:
    """My ontology, in Snowflake tables: search and open. Both are SQL, no AI is behind them."""

    def __init__(self, sql):
        self.sql = sql

    def search(self, query, who=""):
        a = self.sql.run(f"SELECT name, summary, TO_JSON(synonyms) AS synonyms FROM TABLE(acme_ontology.search(%s)) ORDER BY score DESC, name LIMIT {SHOWN}", "acme_ontology", who, [query], inside=True)
        return [{"name": n, "summary": s, "synonyms": json.loads(w)} for n, s, w in a["rows"]], a["kept"]

    def open(self, name, who=""):
        a = self.sql.run("SELECT name, kind, definition, formula FROM acme_ontology.entries WHERE LOWER(name) = LOWER(%s) AND status = 'APPROVED'", "acme_ontology", who, [name], inside=True)
        if not a["rows"]:
            raise Failed(f"There is no entry called {name}. A search shows the names.")
        near = self.sql.run("SELECT reads, name, summary FROM TABLE(acme_ontology.neighbours(%s)) ORDER BY reads, name", "acme_ontology", who, [a["rows"][0][0]], inside=True)
        if who in WITHOUT_LAYER:        # this setup has no semantic layer, so it does not read its field names. who: the setup that asks
            a["rows"] = [[*a["rows"][0][:2], plain(a["rows"][0][2]), words(a["rows"][0][3] or "") or None]]
        return dict(zip(("name", "kind", "definition", "formula"), a["rows"][0])) | {"neighbours": [dict(zip(("reads", "name", "summary"), r)) for r in near["rows"]]}, a["kept"]
