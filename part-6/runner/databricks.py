"""The two doors to Databricks: SQL for reading, and the search in the ontology. Both keep what they got and never ask the same thing twice.

A limit of the workspace raises Stop. It is never handed to the AI as an error of its own.
Every real call is one line in usage.jsonl, with its time.
"""
import json
import re
import threading
import time
import urllib.error
import urllib.request

import guard
from common import CATALOG, PLACES, RAW, STAR, Stop, digest, load, save

ROW_LIMIT = 10_000
SECONDS = 90            # for one statement, once the warehouse is up
WAKE_UP = 600           # for the warehouse to start
AT_ONCE = 4             # one tiny warehouse
LIMIT = re.compile(r"quota|daily (usage )?limit|usage limit|limit (has been )?(reached|exceeded)|exceeded .{0,60}limit|RESOURCE_EXHAUSTED|REQUEST_LIMIT|too many requests|compute .{0,40}(disabled|unavailable)", re.I)
WHOLE, BROKEN = {"BYTE", "SHORT", "INT", "LONG"}, {"DECIMAL", "DOUBLE", "FLOAT"}


class Failed(Exception):
    """The statement or the search did not work, and the AI may read why."""


def dbx():
    import sys
    from common import PART6
    if str(PART6) not in sys.path:
        sys.path.append(str(PART6))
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


def typed(value, kind):
    if value is None:
        return None
    if kind in WHOLE:
        return int(value)
    if kind in BROKEN:
        return float(value)
    if kind == "BOOLEAN":
        return str(value).lower() == "true"
    return value


