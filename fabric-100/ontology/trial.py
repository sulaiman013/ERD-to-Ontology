"""A tiny trial: can an ontology of Fabric (new format, TMDL) be made here, what comes back, and what does its MCP server offer? NOT the ontology of the test.

    python ontology/trial.py --make      creates acme_ontology_trial once: two entity types on tables of the star, one relationship, one description, one synonym, one rule
    python ontology/trial.py --read      getDefinition, the list of tools of the MCP server, and the tools that only read. Everything is saved in trial/, without ids

ask_ontology and search_ontology are never called: an AI of Microsoft runs in them. READ_ONLY names the only tools that this file may call.
"""
import base64
import json
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import fabric

NAME, BOX = "acme_ontology_trial", HERE / "trial"
READ_ONLY = ("list_ontology_entities", "list_ontology_entity_types", "list_ontology_rules")
KIND = {"BIGINT": "int64", "STRING": "string", "DATE": "dateTime"}


def table(name, columns):
    lines = [f"table {name}", ""]
    for column, kind in columns:
        lines += [f"\tcolumn {column}", f"\t\tdataType: {kind}", f"\t\tsourceColumn: {column}", ""]
    return "\n".join([*lines, f"\tpartition {name} = entity", "\t\tmode: directLake", "\t\tsource", f"\t\t\tentityName: {name}", "\t\t\tschemaName: acme_star", "\t\t\texpressionSource: LakehouseSource", ""])


def entity(name, backing, key, properties, before="", more=()):
    lines = [*([f"/// {before}"] if before else []), f"entity {name}", f"\tbackingTable: {backing}", f"\tkeyProperty: {key}", *more, ""]
    for prop, kind, column in properties:
        lines += [f"\tproperty {prop}", f"\t\tdataType: {kind}", "", "\t\tbackingConfiguration", f"\t\t\tvalueColumn: {backing}.{column}", ""]
    return "\n".join(lines)


PARTS = {
    ".platform": json.dumps({"$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json", "metadata": {"type": "Ontology", "displayName": NAME}, "config": {"version": "2.0", "logicalId": "00000000-0000-0000-0000-000000000000"}}, indent=2),
    "database.tmdl": "database\n\tcompatibilityLevel: 1000000\n",
    "model.tmdl": "model Model\n\nref table dim_policy\nref table dim_policy_holder\nref table fact_coverage_year\n\nref entity Policy\nref entity PolicyHolder\n\nref namespace default\n\nref rule RenewalIsSamePolicy\n",
    "namespaces/default.tmdl": "namespace default\n\tlineageTag: default\n",
    "expressions.tmdl": 'expression LakehouseSource =\n\t\tlet\n\t\t    Source = AzureStorage.DataLake("https://onelake.dfs.fabric.microsoft.com/<workspace>/<lakehouse>", [HierarchicalNavigation=true])\n\t\tin\n\t\t    Source\n',
    "tables/dim_policy.tmdl": table("dim_policy", [("policy_key", "int64"), ("policy_number", "string"), ("policy_start_date", "dateTime")]),
    "tables/dim_policy_holder.tmdl": table("dim_policy_holder", [("policy_holder_key", "int64"), ("full_name", "string")]),
    "tables/fact_coverage_year.tmdl": table("fact_coverage_year", [("policy_key", "int64"), ("policy_holder_key", "int64")]),
    "relationships.tmdl": "relationship years_to_policy\n\tfromColumn: fact_coverage_year.policy_key\n\ttoColumn: dim_policy.policy_key\n\nrelationship years_to_holder\n\tfromColumn: fact_coverage_year.policy_holder_key\n\ttoColumn: dim_policy_holder.policy_holder_key\n",
    "entities/Policy.tmdl": entity("Policy", "dim_policy", "PolicyKey", [("PolicyKey", "int64", "policy_key"), ("PolicyNumber", "string", "policy_number"), ("StartDate", "dateTime", "policy_start_date")], "One contract between a customer and the company. It stays the same policy when it is renewed."),
    "entities/PolicyHolder.tmdl": entity("PolicyHolder", "dim_policy_holder", "PolicyHolderKey", [("PolicyHolderKey", "int64", "policy_holder_key"), ("FullName", "string", "full_name")], more=("\tsynonym customer",)),
    "entityRelationships.tmdl": "entityRelationship holdsPolicy\n\tfromEntity: PolicyHolder\n\ttoEntity: Policy\n\n\tbackingConfiguration\n\t\ttype: table\n\t\ttable: fact_coverage_year\n\t\tfromRelationship: years_to_holder\n\t\ttoRelationship: years_to_policy\n",
    "rules/RenewalIsSamePolicy.tmdl": "rule RenewalIsSamePolicy\n\tstatement: A renewed policy counts once, however many years it runs.\n\truleReferencedEntity Policy\n",
}


def save(name, text):
    BOX.mkdir(exist_ok=True)
    (BOX / name).write_text(fabric.clean(text if isinstance(text, str) else json.dumps(text, indent=1, ensure_ascii=False)), encoding="utf-8", newline="\n")


def timed(work, *a):
    start = time.time()
    return work(*a), round(time.time() - start, 1)


