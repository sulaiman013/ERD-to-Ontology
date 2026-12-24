"""Makes the graph from the database, and lets a machine draw the conclusions.

    python build.py full     the ontology version, into graph/full (also without the word 'full')
    python build.py plain    the plain version for comparison, into graph/plain
    python build.py both     both

A graph is a list of facts with three parts: thing, property, value.
For example:  :Policy-69  :soldByAgent  :Person-1018
"""
import csv
import json
import shutil
import sys
import time
from collections import Counter
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

import duckdb
import owlrl
import pyoxigraph as ox
import pyshacl
import rdflib
import reasonable
from rdflib.namespace import OWL, RDF, RDFS, SH

HERE = Path(__file__).parent
DATABASE = HERE / "../../data/pilot.duckdb"
FULL = "https://example.org/insurance/"
PLAIN = "http://data.world/schema/insurance/"

rdflib.NORMALIZE_LITERALS = False  # keep every value exactly as the database has it


# ---------------------------------------------------------------------------------------------
# 1. From tables to facts
#
# Each entry reads one table: the address of the thing, its class, the query, and its properties.
# A property gets the value of a column, or a link to another thing if it starts with a colon.
# ---------------------------------------------------------------------------------------------

PLACES = """
    select geographic_location_identifier as place, coalesce(g.location_name, a.municipality_name) as city,
           g.state_code as state, a.line_1_address as street, a.postal_code
    from geographic_location g left join location_address a using (location_address_identifier)"""

SALES = """
    select p.policy_identifier as policy, policy_number, p.effective_date, p.expiration_date,
           agent.party_identifier as agent, holder.party_identifier as holder
    from policy p
    join agreement_party_role agent  on agent.agreement_identifier  = p.policy_identifier and agent.party_role_code  = 'AG'
    join agreement_party_role holder on holder.agreement_identifier = p.policy_identifier and holder.party_role_code = 'PH'"""

COVERAGE_YEARS = """
    select policy_coverage_detail_identifier as year, policy_identifier as policy, insurable_object_identifier as object,
           effective_date, expiration_date
    from policy_coverage_detail"""

PREMIUMS = """
    select policy_amount_identifier as id, policy_coverage_detail_identifier as year, policy_amount as amount,
           cast(policy_amount / 12 as decimal(15, 2)) as monthly, amount_type_code as period
    from policy_amount join premium using (policy_amount_identifier)"""

LIMITS = """
    select policy_amount_identifier as id, policy_coverage_detail_identifier as year, policy_amount as amount
    from policy_amount anti join premium using (policy_amount_identifier)"""

CLAIMS = """
    select claim_identifier as claim, company_claim_number, claim_open_date, claim_close_date,
           catastrophe_identifier as catastrophe, insurable_object_identifier as object,
           occurrence_identifier as event, policy_coverage_detail_identifier as year
    from claim join claim_coverage using (claim_identifier)"""

EVENTS = f"""
    select occurrence_identifier as event, occurrence_begin_date, place, city, state
    from occurrence left join ({PLACES}) on place = geographic_location_identifier"""

OBJECTS = f"""
    select insurable_object_identifier as object, place, city, state, street, postal_code
    from insurable_object join ({PLACES}) on place = geographic_location_identifier"""

AMOUNTS = """
    select claim_amount_identifier as id, claim_identifier as claim, claim_amount as amount
    from claim_amount join {} using (claim_amount_identifier)"""

