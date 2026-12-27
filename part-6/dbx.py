"""A small connection to your Databricks workspace. The key stays in the key store of your computer:
   python -c "import keyring, getpass; keyring.set_password('databricks-blog', 'pat', getpass.getpass())" """
import http.client, json, os, time, urllib.error, urllib.parse, urllib.request
import keyring

HOST = os.environ["DATABRICKS_HOST"].rstrip("/")      # https://<your workspace>
KEY = "pat"

def call(method, path, body=None, key=KEY, **query):
    url = HOST + path + ("?" + urllib.parse.urlencode(query) if query else "")
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": "Bearer " + keyring.get_password("databricks-blog", key), "Content-Type": "application/json"})
    # A broken download is tried again, but only when we were reading. A write is never sent twice.
    for tries_left in ((2, 1, 0) if method == "GET" else (0,)):
        try:
            with urllib.request.urlopen(request, timeout=60) as answer:
                return json.loads(answer.read() or b"{}")
        except urllib.error.HTTPError as error:
            return {"error": error.code, "message": error.read().decode("utf-8", "ignore")[:300]}
        except (http.client.IncompleteRead, ConnectionError, TimeoutError, urllib.error.URLError):
            if not tries_left: raise
            time.sleep(2)

def get(path, **query): return call("GET", path, **query)


WAREHOUSE = "Serverless Starter Warehouse"
_warehouse_id = None

def warehouse_id():
    global _warehouse_id
    if _warehouse_id is None:
        found = [w["id"] for w in get("/api/2.0/sql/warehouses").get("warehouses", []) if w["name"] == WAREHOUSE]
        if not found: raise RuntimeError(f"No warehouse called {WAREHOUSE}")
        _warehouse_id = found[0]
    return _warehouse_id

def sql(statement, catalog="workspace", schema=None, minutes=10):
    """Run one statement on the warehouse, wait for it, give back the rows as a list of dictionaries.
    Values come back as text, empty values as None. A statement that fails raises an error."""
    body = {"warehouse_id": warehouse_id(), "statement": statement, "catalog": catalog, "wait_timeout": "0s",
            "format": "JSON_ARRAY", "disposition": "INLINE"}
    if schema: body["schema"] = schema
    answer, stop = call("POST", "/api/2.0/sql/statements", body), time.time() + minutes * 60
    while answer.get("status", {}).get("state") in ("PENDING", "RUNNING"):
        if time.time() > stop:
            call("POST", f"/api/2.0/sql/statements/{answer['statement_id']}/cancel")
            raise RuntimeError(f"Stopped after {minutes} minutes: {statement[:200]}")
        time.sleep(0.5)
        answer = get(f"/api/2.0/sql/statements/{answer['statement_id']}")
    if answer.get("status", {}).get("state") != "SUCCEEDED":
        raise RuntimeError(answer.get("status", {}).get("error", {}).get("message") or json.dumps(answer)[:600])
    names = [c["name"] for c in answer.get("manifest", {}).get("schema", {}).get("columns", [])]
    part, rows = answer.get("result", {}), []
    while True:
        rows += part.get("data_array") or []
        if not part.get("next_chunk_internal_link"): break
        part = get(part["next_chunk_internal_link"])
        if "error" in part: raise RuntimeError(str(part))
    return [dict(zip(names, row)) for row in rows]

def upload(local, remote):
    """Put one file into a volume. remote is a path such as /Volumes/catalog/schema/volume/file.csv."""
    with open(local, "rb") as file: data = file.read()
    request = urllib.request.Request(HOST + "/api/2.0/fs/files" + urllib.parse.quote(remote) + "?overwrite=true",
        data=data, method="PUT", headers={"Content-Type": "application/octet-stream",
        "Authorization": "Bearer " + keyring.get_password("databricks-blog", KEY)})
    try:
        with urllib.request.urlopen(request, timeout=120) as answer: answer.read()
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"{remote}: {error.code} {error.read().decode('utf-8', 'ignore')[:300]}") from None
    return len(data)
