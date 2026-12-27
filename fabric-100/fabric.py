"""The connection to Microsoft Fabric for the 100 questions. No address, no id, no name of a workspace and no key stands in this folder.

Your workspace: set FABRIC_WORKSPACE_ID to its id. The sign-in is the one of the Azure CLI (`az login`), both only while running. Everything lives in one lakehouse, `acme_insurance`, with the same names of schemas as on Snowflake and Databricks.
The tables are asked in T-SQL through the SQL analytics endpoint of that lakehouse, the semantic model in DAX over the REST API.

    python fabric.py       says whether it is signed in, and the state of the capacity
"""
import csv
import io
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAKEHOUSE = "acme_insurance"
FABRIC, POWERBI = "https://api.fabric.microsoft.com/v1/", "https://api.powerbi.com/v1.0/myorg/"
LIMIT = re.compile(r"CapacityLimitExceeded|exceeded (its|the) limits|capacity .{0,60}(exceeded|throttl|paused|not active|suspended)|too many requests|24801|24802|24803|surge protection", re.I)
GONE = re.compile(r"login failed|token .{0,20}expired|connection .{0,40}(closed|reset|broken)|transport-level|temporarily unavailable|please retry|internal error|session .{0,30}(expired|not found)", re.I)

_lock = threading.RLock()
_tokens, _known = {}, {}


class FabricError(Exception):
    """What Fabric said, without addresses and ids in it. gone: it did not answer, or the failure is not the fault of the statement.
    limit: the capacity does not go on for now."""

    def __init__(self, text, gone=False, limit=False, slow=False):
        super().__init__(clean(text))
        self.gone, self.limit, self.slow = gone, limit, slow