FULL_TABLES = [
    ("Person-{person_identifier}", "Person", "select * from person",
     {"personId": "person_identifier", "firstName": "first_name", "middleName": "middle_name",
      "lastName": "last_name", "birthDate": "birth_date"}),
    ("Policy-{policy}", "Policy", SALES,
     {"policyNumber": "policy_number", "policyFirstDay": "effective_date", "policyLastDay": "expiration_date",
      "soldByAgent": ":Person-{agent}", "hasPolicyHolder": ":Person-{holder}"}),
    ("CoverageYear-{year}", "CoverageYear", COVERAGE_YEARS,
     {"hasPolicy": ":Policy-{policy}", "hasInsuredObject": ":InsuredObject-{object}",
      "coverageFirstDay": "effective_date", "coverageLastDay": "expiration_date"}),
    ("CoverageYear-{year}", None, PREMIUMS, {"hasPremiumAmount": ":Premium-{id}"}),
    ("Premium-{id}", "Premium", PREMIUMS, {"premiumAmount": "amount"}),
    ("CoverageYear-{year}", None, LIMITS, {"hasCoverLimit": ":CoverLimit-{id}"}),
    ("CoverLimit-{id}", "CoverLimit", LIMITS, {"coverLimitAmount": "amount"}),
    ("Claim-{claim}", "Claim", CLAIMS,
     {"claimNumber": "company_claim_number", "claimOpenDate": "claim_open_date", "claimCloseDate": "claim_close_date",
      "against": ":CoverageYear-{year}", "hasEvent": ":Event-{event}", "hasCatastrophe": ":Catastrophe-{catastrophe}",
      "involvesInsuredObject": ":InsuredObject-{object}"}),
    ("Event-{event}", "Event", EVENTS, {"eventDate": "occurrence_begin_date", "locatedIn": ":City-{city}-{state}"}),
    ("Catastrophe-{catastrophe_identifier}", "Catastrophe", "select * from catastrophe",
     {"catastropheName": "catastrophe_name"}),
    ("InsuredObject-{object}", "InsuredObject", OBJECTS,
     {"locatedIn": ":City-{city}-{state}", "streetAddress": "street", "postalCode": "postal_code"}),
    ("City-{city}-{state}", "City", PLACES, {"cityName": "city", "locatedIn": ":State-{state}"}),
    ("State-{state}", "State", PLACES, {"stateCode": "state"}),
]

# The plain version follows the public mapping of the benchmark: an agent and a policy holder are two things.
PEOPLE = """
    select distinct person.* from person
    join agreement_party_role on party_identifier = person_identifier and party_role_code = '{}'"""
NAMES = {"firstName": "first_name", "middleName": "middle_name", "lastName": "last_name", "birthDate": "birth_date"}

PLAIN_TABLES = [
    ("Agent-{person_identifier}", "Agent", PEOPLE.format("AG"), {"agentId": "person_identifier", **NAMES}),
    ("PolicyHolder-{person_identifier}", "PolicyHolder", PEOPLE.format("PH"),
     {"policyHolderId": "person_identifier", **NAMES}),
    ("Policy-{policy}", "Policy", SALES,
     {"policyNumber": "policy_number", "policyEffectiveDate": "effective_date", "policyExpirationDate": "expiration_date",
      "soldByAgent": ":Agent-{agent}", "hasPolicyHolder": ":PolicyHolder-{holder}"}),
    ("Policy-{policy}", None, COVERAGE_YEARS, {"hasPolicyCoverageDetail": ":PolicyCoverageDetail-{year}"}),
    ("PolicyCoverageDetail-{year}", "PolicyCoverageDetail", COVERAGE_YEARS,
     {"policyCoverageDetailId": "year", "hasPolicy": ":Policy-{policy}", "hasInsurableObject": ":InsurableObject-{object}",
      "policyCoverageEffectiveDate": "effective_date", "policyCoverageExpirationDate": "expiration_date"}),
    ("PolicyCoverageDetail-{year}", None, PREMIUMS, {"hasPremiumAmount": ":Premium-{id}"}),
    ("Premium-{id}", "Premium", PREMIUMS,
     {"premiumAmount": "amount", "premiumAmountMonthly": "monthly", "premiumPeriod": "period"}),
    ("PolicyCoverageDetail-{year}", None, LIMITS, {"hasPolicyAmount": ":PolicyAmount-{id}"}),
    ("PolicyAmount-{id}", "PolicyAmount", LIMITS, {"policyAmount": "amount"}),
    ("Claim-{claim}", "Claim", CLAIMS,
     {"claimNumber": "company_claim_number", "claimOpenDate": "claim_open_date", "claimCloseDate": "claim_close_date",
      "against": ":PolicyCoverageDetail-{year}", "hasOccurrence": ":Occurrence-{event}",
      "hasCatastrophe": ":Catastrophe-{catastrophe}", "involvesInsurableObject": ":InsurableObject-{object}"}),
    ("PolicyCoverageDetail-{year}", None, CLAIMS, {"hasClaim": ":Claim-{claim}"}),
    ("Occurrence-{event}", "Occurrence", EVENTS,
     {"occurrenceDate": "occurrence_begin_date", "hasLocation": ":Location-{place}"}),
    ("Catastrophe-{catastrophe_identifier}", "Catastrophe", "select * from catastrophe",
     {"catastropheName": "catastrophe_name"}),
    ("InsurableObject-{object}", "InsurableObject", OBJECTS, {"hasLocation": ":Location-{place}"}),
    ("Location-{place}", "Location", PLACES,
     {"city": "city", "state": "state", "addressLine1": "street", "zipCode": "postal_code"}),
]

