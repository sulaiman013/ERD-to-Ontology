"""The two doors to Databricks: SQL for reading, and search and open in Unity Ontology. Both keep what they got and never ask the same thing twice,
in the same way as on Snowflake.

When the service is gone or a limit is reached, Stop is raised. It is never handed to the AI as an error of its own.
Every real call is one line in usage.jsonl, with its time.
"""
import concurrent.futures as cf
import json
import re
import sys
import threading
import time
import urllib.error

import guard
from common import OURS, PLACES, STAR, WITHOUT_LAYER, Stop, digest, load, module, save

plain = module("plain", OURS / "ontology/plain.py").plain        # the same program on every platform

ROW_LIMIT = 10_000
SECONDS = 90            # for one statement
AT_ONCE = 4             # one tiny warehouse
SHOWN = 10              # asked for, as on Snowflake. Unity Ontology gave three pages at most, also when 20 were asked for (2026-12-27)


class Failed(Exception):
    """The statement or the search did not work, and the AI may read why."""


def dbx():
    if str(OURS) not in sys.path:
        sys.path.append(str(OURS))
    import dbx as found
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
    """run_ is dbx.run, or a fake in the tests. stamp: a fingerprint of the data, so that old results are not used after a rebuild."""

    def __init__(self, run_=None, stamp=None, pause=time.sleep):
        self.run_, self.pause = run_ or dbx().run, pause
        self.stamp = stamp if stamp is not None else self.state()
        self.kept, self.slots, self.stopped = Kept("sql"), threading.Semaphore(AT_ONCE), ""

    def state(self):
        """Fingerprints of all rows of the raw tables, the cleaned tables and the star, and of the metric views with the plain views behind them."""
        out = {}
        try:
            tables = self.run_("SELECT table_schema, table_name FROM acme.information_schema.tables WHERE table_schema IN ('acme_raw', 'acme_clean', 'acme_star') ORDER BY 1, 2")["rows"]
            parts = [f"SELECT '{s}.{t}' AS name, CAST(SUM(CAST(xxhash64(*) AS DECIMAL(38, 0))) AS STRING) AS mark FROM {s}.{t}" for s, t in tables]
            for name, mark in self.run_(" UNION ALL ".join(parts) + " ORDER BY 1")["rows"]:
                out.setdefault(name.split(".")[0], []).append(f"{name} {mark}")
            for schema, name, text in self.run_("SELECT table_schema, table_name, view_definition FROM acme.information_schema.views WHERE table_schema = 'acme_parts' ORDER BY 1, 2")["rows"]:
                out.setdefault(schema, []).append(f"{name} {text}")
            for schema, name in self.run_("SELECT table_schema, table_name FROM acme.information_schema.tables WHERE table_schema LIKE 'acme_view%' ORDER BY 1, 2")["rows"]:        # metric views have no definition in the catalog's list of views
                text = next(r[1] for r in self.run_(f"DESCRIBE TABLE EXTENDED {schema}.{name}")["rows"] if r[0] == "View Text")
                out.setdefault(schema, []).append(f"{name} {text}")
        except Exception as error:
            if getattr(error, "gone", False):
                self.stop(f"Databricks does not go on: {str(error)[:200]}")
            raise
        return {schema: digest("\n".join(marks))[:16] for schema, marks in out.items()}

    def stop(self, why):
        self.stopped = why
        raise Stop(why)

    def run(self, statement, place, who=""):
        """{"columns", "rows", "more", "ms", "kept"}. Raises Failed with a text for the AI, guard.NotAllowed, or Stop."""
        clean = guard.check(statement, place)
        stamp = self.stamp.get(place, "") + (f" {self.stamp.get(STAR)} {self.stamp.get('acme_parts')}" if place.startswith("acme_view") else "")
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
                try:
                    a = self.run_(statement, place, ROW_LIMIT, SECONDS)
                    note_use(kind="sql", who=who, ms=a["ms"], ok=True, statement=digest(statement)[:12])
                    return {"columns": a["columns"], "rows": a["rows"], "more": a["more"], "ms": a["ms"]}
                except Exception as error:
                    said = " ".join(str(error).split())
                    note_use(kind="sql", who=who, ms=round((time.time() - start) * 1000), ok=False, statement=digest(statement)[:12])
                    if getattr(error, "limit", False):
                        self.stop(f"a limit of the workspace: {said[:200]}")
                    if self.missing(said, place):
                        self.stop(f"the data is not there: {said[:200]}")
                    if getattr(error, "slow", False):
                        return {"error": f"The query ran longer than {SECONDS} seconds and was stopped."}
                    if not getattr(error, "gone", False):
                        return {"error": said[:700]}
                if wait is None:
                    break
                self.pause(wait)
            self.stop(f"Databricks does not answer: {said[:200]}")

    @staticmethod
    def missing(text, schema):
        """A table that belongs there is missing: somebody is building the data again. That is not a mistake of the AI."""
        if "SCHEMA_NOT_FOUND" in text or "NO_SUCH_CATALOG" in text:
            return True
        name = re.search(r"TABLE_OR_VIEW_NOT_FOUND\].*?`" + schema + r"`\.`(\w+)`", text, re.S)
        c = load(PLACES["context"]) if name and PLACES["context"].exists() else {"tables": {}, "views": {}}
        return bool(name) and name[1].lower() in {**c["tables"], **c["views"]}.get(schema, {})

    def dates(self, schema, columns):
        """First and last day of every date in the schema, in one statement. columns: [(table, column)]"""
        if not columns:
            return []
        one = "SELECT '{0}.{1}' AS name, CAST(MIN({1}) AS STRING) AS first, CAST(MAX({1}) AS STRING) AS last FROM {2}.{0}"
        return self.run(" UNION ALL ".join(one.format(t, c, schema) for t, c in columns), schema, "dates")["rows"]


