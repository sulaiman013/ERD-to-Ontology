"""The connection to Databricks for the 100 questions. No address, no id and no key stands in this folder.

The address and the key come from where Part 6 has them (../part-6/dbx.py and the Windows Credential Manager), and only while running.
Everything of this folder lives in a catalog of its own, `acme`, with the same names of schemas as on Snowflake. The tables of Part 6 lie in
another catalog and are never touched.

    python dbx.py       says whether it is signed in, and as which version
"""
import importlib.util
import re
import sys
import threading
import time
import urllib.error
from pathlib import Path

HERE = Path(__file__).resolve().parent
CATALOG = "acme"
WHOLE, BROKEN = {"BYTE", "SHORT", "INT", "LONG"}, {"DECIMAL", "DOUBLE", "FLOAT"}
LIMIT = re.compile(r"quota|daily (usage )?limit|usage limit|limit (has been )?(reached|exceeded)|exceeded .{0,60}limit|RESOURCE_EXHAUSTED|REQUEST_LIMIT|too many requests|compute .{0,40}(disabled|unavailable)|fair usage", re.I)
WAKE_UP = 600           # seconds for the warehouse to start

_lock = threading.RLock()


def part_6(name):
    """A module of Part 6, read only. Its files say 'import dbx' and mean their own, so they get that one while they load."""
    known = f"part6_{name.replace('/', '_')}"
    with _lock:
        if known not in sys.modules:
            path, ours = HERE.parent / "part-6", sys.modules.get("dbx")
            if str(path) not in sys.path:
                sys.path.append(str(path))
            if name != "dbx":
                sys.modules["dbx"] = part_6("dbx")
            try:
                spec = importlib.util.spec_from_file_location(known, path / f"{name}.py")
                sys.modules[known] = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(sys.modules[known])
            finally:
                if ours:
                    sys.modules["dbx"] = ours
    return sys.modules[known]


class DbxError(Exception):
    """What Databricks said, without the address in it. gone: it did not answer, or the failure is not the fault of the statement.
    limit: the workspace does not go on for now."""

    def __init__(self, text, gone=False, limit=False, slow=False):
        super().__init__(clean(text))
        self.gone, self.limit, self.slow = gone, limit, slow


def clean(text):
    return re.sub(r"(https?://)?[\w.-]+\.(cloud\.)?databricks\.com[^\s\"')]*", "<workspace>", str(text))


def call(method, path, body=None, tries=(3, 10, 30, None), pause=time.sleep):
    """One request. Waits and tries again while the service is busy. A statement that was sent and lost may run twice, it only reads."""
    said = ""
    for wait in tries:
        try:
            answer = part_6("dbx").call(method, path, body)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            answer = {"error": 0, "message": f"no connection: {type(error).__name__}"}
        code = answer.get("error")
        if not isinstance(code, int):
            return answer
        said = f"HTTP {code} {str(answer.get('message'))[:300]}"
        if code in (401, 402, 403) or code != 429 and LIMIT.search(said):
            raise DbxError(said, gone=True, limit=True)
        if code not in (0, 429) and code < 500:
            raise DbxError(said)
        if wait is None:
            break
        pause(wait)
    raise DbxError(said, gone=True, limit="HTTP 429" in said)


def typed(value, kind):
    """The API gives everything as text. Whole numbers as int, decimals as float, dates as text, empty as None: the same as snow.py."""
    if value is None:
        return None
    if kind in WHOLE:
        return int(value)
    if kind in BROKEN:
        return float(value)
    if kind == "BOOLEAN":
        return str(value).lower() == "true"
    return value


def run(statement, schema=None, most=None, seconds=900):
    """One statement. {"columns", "rows", "more", "ms", "id"}. A statement that fails raises DbxError."""
    start = time.time()
    body = {"warehouse_id": part_6("dbx").warehouse_id(), "statement": statement, "catalog": CATALOG, "wait_timeout": "30s", "on_wait_timeout": "CONTINUE", "format": "JSON_ARRAY", "disposition": "INLINE"}
    if schema:
        body["schema"] = schema
    if most is not None:
        body["row_limit"] = most + 1
    answer, running = call("POST", "/api/2.0/sql/statements", body), None
    while (state := answer.get("status", {}).get("state")) in ("PENDING", "RUNNING"):
        now = time.time()
        running = running or (now if state == "RUNNING" else None)
        if running and now - running > seconds or now - start > WAKE_UP + seconds:
            call("POST", f"/api/2.0/sql/statements/{answer['statement_id']}/cancel")
            raise DbxError(f"The query ran longer than {seconds} seconds and was stopped.", slow=True)
        time.sleep(1)
        answer = call("GET", f"/api/2.0/sql/statements/{answer['statement_id']}")
    if state != "SUCCEEDED":
        text = str(answer.get("status", {}).get("error", {}).get("message") or f"The statement ended as {state}.")
        own = text.lstrip().startswith("[") or "SQLSTATE" in text
        raise DbxError(text, gone=not own, limit=not own and bool(LIMIT.search(text)))
    about = answer.get("manifest", {}).get("schema", {}).get("columns", [])
    part, rows = answer.get("result") or {}, []
    while True:
        rows += part.get("data_array") or []
        if not part.get("next_chunk_internal_link"):
            break
        part = call("GET", part["next_chunk_internal_link"])
    rows = [[typed(v, c.get("type_name")) for v, c in zip(row, about)] for row in rows]
    return {"columns": [c["name"] for c in about], "rows": rows[:most], "more": most is not None and len(rows) > most, "ms": round((time.time() - start) * 1000), "id": answer.get("statement_id")}


def sql(statement, schema=None):
    """The rows as dictionaries, with the names in lower case."""
    found = run(statement, schema)
    names = [name.lower() for name in found["columns"]]
    return [dict(zip(names, row)) for row in found["rows"]]


def without_comments(text):
    """The workspace learns from the queries it sees, so our notes stay in the files."""
    return re.sub(r"\s--\s.*", "", re.sub(r"^\s*--.*\n?", "", text, flags=re.M)).strip()


def script(text):
    """Many statements sent as one, so that a floor costs one call."""
    return run("BEGIN\n" + without_comments(text) + "\nEND")


def upload(local, remote):
    return part_6("dbx").upload(local, remote)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(sql("SELECT current_catalog() AS catalog, current_version().dbsql_version AS version, current_timestamp() AS now")[0])
    except DbxError as error:
        sys.exit(f"Not signed in: {error}")