for tables in (FULL_TABLES, PLAIN_TABLES):
    for kind in ("LossPayment", "LossReserve", "ExpensePayment", "ExpenseReserve"):
        table = AMOUNTS.format(kind.replace("Loss", "Loss_").replace("Expense", "Expense_"))
        tables.append(("Claim-{claim}", None, table, {f"has{kind}": ":ClaimAmount-{id}"}))
        tables.append(("ClaimAmount-{id}", kind, table, {f"{kind[0].lower()}{kind[1:]}Amount": "amount"}))


def literal(value):
    """A value from the database as a value in the graph. Days are stored without a time."""
    if isinstance(value, (date, datetime)):
        return ox.Literal(value.strftime("%Y-%m-%d"), datatype=ox.NamedNode(str(rdflib.XSD.date)))
    if isinstance(value, Decimal):
        whole = value == value.to_integral_value()  # 15000.00 is written 15000, as the graph store does
        return ox.Literal(str(int(value)) if whole else str(value).rstrip("0"), datatype=ox.NamedNode(str(rdflib.XSD.decimal)))
    return ox.Literal(value)  # text and whole numbers


def load_facts(tables, namespace):
    def address(template, row):
        names = [part.split("}")[0] for part in template.split("{")[1:]]
        if any(row[name] is None for name in names):
            return None
        return ox.NamedNode(namespace + template.format(**row).replace(" ", "_"))

    facts = set()
    with duckdb.connect(str(DATABASE), read_only=True) as database:
        for thing_template, class_name, query, properties in tables:
            result = database.execute(query)
            columns = [column[0].lower() for column in result.description]
            for values in result.fetchall():
                row = dict(zip(columns, values))
                thing = address(thing_template, row)
                if class_name:
                    facts.add((thing, IS_A, ox.NamedNode(namespace + class_name)))
                for name, source in properties.items():
                    if source.startswith(":"):
                        value = address(source[1:], row)
                    else:
                        value = None if row[source] is None else literal(row[source])
                    if value is not None:
                        facts.add((thing, ox.NamedNode(namespace + name), value))
    return facts


# ---------------------------------------------------------------------------------------------
# 2. Small helpers: two libraries, two ways to write the same fact
# ---------------------------------------------------------------------------------------------

IS_A = ox.NamedNode(str(RDF.type))
SAME_AS = ox.NamedNode(str(OWL.sameAs))


def to_rdflib(facts):
    def term(value):
        if isinstance(value, ox.Literal):
            return rdflib.Literal(value.value, datatype=rdflib.URIRef(value.datatype.value))
        return rdflib.URIRef(value.value)
    return [(term(s), term(p), term(o)) for s, p, o in facts]


def from_rdflib(triples, names):
    """Keeps what is said about our own things (not about words, blank nodes or 'x is x')."""
    def term(value):
        if isinstance(value, rdflib.Literal):
            return ox.Literal(str(value), datatype=ox.NamedNode(str(value.datatype or rdflib.XSD.string)))
        return ox.NamedNode(str(value))
    found = set()
    for s, p, o in triples:
        if not s.startswith(FULL) or s in names or not (p.startswith(FULL) or p == RDF.type):
            continue
        if isinstance(o, rdflib.BNode) or (p == RDF.type and not o.startswith(FULL)):
            continue
        found.add((term(s), term(p), term(o)))
    return found


def short(node):
    return node.value.removeprefix(FULL)


def only(facts, *properties):
    wanted = {FULL + name for name in properties}
    return {fact for fact in facts if fact[1].value in wanted}


# ---------------------------------------------------------------------------------------------
# 3. The machine draws conclusions
# ---------------------------------------------------------------------------------------------