class Ontology:
    """Unity Ontology, the product of Databricks: search and open, over MCP. No other tool of the server can be called from here.
    It answers in the same shape as our own ontology on Snowflake, so that the loop is the same.
    - A page has no kind, no formula and no connected pages here, so those stay empty.
    - All setups search the same 40 pages. In raw_ontology and star_ontology OUR program, not Databricks, takes the field names of the layer out of a page
      when it is opened. A second set of pages is no way out: a search cannot be limited to a domain and gives three pages at most.
    - Snippets that the ontology learned by itself are not shown to the chatbot, because they can come from the queries of this very test. Each one is written down in learned/.
    ask: (tool, arguments) -> what the tool gave back, or a fake in the tests. ids: {title: id}, read from Part 6 while running and saved nowhere."""

    def __init__(self, sql, ask=None, ids=None, stamp=None, pause=time.sleep):
        self.sql, self.pause, self.ask, self.lock, self.slots = sql, pause, ask or self.over_mcp, threading.Lock(), threading.Semaphore(3)
        self.ids = ids if ids is not None else load(OURS.parent / "part-6" / "ontology" / "published.json")
        self.kept, self.sent_on, self.stamp = Kept("ontology"), False, stamp if stamp is not None else self.state()

    def state(self):
        """A fingerprint of the 40 pages as they are live. Costs no warehouse time."""
        def one(item):
            page = dbx().call("GET", "/api/2.0/knowledge/" + item[1])
            return [page.get("display_name"), page.get("description"), page.get("body"), sorted(page.get("synonyms") or []), page.get("state")]
        try:
            with cf.ThreadPoolExecutor(8) as pool:
                return digest(json.dumps(sorted(pool.map(one, self.ids.items())), ensure_ascii=False))[:16]
        except dbx().DbxError as error:
            self.sql.stop(f"the ontology does not answer: {str(error)[:200]}")

    def over_mcp(self, name, arguments):
        probe = dbx().part_6("mcp_probe")
        with self.lock:
            if not self.sent_on:
                probe.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "assistant", "version": "1"}})
                probe.rpc("notifications/initialized", number=None)
                self.sent_on = True
        answer = probe.rpc("tools/call", {"name": name, "arguments": arguments}, 2)
        result = answer.get("result") or {}
        text = " ".join(c.get("text", "") for c in result.get("content", []) if isinstance(c, dict))
        if isinstance(answer.get("error"), int):
            self.sent_on = answer["error"] != 404        # the session is over, the next try opens a new one
            probe.session = probe.session if self.sent_on else None
            raise ConnectionError(f"HTTP {answer['error']} {str(answer.get('message'))[:200]}")
        if "error" in answer or result.get("isError"):
            raise ConnectionError(text[:300] or str(answer.get("error"))[:300])
        found = result.get("structuredContent") or json.loads(text)
        if found.get("errors") and not found.get("pages"):
            raise ConnectionError(str(found["errors"])[:300])        # nothing came, and the search says that it failed
        return found

    def really(self, name, arguments, who):
        with self.slots:
            said = ""
            for wait in (3, 10, 30, None):
                if self.sql.stopped:
                    raise Stop(self.sql.stopped)
                start = time.time()
                try:
                    found = self.ask(name, arguments)
                    note_use(kind="ontology", who=who, tool=name, ms=round((time.time() - start) * 1000), ok=True)
                    return found
                except (ConnectionError, TimeoutError, urllib.error.URLError, ValueError) as error:
                    said = str(error)[:200]
                    note_use(kind="ontology", who=who, tool=name, ms=round((time.time() - start) * 1000), ok=False)
                if wait is None:
                    break
                self.pause(wait)
            self.sql.stop(f"the ontology does not go on: {dbx().clean(said)}")

    def search(self, query, who=""):
        def make():
            found = self.really("ontology_search", {"user_question": query, "search_query": query, "max_results": SHOWN}, who)
            learned = [{"headline": s.get("headline"), "text": s.get("text"), "source": (s.get("source") or {}).get("asset_name")} for s in found.get("snippets") or []]
            if learned:
                save(PLACES["home"] / "learned" / f"{digest(query)[:16]}.json", {"at": time.strftime("%Y-%m-%d %H:%M:%S"), "query": query, "snippets": learned})
            return {"entries": [{"name": p["display_name"], "summary": p.get("description") or "", "synonyms": p.get("synonyms") or []} for p in found.get("pages") or []][:SHOWN], "learned": len(learned)}
        value, kept = self.kept.get(json.dumps([self.stamp, "search", query], ensure_ascii=False), make)
        return value["entries"], kept

    def open(self, name, who=""):
        title = next((t for t in self.ids if t.lower() == name.lower()), None)
        if title is None:
            raise Failed(f"There is no entry called {name}. A search shows the names.")

        def make():
            found = self.really("ontology_get_asset_info", {"asset_id": self.ids[title], "asset_type": "knowledge_page"}, who)
            return {"body": (found.get("knowledge_page") or {}).get("body") or ""}
        value, kept = self.kept.get(json.dumps([self.stamp, "open", title], ensure_ascii=False), make)
        body = plain(value["body"]) if who in WITHOUT_LAYER else value["body"]        # who: the setup that asks. The kept result holds the page as it is
        return {"name": title, "kind": "PAGE", "definition": body, "formula": None, "neighbours": []}, kept