class Sql:
    """call(method, path, body) is dbx.call, or a fake in the tests."""

    def __init__(self, call=None, warehouse=None, stamp=None, pause=time.sleep):
        self.call_, self.pause = call or dbx().call, pause
        self.warehouse = warehouse or (dbx().warehouse_id if call is None else lambda: "fake")
        self.stamp = stamp if stamp is not None else {s: self.state_of(s) for s in (RAW, STAR)}
        self.kept, self.slots, self.stopped = Kept("sql"), threading.Semaphore(AT_ONCE), ""

    def state_of(self, schema):
        """Changes when somebody builds the tables again. Then old results are not used any more. Costs no warehouse time."""
        found = self.call("GET", f"/api/2.1/unity-catalog/tables?catalog_name={CATALOG}&schema_name={schema}&max_results=50")
        return digest(json.dumps(sorted((t["name"], t.get("table_id"), [c["name"] for c in t.get("columns", [])]) for t in found.get("tables", []))))[:16]

    def call(self, method, path, body=None):
        """One request. Waits and tries again when the service is busy, raises Stop when it stays that way."""
        said = ""
        for wait in (3, 10, 30, None):
            try:
                answer = self.call_(method, path, body)
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                answer = {"error": 0, "message": f"no connection: {type(e).__name__}"}
            code = answer.get("error")
            if not isinstance(code, int):
                return answer
            said = f"HTTP {code} {str(answer.get('message'))[:200]}"
            if code in (401, 402, 403) or code != 429 and LIMIT.search(said):
                break
            if code not in (0, 429) and code < 500:
                break
            if wait is None:
                break
            self.pause(wait)
        self.stop(f"Databricks does not go on: {said}")

    def stop(self, why):
        self.stopped = why
        raise Stop(why)

    def run(self, statement, schema, who=""):
        """{"columns", "rows", "more", "ms", "kept"}. Raises Failed with a text for the AI, guard.NotAllowed, or Stop."""
        if schema not in (RAW, STAR):
            raise guard.NotAllowed(f"{schema} is not open.")
        clean = guard.check(statement, schema)
        value, kept = self.kept.get(f"{schema}\n{self.stamp.get(schema, '')}\n{clean}", lambda: self.really(clean, schema, who))
        if value.get("error"):
            raise Failed(value["error"])
        return {**value, "kept": kept}

    def really(self, statement, schema, who):
        if self.stopped:
            raise Stop(self.stopped)
        with self.slots:
            if self.stopped:
                raise Stop(self.stopped)
            for attempt in (1, 2):
                start = time.time()
                value = self.once(statement, schema)
                note_use(kind="sql", who=who, ms=round((time.time() - start) * 1000), ok=not value.get("error"), statement=digest(statement)[:12])
                if value.get("error") and not value.pop("own_fault"):
                    if LIMIT.search(value["error"]):
                        self.stop(f"a limit of the workspace: {value['error'][:200]}")
                    if attempt == 1:
                        self.pause(5)
                        continue
                    self.stop(f"the warehouse fails: {value['error'][:200]}")
                return value

    def once(self, statement, schema):
        begin = time.time()
        a = self.call("POST", "/api/2.0/sql/statements", {"warehouse_id": self.warehouse(), "statement": statement, "catalog": CATALOG, "schema": schema, "row_limit": ROW_LIMIT + 1,
                                                          "wait_timeout": "30s", "on_wait_timeout": "CONTINUE", "format": "JSON_ARRAY", "disposition": "INLINE"})
        running = None
        while (state := a.get("status", {}).get("state")) in ("PENDING", "RUNNING"):
            now = time.time()
            running = running or (now if state == "RUNNING" else None)
            if running and now - running > SECONDS or now - begin > WAKE_UP:
                self.call("POST", f"/api/2.0/sql/statements/{a['statement_id']}/cancel")
                if not running:
                    self.stop("the warehouse does not start")
                return {"error": f"The query ran longer than {SECONDS} seconds and was stopped.", "own_fault": True}
            self.pause(1.5)
            a = self.call("GET", f"/api/2.0/sql/statements/{a['statement_id']}")
        if state != "SUCCEEDED":
            error = a.get("status", {}).get("error", {})
            text = str(error.get("message") or f"The statement ended as {state}.")
            own = (text.lstrip().startswith("[") or "SQLSTATE" in text) and not self.gone(text, schema)
            return {"error": text[:700], "own_fault": own}
        about = a.get("manifest", {}).get("schema", {}).get("columns", [])
        part, rows = a.get("result") or {}, []
        while True:
            rows += part.get("data_array") or []
            if not part.get("next_chunk_internal_link"):
                break
            part = self.call("GET", part["next_chunk_internal_link"])
        rows = [[typed(v, c.get("type_name")) for v, c in zip(row, about)] for row in rows]
        return {"columns": [c["name"] for c in about], "rows": rows[:ROW_LIMIT], "more": len(rows) > ROW_LIMIT, "ms": round((time.time() - begin) * 1000)}

    @staticmethod
    def gone(text, schema):
        """A table that belongs there is missing: somebody is building the data again. That is not a mistake of the AI."""
        if "SCHEMA_NOT_FOUND" in text:
            return True
        name = re.search(r"TABLE_OR_VIEW_NOT_FOUND\].*?`" + schema + r"`\.`(\w+)`", text, re.S)
        return bool(name) and PLACES["schema"].exists() and name[1].lower() in load(PLACES["schema"]).get(schema, {})

    def dates(self, schema, columns):
        """First and last day of every date in the schema, in one statement. columns: [(table, column)]"""
        if not columns:
            return []
        one = "SELECT '{0}.{1}' AS name, CAST(MIN(`{1}`) AS STRING) AS first, CAST(MAX(`{1}`) AS STRING) AS last FROM {2}.{0}"
        return self.run(" UNION ALL ".join(one.format(t, c, schema) for t, c in columns), schema, "dates")["rows"]