def clean(text):
    text = re.sub(r"(https?://)?[\w.-]+\.(fabric\.microsoft|powerbi|windows|database\.windows)\.(com|net)[^\s\"')]*", "<workspace>", str(text))
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "<account>", text)
    return re.sub(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", "<id>", text, flags=re.I)


def token(which="fabric"):
    """A valid token, from memory or silently from the Azure CLI. Never shown, never saved."""
    with _lock:
        text, until = _tokens.get(which, ("", 0))
        if time.time() > until - 300:
            resource = {"fabric": "https://api.fabric.microsoft.com", "onelake": "https://storage.azure.com"}[which]
            done = subprocess.run(["az", "account", "get-access-token", "--resource", resource, "--query", "[expires_on, accessToken]", "-o", "tsv"], capture_output=True, text=True, timeout=120, shell=sys.platform == "win32")
            if done.returncode or "\n" not in done.stdout:
                raise FabricError(f"Not signed in. {done.stderr.strip().splitlines()[-1] if done.stderr.strip() else ''} Sign in first: az login", gone=True, limit=True)
            seconds, text = done.stdout.split("\n", 1)
            _tokens[which] = (text.strip(), float(seconds))
        return text


def call(method, address, body=None, tries=(2, 8, 25, None), pause=time.sleep, raw=False, which="fabric", headers=None, timeout=200):
    """One request. Waits and tries again while the service is busy. Gives (answer, headers)."""
    said = ""
    for wait in tries:
        data = body if isinstance(body, bytes) else json.dumps(body).encode() if body is not None else None
        ask = urllib.request.Request(address, data=data, method=method, headers={"Authorization": f"Bearer {token(which)}", "Content-Type": "application/json", **(headers or {})})
        later = None
        try:
            with urllib.request.urlopen(ask, timeout=timeout) as answer:
                text = answer.read()
                return (text if raw else json.loads(text) if text.strip() else {}), dict(answer.headers)
        except urllib.error.HTTPError as error:
            text, code, later = error.read().decode("utf-8", "replace"), error.code, error.headers.get("Retry-After")
            said = f"HTTP {code} {text[:1500]}"
        except TimeoutError:
            if timeout < 200:        # the caller set a limit of its own for one statement
                raise
            code, said = 0, "no answer in time"
        except (urllib.error.URLError, ConnectionError) as error:
            code, said = 0, f"no connection: {type(error).__name__}"
        if code in (401, 402) or code != 429 and LIMIT.search(said):
            raise FabricError(said, gone=True, limit=True)
        if code not in (0, 429) and code < 500:
            raise FabricError(said)
        if wait is None:
            break
        pause(min(60, max(wait, int(later) if (later or "").isdigit() else 0)))
    raise FabricError(said, gone=True, limit="HTTP 429" in said)


def workspace():
    """The id from the private note."""
    return os.environ["FABRIC_WORKSPACE_ID"]


def item(name, kind):
    """The id of one of our items, or None."""
    key = (name, kind)
    with _lock:
        if not _known.get(key):
            found = call("GET", f"{FABRIC}workspaces/{workspace()}/items?type={kind}")[0]["value"]
            _known[key] = next((i["id"] for i in found if i["displayName"] == name), None)
        return _known[key]


def operation(answer, seconds=600, pause=1.0):
    """Waits for a long running operation of the Fabric API."""
    body, headers = answer
    where = {k.lower(): v for k, v in headers.items()}.get("location")
    if not where:
        return body
    start = time.time()
    while time.time() - start < seconds:
        state, headers = call("GET", where)
        if state.get("status") in ("Succeeded", "Failed", "Undefined") or "status" not in state:
            if state.get("status") == "Failed":
                raise FabricError(json.dumps(state.get("error") or state)[:1500])
            onward = {k.lower(): v for k, v in headers.items()}.get("location")
            return call("GET", onward)[0] if onward and onward != where else state
        time.sleep(pause)
    raise FabricError("the operation took too long", gone=True)


# ------------------------------------------------------------------ T-SQL, for the tables
#
# Through Microsoft's own T-SQL service (https://learn.microsoft.com/fabric/data-warehouse/data-warehouse-mcp-server, preview). It runs the statement
# and gives the rows back, there is no AI in it. The direct line (ODBC) does not take the sign-in of the Fabric CLI: AADSTS65002, 2026-12-27.
# Two things about its answers: they are text (CSV), and they stop at 10,000 rows without a word.

MOST = 10_000
WHOLE, BROKEN = re.compile(r"-?(0|[1-9]\d{0,17})"), re.compile(r"-?\d+\.\d+(E[+-]?\d+)?", re.I)


def guessed(text):
    """The CSV says nothing about types. Whole numbers become int, decimals float, an empty cell None. Everything else, dates too, stays text."""
    if text == "":
        return None
    if WHOLE.fullmatch(text):
        return int(text)
    return float(text) if BROKEN.fullmatch(text) else text


def service(statement, seconds):
    where = f"{FABRIC}mcp/dataPlane/workspaces/{workspace()}/items/{item(LAKEHOUSE, 'SQLEndpoint')}/sqlEndpoint"
    ask = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "execute_query", "arguments": {"workspaceId": workspace(), "itemId": item(LAKEHOUSE, "SQLEndpoint"), "query": statement}}}
    text = call("POST", where, ask, raw=True, headers={"Accept": "application/json, text/event-stream"}, timeout=seconds)[0].decode("utf-8", "replace")
    lines = [line[5:] for line in text.splitlines() if line.startswith("data:")]
    answer = json.loads(lines[-1] if lines else text)
    if "result" not in answer:
        raise FabricError(json.dumps(answer.get("error") or answer)[:900], gone=True)
    return answer["result"]


def run(statement, schema=None, most=None, seconds=900, types=guessed):
    """One statement. {"columns", "rows", "more", "ms", "id"}. A statement that fails raises FabricError.
    schema is not used: T-SQL has no "USE SCHEMA", so every statement names its schema (see runner/door.py).
    types: turns the text of a cell into a value. types=None leaves the text, only an empty cell becomes None."""
    start = time.time()
    try:
        found = service(statement, seconds)
    except TimeoutError:
        raise FabricError(f"The query ran longer than {seconds} seconds and was stopped.", slow=True) from None
    words = " ".join(c.get("text", "") for c in found.get("content", []) if c.get("type") == "text")
    if found.get("isError"):
        words = re.sub(r"^Error -?\d+:\s*", "", words).strip()
        limit = bool(LIMIT.search(words))
        raise FabricError(words, gone=limit or bool(GONE.search(words)), limit=limit)
    table = list(csv.reader(io.StringIO(next((c["resource"]["text"] for c in found["content"] if c.get("type") == "resource"), "")), strict=True))
    turn = types or (lambda text: None if text == "" else text)
    names, rows = table[0] if table else [], [[turn(cell) for cell in row] for row in table[1:]]
    rows = [row or [None] for row in rows]        # an empty value alone in its row is an empty line
    return {"columns": names, "rows": rows[:most], "more": len(rows) >= MOST or most is not None and len(rows) > most, "ms": round((time.time() - start) * 1000), "id": None}


