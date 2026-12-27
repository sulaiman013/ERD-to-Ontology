"""Puts the pages of pages.json into Unity Ontology, checks them, and can take them away again.

    python ontology/publish.py             create what is missing, update what differs, then check
    python ontology/publish.py --check     only read back and compare
    python ontology/publish.py --remove    delete our own pages, and the domain and tag if this script made them

pages.json is the only source. published.json remembers what this script made: nothing else is ever changed or deleted.
A page is created over MCP as a draft. The REST API publishes it and links it to its tables.
"""
import json, pathlib, sys, time, uuid

HERE = pathlib.Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))
sys.dont_write_bytecode = True
import dbx, mcp_probe

PAGES, PUBLISHED, STATE = HERE / "pages.json", HERE / "published.json", HERE / "publish_state.json"
API = "/api/2.0/knowledge/pages"
DOMAIN, DOMAIN_ABOUT = "acme_insurance", "How people at this insurer talk, and what they mean by it."
STAR = "workspace.acme_star."

# Which tables a page is about, the main one last. Not part of pages.json, because layer_text has no use for it.
# Every link is stored. But the reader of the MCP server (ontology_get_asset_info), which is what a chatbot uses, shows only one of them.
# So check() asks for every single link over REST and does not trust that reader (seen 2026-12-27).
TABLES = {
    "Policy holder (customer)": ["dim_policy_holder"], "Agent (who sold it)": ["dim_agent"],
    "Person with two roles": ["dim_policy_holder", "dim_agent"], "Same person, entered twice": ["dim_policy_holder", "dim_agent"],
    "Finding a person by name": ["dim_agent", "dim_policy_holder"],
    "Own policy (sold to themselves)": ["dim_agent", "dim_policy_holder", "fact_coverage_year"],
    "Who sold to whom (connected people)": ["dim_agent", "dim_policy_holder", "fact_coverage_year"],
    "Policy": ["dim_policy"], "Active policy": ["dim_policy", "fact_coverage_year"], "New business": ["dim_policy", "fact_coverage_year"],
    "Renewal, retention and lapse": ["dim_policy", "fact_coverage_year"], "Coverage year": ["fact_coverage_year"],
    "Which year is meant": ["fact_coverage_year", "fact_claim", "dim_date"], "Where our data begins and ends": ["dim_date"],
    "2024 is not final": ["fact_claim", "fact_coverage_year"], "Premium": ["fact_coverage_year"], "Average premium": ["fact_coverage_year"],
    "Size: big and small": ["fact_coverage_year"], "Cover limit": ["fact_coverage_year"], "Claim": ["fact_claim"], "Open claim": ["fact_claim"],
    "Time to close a claim": ["fact_claim"], "Total loss": ["dim_amount_type", "fact_claim_amount"],
    "Paid out": ["dim_amount_type", "fact_claim_amount"], "Reserves": ["dim_amount_type", "fact_claim_amount"],
    "Claim expenses": ["dim_amount_type", "fact_claim_amount"], "Severity and frequency": ["fact_coverage_year", "fact_claim_amount", "fact_claim"],
    "Loss ratio": ["fact_claim_amount", "fact_coverage_year"], "Policies without claims": ["fact_claim", "dim_policy"],
    "Catastrophe": ["fact_claim", "dim_catastrophe"], "Storm and weather": ["fact_claim", "dim_catastrophe"],
    "Place (state and city)": ["dim_location"], "Outside the coverage dates": ["fact_coverage_year", "fact_claim"],
    "Claims to check (three rules)": ["fact_claim"],
}


def load(path, otherwise):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else otherwise


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def rest(method, path, body=None, **query):
    """One call. A busy service gets three more chances, everything else that fails stops the script."""
    for wait in (3, 10, 30, None):
        answer = dbx.call(method, path, body, **query)
        if not isinstance(answer.get("error"), int): return answer
        if answer["error"] not in (429, 500, 502, 503, 504) or wait is None: break
        time.sleep(wait)
    raise SystemExit(f"{method} {path}: {answer['error']} {answer['message']}")


def tool(name, arguments):
    """One MCP tool. Opens the session on first use."""
    if mcp_probe.session is None:
        mcp_probe.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "publish", "version": "1"}})
        mcp_probe.rpc("notifications/initialized", number=None)
    answer = mcp_probe.rpc("tools/call", {"name": name, "arguments": arguments}, 2)
    result = answer.get("result") or {}
    if "error" in answer or result.get("isError"): raise SystemExit(f"{name}: {json.dumps(answer)[:600]}")
    return result.get("structuredContent") or json.loads(result["content"][0]["text"])