class Ontology:
    """Search and read, over MCP. No other tool of the server can be called from here."""
    OPEN = {"ontology_search", "ontology_get_asset_info", "ontology_list_domains"}

    def __init__(self, post=None, stamp="", pause=time.sleep):
        self.post, self.stamp, self.pause = post or self.http, stamp, pause
        self.kept, self.lock, self.slots, self.session, self.number, self.stopped = Kept("ontology"), threading.Lock(), threading.Semaphore(3), None, 1, ""

    @staticmethod
    def http(body, session):
        """One message. Gives back (status, session, answer)."""
        import keyring
        dbx()
        from mcp_probe import URL
        head = {"Authorization": "Bearer " + keyring.get_password("databricks-blog", "pat"), "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if session:
            head["Mcp-Session-Id"] = session
        try:
            with urllib.request.urlopen(urllib.request.Request(URL, json.dumps(body).encode(), head), timeout=90) as a:
                text, session = a.read().decode("utf-8", "replace"), a.headers.get("Mcp-Session-Id") or session
        except urllib.error.HTTPError as e:
            return e.code, session, {"message": e.read().decode("utf-8", "replace")[:300]}
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            return 0, session, {"message": f"no connection: {type(e).__name__}"}
        found = [line[5:].strip() for line in text.split("\n") if line.startswith("data:")] or [text]
        return 200, session, json.loads(found[-1]) if found[-1].strip() else {}

    def open(self):
        with self.lock:
            if self.session is None:
                code, session, a = self.post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "assistant", "version": "1"}}}, None)
                if code == 200:
                    self.post({"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}}, session)
                    self.session = session or ""
                return code, a
        return 200, {}

    def tool(self, name, arguments, who=""):
        """What the tool gave back, and whether it was kept from before. Raises Failed or Stop."""
        if name not in self.OPEN:
            raise guard.NotAllowed(f"{name} is not open.")
        key = json.dumps([self.stamp, name, arguments], ensure_ascii=False, sort_keys=True)
        value, kept = self.kept.get(key, lambda: self.really(name, arguments, who))
        if value.get("error"):
            raise Failed(value["error"])
        return value["found"], kept

    def really(self, name, arguments, who):
        if self.stopped:
            raise Stop(self.stopped)
        with self.slots:
            said = ""
            for wait in (3, 10, 30, None):
                code, a = self.open()
                start = time.time()
                if code == 200:
                    with self.lock:
                        self.number += 1
                        number = self.number
                    code, _, a = self.post({"jsonrpc": "2.0", "id": number, "method": "tools/call", "params": {"name": name, "arguments": arguments}}, self.session)
                    note_use(kind="ontology", who=who, tool=name, ms=round((time.time() - start) * 1000), ok=code == 200)
                if code == 200 and "error" not in a:
                    result = a.get("result", {})
                    text = " ".join(c.get("text", "") for c in result.get("content", []) if isinstance(c, dict))
                    if not result.get("isError"):
                        found = result.get("structuredContent")
                        if found is None:
                            found = json.loads(text)
                        if not found.get("errors") or found.get("snippets") or found.get("pages"):
                            return {"found": found}
                        said = json.dumps(found["errors"])[:300]        # nothing came, and the search says that it failed
                    elif not LIMIT.search(text):
                        return {"error": text[:500] or "It did not work."}
                    else:
                        said = text[:300]
                elif code == 200 and not LIMIT.search(json.dumps(a["error"])):
                    return {"error": str((a["error"] or {}).get("message") if isinstance(a["error"], dict) else a["error"])[:500]}
                else:
                    said = f"HTTP {code} {json.dumps(a.get('error') or a.get('message') or '')[:250]}"
                    if code == 404:
                        self.session = None        # the session is over, the next try opens a new one
                    if code in (401, 402, 403):
                        break
                if wait is None:
                    break
                self.pause(wait)
            self.stopped = f"the ontology does not go on: {said}"
            raise Stop(self.stopped)

    def search(self, question, query, who=""):
        return self.tool("ontology_search", {"user_question": question, "search_query": query, "max_results": 10}, who)

    def page(self, name, who=""):
        return self.tool("ontology_get_asset_info", {"asset_id": name, "asset_type": "knowledge_page"}, who)