def sql(statement):
    """The rows as dictionaries, with the names in lower case."""
    found = run(statement)
    if found["more"]:
        raise FabricError(f"the answer has {MOST:,} rows or more, and the end is missing")
    names = [name.lower() for name in found["columns"]]
    return [dict(zip(names, row)) for row in found["rows"]]


def refresh_endpoint():
    """The tables in OneLake show in T-SQL only after the endpoint has looked at them again. Gives the state of every table."""
    return operation(call("POST", f"{FABRIC}workspaces/{workspace()}/sqlEndpoints/{item(LAKEHOUSE, 'SQLEndpoint')}/refreshMetadata", {}))


# ------------------------------------------------------------------ files in OneLake

def lake(path=""):
    return f"https://onelake.dfs.fabric.microsoft.com/{workspace()}/{item(LAKEHOUSE, 'Lakehouse')}/{path}"


def upload(data, path):
    """Writes one file, in three calls."""
    data = data if isinstance(data, bytes) else data.encode("utf-8")
    call("PUT", lake(path) + "?resource=file", b"", which="onelake")
    if data:
        call("PATCH", lake(path) + "?action=append&position=0", data, which="onelake", headers={"Content-Type": "application/octet-stream"})
    call("PATCH", lake(path) + f"?action=flush&position={len(data)}", b"", which="onelake")
    return len(data)


def folder(path):
    """The names in a folder: [(name, is it a folder)]"""
    root = f"{item(LAKEHOUSE, 'Lakehouse')}/{path}"
    found = call("GET", f"https://onelake.dfs.fabric.microsoft.com/{workspace()}?resource=filesystem&recursive=false&directory={urllib.parse.quote(root)}", which="onelake")[0]["paths"]
    return [(p["name"].rsplit("/", 1)[-1], str(p.get("isDirectory")).lower() == "true") for p in found]


def rename(old, new):
    call("PUT", lake(new), b"", which="onelake", headers={"x-ms-rename-source": f"/{workspace()}/{item(LAKEHOUSE, 'Lakehouse')}/{old}"})


def download(path):
    return call("GET", lake(path), raw=True, which="onelake")[0]


# ------------------------------------------------------------------ DAX, for the semantic model

def dax(statement, model, most=None):
    """One DAX query. The same shape as run(). The names of the columns come without the table in front of them."""
    start = time.time()
    address = f"{POWERBI}groups/{workspace()}/datasets/{item(model, 'SemanticModel')}/executeQueries"
    try:
        answer = call("POST", address, {"queries": [{"query": statement}], "serializerSettings": {"includeNulls": True}})[0]
    except FabricError as error:
        if error.gone:
            raise
        found = re.findall(r'"value"\s*:\s*"((?:[^"\\]|\\.)*)"', str(error))
        words = max((json.loads(f'"{f}"') for f in found), key=len, default=str(error))
        raise FabricError(re.sub(r"</?(oii|ccon|pi|euii)>", "", words)) from None        # marks for Microsoft's own logs
    table = answer["results"][0]["tables"][0]["rows"] if answer["results"][0].get("tables") else []
    names = list(table[0]) if table else []
    short = [re.sub(r"^.*\[(.*)\]$", r"\1", n) for n in names]
    columns = short if len(set(short)) == len(short) else names
    rows = [[(v[:10] if isinstance(v, str) and re.fullmatch(r"\d{4}-\d\d-\d\dT00:00:00(\.0+)?Z?", v) else v) for v in (row.get(n) for n in names)] for row in table]
    cut = bool(answer["results"][0].get("error"))        # 100,000 rows, a million values or 15 MB: the end is missing, and a note beside the rows says so
    return {"columns": columns, "rows": rows[:most], "more": cut or most is not None and len(rows) > most, "ms": round((time.time() - start) * 1000), "id": None}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        about = call("GET", f"{FABRIC}workspaces/{workspace()}")[0]
        capacity = next(c for c in call("GET", f"{FABRIC}capacities")[0]["value"] if c["id"] == about["capacityId"])
        print("signed in,", {k: capacity.get(k) for k in ("sku", "region", "state")}, [i["displayName"] + "." + i["type"] for i in call("GET", f"{FABRIC}workspaces/{workspace()}/items")[0]["value"]])
    except FabricError as error:
        sys.exit(f"Stopped: {error}")