def domain(state):
    """An own domain. It needs a governed tag first. Falls back to General when the workspace does not allow it."""
    if state.get("domain"): return state["domain"]
    general = ""
    for d in rest("GET", "/api/2.0/domains").get("domains", []):
        if d["tag_key"] == DOMAIN: state["domain"] = d["name"]
        if d["tag_key"] == "system.general_domain": general = d["name"]
    if not state.get("domain"):
        tag = dbx.call("GET", f"/api/2.1/tag-policies/{DOMAIN}")
        if "error" in tag:
            tag = dbx.call("POST", "/api/2.1/tag-policies", {"tag_key": DOMAIN, "description": DOMAIN_ABOUT})
            if "error" not in tag: state["made_tag"] = True
        made = dbx.call("POST", "/api/2.0/domains", {"tag_key": DOMAIN, "description": DOMAIN_ABOUT, "draft": False})
        if made.get("name"): state.update(domain=made["name"], made_domain=True)
        else:
            print("no own domain:", json.dumps(tag)[:300], json.dumps(made)[:300])
            state["domain"] = general
    save(STATE, state)
    return state["domain"]


def differences(page, there):
    """Which parts of a page are not the same in the workspace. The service sorts synonyms, so order does not count."""
    out = [mine for mine, theirs in (("title", "display_name"), ("description", "description"), ("content", "body"))
           if page[mine].strip() != (there.get(theirs) or "").strip()]
    if sorted(page["synonyms"]) != sorted(there.get("synonyms") or []): out.append("synonyms")
    if there.get("state") != "PUBLISHED": out.append("state")
    return out


def link(name, tables, state):
    """Links a page to its tables. The same link twice gives back the first one, so this can run as often as we like."""
    if "metastore" not in state: state["metastore"] = rest("GET", "/api/2.1/unity-catalog/metastore_summary")["metastore_id"]
    old, links = state.setdefault("links", {}).get(name, {}), {}
    for table in tables:
        made = rest("POST", f"/api/2.0/knowledge/{name}/asset-link-categories/RELATED_ASSETS/asset-links",
                    {"asset_type": "ASSET_TYPE_UC_TABLE", "asset_scope_id": state["metastore"], "asset_id": STAR + table})
        links[table] = made["name"]
    for table in set(old) - set(tables): dbx.call("DELETE", "/api/2.0/knowledge/" + old[table])
    state["links"][name] = links; save(STATE, state)


def publish():
    pages, published, state = load(PAGES, []), load(PUBLISHED, {}), load(STATE, {})
    titles = [p["title"] for p in pages]
    assert len(set(titles)) == len(titles), "two pages have the same title"
    assert not set(TABLES) - set(titles), f"TABLES names unknown pages: {set(TABLES) - set(titles)}"
    where, made, changed, gone = domain(state), 0, 0, 0
    for title in [t for t in published if t not in titles]:          # taken out of pages.json, or got a new title
        rest("DELETE", "/api/2.0/knowledge/" + published.pop(title)); gone += 1; save(PUBLISHED, published)
    for page in pages:
        title = page["title"]
        if title not in published:
            asked = state.setdefault("requests", {}).setdefault(title, str(uuid.uuid4())); save(STATE, state)
            new = tool("ontology_create_page", {"title": title, "description": page["description"], "content": page["content"],
                       "synonyms": page["synonyms"], "domain": where, "request_id": asked})
            name = (new.get("page") or new)["name"]
            published[title] = name; save(PUBLISHED, published)
            state["requests"].pop(title); save(STATE, state); made += 1
        path = "/api/2.0/knowledge/" + published[title]
        wrong = differences(page, rest("GET", path))
        if wrong:
            changed += wrong != ["state"]
            rest("PATCH", path, {"display_name": title, "description": page["description"], "body": page["content"], "synonyms": page["synonyms"],
                 "state": "PUBLISHED"}, update_mask="display_name,description,body,synonyms,state")
        link(published[title], TABLES.get(title, []), state)
    print(f"{made} created, {changed} updated, {gone} deleted, domain {where}")


def check():
    pages, published, links = load(PAGES, []), load(PUBLISHED, {}), load(STATE, {}).get("links", {})
    bad, linked = [f"{p['title']}: not published" for p in pages if p["title"] not in published], 0
    for p in pages:
        if p["title"] not in published: continue
        name = published[p["title"]]
        wrong = differences(p, rest("GET", "/api/2.0/knowledge/" + name))
        for table in TABLES.get(p["title"], []):
            stored = dbx.get("/api/2.0/knowledge/" + links.get(name, {}).get(table, "missing"))       # 404 also when the table is gone
            if stored.get("asset_id") == STAR + table: linked += 1
            else: wrong.append(f"link to {table}")
        if wrong: bad.append(f"{p['title']}: {', '.join(wrong)}")
    print("\n".join(bad) or f"all {len(pages)} pages are in the workspace, word for word, with {linked} links to tables")
    return not bad


def remove():
    published, state = load(PUBLISHED, {}), load(STATE, {})
    for title in list(published):
        rest("DELETE", "/api/2.0/knowledge/" + published.pop(title)); save(PUBLISHED, published)
    if state.get("made_domain"):
        rest("DELETE", "/api/2.0/" + state["domain"])                # refuses while somebody else's page is in it
        if state.get("made_tag"): rest("DELETE", f"/api/2.1/tag-policies/{DOMAIN}")
    STATE.unlink(missing_ok=True)
    print("removed")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--remove" in sys.argv: remove()
    else:
        if "--check" not in sys.argv: publish()
        sys.exit(0 if check() else 1)