def rules_by_hand():
    """The rules in by_hand.sparql, by name."""
    head, *rules = (HERE / "by_hand.sparql").read_text(encoding="utf-8").split("# RULE ")
    prefixes = "\n".join(line for line in head.splitlines() if line.startswith("PREFIX"))
    return {rule.split("\n")[0].strip(): prefixes + "\n#" + rule for rule in rules}


def run_by_hand(facts, *rules):
    store = ox.Store()
    store.bulk_extend(ox.Quad(*fact) for fact in facts)
    for rule in rules:
        store.update(rules_by_hand()[rule])
    return {(q.subject, q.predicate, q.object) for q in store} - facts


def merge_people(facts, same_person):
    """One person, one address: the lowest number. The person keeps both numbers as :personId."""
    keep = {}
    for one, _, other in sorted(same_person, key=lambda fact: int(short(fact[0]).split("-")[1]), reverse=True):
        keep[other] = one
    return {(keep.get(s, s), p, keep.get(o, o)) for s, p, o in facts}


def follow_chains(ontology, facts):
    """owlrl is a complete OWL RL reasoner, but slow. It gets only the facts that chains are made of."""
    graph = rdflib.Graph()
    for triple in ontology:
        if triple[1] not in (RDFS.label, RDFS.comment, OWL.hasKey):  # the key: see 'same person' in by_hand.sparql
            graph.add(triple)
    for triple in to_rdflib(only(facts, "soldByAgent", "hasPolicyHolder", "hasPolicy", "hasInsuredObject")):
        graph.add(triple)
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(graph)
    return graph


def check_claims(facts):
    """Runs the SHACL rules over all claims. Returns the facts ':breaksRule' and the messages."""
    data = rdflib.Graph()
    needed = only(facts, "against", "hasPolicy", "insures", "involvesInsuredObject", "hasEvent", "eventDate",
                  "claimOpenDate", "claimCloseDate", "coverageFirstDay", "coverageLastDay")
    needed |= {fact for fact in facts if fact[1] == IS_A and fact[2].value == FULL + "Claim"}
    for triple in to_rdflib(needed):
        data.add(triple)
    rules = rdflib.Graph().parse(HERE / "rules.ttl")
    broken, messages = set(), []
    for rule in sorted(rules.subjects(RDF.type, SH.NodeShape)):
        _, report, _ = pyshacl.validate(data, shacl_graph=rules, use_shapes=[str(rule)], inference="none")
        for result in report.subjects(RDF.type, SH.ValidationResult):
            claim = ox.NamedNode(str(report.value(result, SH.focusNode)))
            broken.add((claim, ox.NamedNode(FULL + "breaksRule"), ox.NamedNode(str(rule))))
            messages.append((short(claim), str(rule).removeprefix(FULL), str(report.value(result, SH.resultMessage))))
    messages = sorted(set(messages), key=lambda m: (m[1], int(m[0].split("-")[1])))
    about_rules = set()
    for rule in rules.subjects(RDF.type, SH.NodeShape):
        about_rules |= {(rule, p, o) for p in (RDFS.label, RDFS.comment) for o in rules.objects(rule, p)}
        about_rules.add((rule, RDF.type, rdflib.URIRef(FULL + "ClaimRule")))
    return broken, messages, about_rules


# ---------------------------------------------------------------------------------------------
# 4. Put together, count, save
# ---------------------------------------------------------------------------------------------

# How to group the conclusions in the summary.
KINDS = {
    "Roles, from what people did": ["Agent", "PolicyHolder", "Customer"],
    "The same relationship from the other end": ["sold", "bought", "hasCoverageYear", "hasClaim"],
    "Chains": ["soldPolicyTo", "insures"],
    "Lines of sales": ["standsBehind", "directlyConnectedTo"],
    "Kinds of catastrophe": ["Hurricane", "Tornado", "Storm", "Flood", "Weather", "Fire"],
    "Kinds of money": ["hasClaimAmount", "claimAmount", "ClaimAmount", "Reserve", "Expense"],
    "Places": ["locatedIn"],
    "Rules written by hand (by_hand.sparql)": ["sameAs", "calendarYear", "OwnPolicy", "PolicyWithoutClaims"],
    "Rules for a claim (rules.ttl)": ["breaksRule"],
    "To check": ["ToCheck"],
}


