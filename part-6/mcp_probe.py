"""Asks the workspace which ontology tools it offers. Reads only."""
import json, sys, urllib.error, urllib.request
import keyring, dbx
sys.stdout.reconfigure(encoding="utf-8")
URL = dbx.HOST + "/ai-gateway/mcp-services/system.ai.genie_one_mcp"
session = None
def rpc(method, params=None, number=1):
    global session
    body = {"jsonrpc": "2.0", "method": method, "params": params or {}}
    if number: body["id"] = number
    head = {"Authorization": "Bearer " + keyring.get_password("databricks-blog", "pat"), "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if session: head["Mcp-Session-Id"] = session
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, data=json.dumps(body).encode(), headers=head), timeout=60) as a:
            session = a.headers.get("Mcp-Session-Id") or session; text = a.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e: return {"error": e.code, "message": e.read().decode("utf-8", "ignore")[:400]}
    data = [l[5:].strip() for l in text.split("\n") if l.startswith("data:")] or [text]
    return json.loads(data[-1]) if data[-1].strip() else {}
if __name__ == "__main__":
    print("initialize", json.dumps(rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "probe", "version": "1"}}))[:500])
    rpc("notifications/initialized", number=None)
    tools = rpc("tools/list", number=2)
    print("tools", [(t["name"], list(t.get("inputSchema", {}).get("properties", {}))) for t in tools.get("result", {}).get("tools", [])] or tools)
    print("domains", json.dumps(rpc("tools/call", {"name": "ontology_list_domains", "arguments": {}}, 3))[:500])
    print("search", json.dumps(rpc("tools/call", {"name": "ontology_search", "arguments": {"query": "loss ratio"}}, 4))[:600])