def make():
    if fabric.item(NAME, "Ontology"):
        sys.exit("it is already there")
    fill = lambda t: t.replace("<workspace>", fabric.workspace()).replace("<lakehouse>", fabric.item(fabric.LAKEHOUSE, "Lakehouse"))
    body = {"displayName": NAME, "description": "A tiny trial with made-up data. Not the real one.", "definition": {"parts": [{"path": p, "payloadType": "InlineBase64", "payload": base64.b64encode(fill(t).encode()).decode()} for p, t in PARTS.items()]}}
    try:
        made, seconds = timed(lambda: fabric.operation(fabric.call("POST", f"{fabric.FABRIC}workspaces/{fabric.workspace()}/ontologies", body, tries=(None,))))
    except fabric.FabricError as error:
        save("refused.txt", str(error))
        sys.exit(f"REFUSED: {error}")
    save("made.json", made)
    print("made in", seconds, "s, generation", (made.get("properties") or {}).get("generation"))


class Server:
    """The MCP server of the ontology."""

    def __init__(self):
        self.where, self.session, self.n = f"{fabric.FABRIC}mcp/dataPlane/workspaces/{fabric.workspace()}/items/{fabric.item(NAME, 'Ontology')}/ontologyEndpoint", None, 0

    def rpc(self, method, params=None):
        self.n += 1
        head = {"Accept": "application/json, text/event-stream", **({"Mcp-Session-Id": self.session} if self.session else {})}
        raw, headers = fabric.call("POST", self.where, {"jsonrpc": "2.0", "id": self.n, "method": method, "params": params or {}}, raw=True, headers=head, tries=(None,))
        self.session = {k.lower(): v for k, v in headers.items()}.get("mcp-session-id") or self.session
        text = raw.decode("utf-8", "replace")
        lines = [line[5:] for line in text.splitlines() if line.startswith("data:")]
        return json.loads(lines[-1] if lines else text)

    def tool(self, name, arguments):
        if name not in READ_ONLY:
            raise ValueError(f"{name} is not a tool that only reads")
        return self.rpc("tools/call", {"name": name, "arguments": arguments})


def read():
    where = f"{fabric.FABRIC}workspaces/{fabric.workspace()}/ontologies/{fabric.item(NAME, 'Ontology')}"
    save("item.json", fabric.call("GET", where)[0])
    got, seconds = timed(lambda: fabric.operation(fabric.call("POST", f"{where}/getDefinition", {}), pause=0.5))
    back = {p["path"]: base64.b64decode(p["payload"]).decode("utf-8").replace("\r\n", "\n") for p in got["definition"]["parts"]}
    save("given-back.tmdl", "\n\n".join(f"==== {p}\n{t.strip()}" for p, t in sorted(back.items())))
    print(f"getDefinition: {seconds} s, {len(back)} parts, missing {sorted(set(PARTS) - set(back))}, new {sorted(set(back) - set(PARTS))}")
    squeeze = lambda t: {line.strip() for line in t.splitlines() if line.strip()}
    for path in sorted(set(PARTS) & set(back)):
        lost, more = squeeze(PARTS[path].replace("<workspace>", fabric.workspace()).replace("<lakehouse>", fabric.item(fabric.LAKEHOUSE, "Lakehouse"))) - squeeze(back[path]), squeeze(back[path]) - squeeze(PARTS[path])
        if lost:
            print("  not given back in", path, [fabric.clean(x) for x in lost])
        if [m for m in more if not m.startswith(("lineageTag", "Source ="))]:
            print("  new in", path, [fabric.clean(x) for x in more if not x.startswith(("lineageTag", "Source ="))][:6])
    server = Server()
    try:
        hello, seconds = timed(server.rpc, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "acme-100", "version": "1"}})
        print("initialize:", seconds, "s", hello.get("result", {}).get("serverInfo"))
        tools, seconds = timed(server.rpc, "tools/list")
    except fabric.FabricError as error:
        save("mcp-refused.txt", str(error))
        sys.exit(f"MCP REFUSED: {error}")
    save("tools.json", tools)
    print("tools/list:", seconds, "s", [t["name"] for t in tools["result"]["tools"]])
    words = {"description": "It stays the same policy", "synonym": "customer", "relationship": "holdsPolicy", "rule": "counts once"}
    for name, arguments in (("list_ontology_entities", {}), ("list_ontology_entities", {"entityName": "PolicyHolder"}), ("list_ontology_rules", {}), ("list_ontology_rules", {"entityNames": ["Policy"]}), ("list_ontology_entities", {"entityName": "Holder"})):
        try:
            got, seconds = timed(server.tool, name, arguments)
        except fabric.FabricError as error:
            print(f"{name} {arguments}: REFUSED {str(error)[:300]}")
            continue
        text = json.dumps(got, ensure_ascii=False)
        save(f"{name}{'-' + str(list(arguments.values())[0]).strip('[]').replace(chr(39), '') if arguments else ''}.json", got)
        print(f"{name} {arguments}: {seconds} s, {len(text):,} characters, comes back: {[k for k, w in words.items() if w in text]}, error {got.get('result', {}).get('isError')}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    make() if "--make" in sys.argv else read() if "--read" in sys.argv else print(__doc__)