def name_of(fact):
    """What a fact is about: the class for 'is a', otherwise the property."""
    return short(fact[2]) if fact[1] == IS_A else fact[1].value.split("/")[-1].split("#")[-1]


def save(facts, files, folder, extra=()):
    folder = HERE / "graph" / folder
    if folder.exists():
        try:
            shutil.rmtree(folder)
        except PermissionError:
            sys.exit(f"Cannot replace {folder}: a program is still asking this graph. Close it and build again.")
    folder.mkdir(parents=True)
    store = ox.Store(str(folder))
    store.bulk_extend(ox.Quad(*fact) for fact in facts)
    for file in files:
        store.bulk_load(path=str(HERE / file), format=ox.RdfFormat.TURTLE)
    if extra:
        text = rdflib.Graph()
        for triple in extra:
            text.add(triple)
        store.bulk_load(text.serialize(format="nt").encode("utf-8"), format=ox.RdfFormat.N_TRIPLES)
    store.optimize()
    store.flush()
    return len(store)


def build_full():
    start = time.time()

    def step(text):
        print(f"  {time.time() - start:5.1f} s  {text}", flush=True)

    ontology = rdflib.Graph().parse(HERE / "insurance.ttl")
    names = set(ontology.subjects())
    print("The ontology version")

    records = load_facts(FULL_TABLES, FULL)
    step(f"{len(records):,} facts loaded from the database")

    same_person = run_by_hand(records, "same person")
    facts = merge_people(records, same_person)
    step(f"{len(same_person)} pairs of records merged into one person, {len(facts):,} facts left")

    chained = follow_chains(ontology, facts)
    known = facts | from_rdflib(chained, names)
    step("owlrl followed the chains")

    reasoner = reasonable.PyReasoner()
    reasoner.from_graph(list(ontology) + to_rdflib(known))
    known |= from_rdflib(reasoner.reason(), names)
    step("reasonable drew the other conclusions")

    by_hand = run_by_hand(known, "calendar year", "own policy", "policy without claims")
    step("our own rules ran")

    broken, messages, about_rules = check_claims(known)
    step("SHACL checked every claim")

    # What follows from the last two steps: an own policy and a claim that breaks a rule are 'to check'.
    reasoner.from_graph(to_rdflib(by_hand | broken))
    known |= by_hand | broken | from_rdflib(reasoner.reason(), names)
    conclusions = (known - facts) | same_person
    conclusions = {fact for fact in conclusions if not (fact[1] == IS_A and short(fact[2]) == "ClaimRule")}

    total = save(facts | conclusions, ["insurance.ttl"], "full", about_rules)
    with open(HERE / "graph" / "broken_rules.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["claim", "rule", "message"])
        writer.writerows(messages)
    seconds = round(time.time() - start, 1)
    step(f"saved: {total:,} facts, the ontology included")

    counts = Counter(name_of(fact) for fact in conclusions)
    left = dict(counts)
    print(f"\nFacts loaded: {len(facts):,}\nFacts concluded: {len(conclusions):,}")
    for kind, words in KINDS.items():
        print(f"  {kind}")
        for word in words:
            print(f"    {word:<22}{left.pop(word, 0):>8,}")
    if left:
        print("  Not in a group above\n    " + str(left))
    print("\nWhat the rules found")
    per_rule = Counter(short(fact[2]) for fact in broken)
    for rule, number in sorted(per_rule.items()):
        print(f"    {rule:<26}{number:>6}")
    print(f"    claims that break a rule  {len({fact[0] for fact in broken}):>6}")

    summary = {"seconds": seconds, "facts_loaded": len(facts), "facts_concluded": len(conclusions),
               "concluded": dict(sorted(counts.items())), "rules": dict(per_rule)}
    (HERE / "graph" / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")


def build_plain():
    start = time.time()
    facts = load_facts(PLAIN_TABLES, PLAIN)
    total = save(facts, ["plain.ttl"], "plain")
    print(f"The plain version\n  {time.time() - start:5.1f} s  {len(facts):,} facts loaded, nothing concluded, "
          f"{total:,} with the names\n")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "full"
    if mode not in ("full", "plain", "both"):
        sys.exit(__doc__)
    if mode in ("plain", "both"):
        build_plain()
    if mode in ("full", "both"):
        build_full()
