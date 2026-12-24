"""Checks the graph against separate SQL on the database, and tries to break the engine.

    python test_ontology.py        (after: python build.py both, and python describe.py)

The SQL here is written on its own: it shares nothing with build.py.
"""
import re
import sys
import threading
import time
from datetime import date, datetime
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import duckdb
import rdflib
from rdflib.namespace import OWL, RDF, RDFS

import describe
from engine import Graph, QueryError

HERE = Path(__file__).parent
database = duckdb.connect(str(HERE / "../../data/pilot.duckdb"), read_only=True)
full, plain = Graph(), Graph(plain=True)
failed = 0


def check(name, good, detail=""):
    global failed
    failed += not good
    print(("ok    " if good else "WRONG ") + name + (f"   {detail}" if detail else ""))


def tidy(value):
    if isinstance(value, (datetime, date)):
        return value.strftime("%Y-%m-%d")
    if isinstance(value, (Decimal, float)):
        return round(float(value), 4)
    return float(value) if isinstance(value, int) and not isinstance(value, bool) else value


def same(name, sparql, sql, graph=full):
    """The question to the graph and the question to the database must give the same rows."""
    from_graph = sorted([tuple(map(tidy, row)) for row in graph.run(sparql)["rows"]], key=str)
    from_sql = sorted([tuple(map(tidy, row)) for row in database.execute(WHO + sql).fetchall()], key=str)
    detail = f"{len(from_sql)} rows" if len(from_sql) != 1 else " ".join(str(v) for v in from_sql[0])
    check(name, from_graph == from_sql, detail if from_graph == from_sql else f"graph {from_graph[:3]}, SQL {from_sql[:3]}")


# Which address a person record ends up at: the lowest number among the records of the same person.
WHO = """
with who as (
    select p.person_identifier as record, ':Person-' || coalesce(min(q.person_identifier), p.person_identifier) as person
    from person p left join person q
      on q.first_name = p.first_name and q.last_name = p.last_name and q.birth_date = p.birth_date
    group by p.person_identifier),
sale as (
    select a.agreement_identifier as policy, s.person as seller, b.person as buyer
    from agreement_party_role a join who s on s.record = a.party_identifier
    join agreement_party_role h on h.agreement_identifier = a.agreement_identifier and h.party_role_code = 'PH'
    join who b on b.record = h.party_identifier
    where a.party_role_code = 'AG'),
cover as (
    select d.policy_coverage_detail_identifier as id, d.policy_identifier as policy, year(d.effective_date) as year,
           d.effective_date as first_day, d.expiration_date as last_day, d.insurable_object_identifier as object, g.state_code as state,
           (select sum(policy_amount) from policy_amount x where x.policy_coverage_detail_identifier = d.policy_coverage_detail_identifier
             and x.policy_amount_identifier in (select policy_amount_identifier from premium)) as premium,
           coalesce((select sum(claim_amount) from claim_coverage c join claim_amount using (claim_identifier)
             where c.policy_coverage_detail_identifier = d.policy_coverage_detail_identifier), 0) as loss,
           (select count(*) from claim_coverage c where c.policy_coverage_detail_identifier = d.policy_coverage_detail_identifier) as claims
    from policy_coverage_detail d join insurable_object o using (insurable_object_identifier)
    join geographic_location g on g.geographic_location_identifier = o.geographic_location_identifier),
claimed as (
    select c.*, o.occurrence_begin_date as happened, v.first_day, v.last_day, v.object as insured, k.catastrophe_name as catastrophe
    from claim c join occurrence o using (occurrence_identifier) join claim_coverage cc using (claim_identifier)
    join cover v on v.id = cc.policy_coverage_detail_identifier
    left join catastrophe k on k.catastrophe_identifier = c.catastrophe_identifier)
"""

print("\nTotals")
MONEY = """
SELECT {columns} ?premium (COALESCE(?paid, 0) AS ?loss) (COALESCE(?number, 0) AS ?claims) WHERE {{
  {{ SELECT {group} (SUM(?x) AS ?premium) WHERE {{ ?year :hasPremiumAmount/:premiumAmount ?x . {path} }} GROUP BY {group} }}
  OPTIONAL {{ SELECT {group} (SUM(?x) AS ?paid) (COUNT(DISTINCT ?claim) AS ?number)
             WHERE {{ ?claim :against ?year . {amount} . {path} }} GROUP BY {group} }} }}"""
AMOUNT = "?claim :hasClaimAmount/:claimAmount ?x"
KINDS = ("LossPayment", "LossReserve", "ExpensePayment", "ExpenseReserve")
PLAIN_AMOUNT = " UNION ".join(f"{{ ?claim :has{kind}/:{kind[0].lower()}{kind[1:]}Amount ?x }}" for kind in KINDS)


def money(group, path, amount=AMOUNT):
    return MONEY.format(columns=group, group=group, path=path, amount=amount)


same("policies", "SELECT (COUNT(*) AS ?n) { ?p a :Policy }", "select count(*) from policy")
same("coverage years", "SELECT (COUNT(*) AS ?n) { ?p a :CoverageYear }", "select count(*) from policy_coverage_detail")
same("claims", "SELECT (COUNT(*) AS ?n) { ?p a :Claim }", "select count(*) from claim")
same("premium", "SELECT (SUM(?x) AS ?n) { ?p :premiumAmount ?x }", "select sum(premium) from cover")
same("total loss", "SELECT (SUM(?x) AS ?n) { ?c :hasClaimAmount/:claimAmount ?x }", "select sum(claim_amount) from claim_amount")
same("premium, loss, claims by calendar year", money("?y", "?year :calendarYear ?y"),
     "select year, sum(premium), sum(loss), sum(claims) from cover group by 1")
same("premium, loss, claims by agent", money("?a", "?year :hasPolicy/:soldByAgent ?a"),
     "select seller, sum(premium), sum(loss), sum(claims) from cover join sale using (policy) group by 1")
same("premium, loss, claims by state", money("?s", "?year :hasInsuredObject/:locatedIn/:stateCode ?s"),
     "select state, sum(premium), sum(loss), sum(claims) from cover group by 1")
same("premium, loss, claims by policy", money("?p", "?year :hasPolicy/:policyNumber ?p"),
     "select policy_number, sum(premium), sum(loss), sum(claims) from cover join policy on policy_identifier = policy group by 1")
same("cover limit on 31 December 2024",
     """SELECT (COUNT(DISTINCT ?p) AS ?n) (SUM(?x) AS ?limit) { ?y :coverageFirstDay ?a ; :coverageLastDay ?b ; :hasPolicy ?p ;
        :hasCoverLimit/:coverLimitAmount ?x . FILTER (?a <= "2024-12-31"^^xsd:date && ?b >= "2024-12-31"^^xsd:date) }""",
     """select count(distinct policy_identifier), sum(policy_amount) from policy_amount x join cover on id = policy_coverage_detail_identifier
        where amount_type_code is null and date '2024-12-31' between first_day and last_day""")

print("\nPeople")
same("persons after merging", "SELECT (COUNT(*) AS ?n) { ?p a :Person }", "select count(distinct person) from who")
same("records", "SELECT (COUNT(?i) AS ?n) { ?p a :Person ; :personId ?i }", "select count(*) from person")
same("which record is which person", "SELECT ?i ?p { ?p :personId ?i }", "select record, person from who")
same("same person, twice entered", "SELECT ?p { ?p owl:sameAs ?q }", "select person from who group by 1 having count(*) > 1")
same("everybody keeps one name and one birth date", "SELECT ?p (COUNT(*) AS ?n) { ?p :firstName ?f ; :lastName ?l ; :birthDate ?b } GROUP BY ?p",
     "select person, 1 from who join person on person_identifier = record where birth_date is not null group by 1")
same("same name, other birth date: still two people",
     "SELECT ?f ?l (COUNT(DISTINCT ?p) AS ?n) { ?p :firstName ?f ; :lastName ?l } GROUP BY ?f ?l HAVING (COUNT(DISTINCT ?p) > 1)",
     "select first_name, last_name, count(distinct birth_date) from person group by 1, 2 having count(distinct birth_date) > 1")

print("\nConclusions")
same("agents", "SELECT ?p { ?p a :Agent }", "select distinct seller from sale")
same("policy holders", "SELECT ?p { ?p a :PolicyHolder }", "select distinct buyer from sale")
same("customers", "SELECT ?p { ?p a :Customer }", "select distinct buyer from sale")
same("both roles", "SELECT ?p { ?p a :Agent , :PolicyHolder }", "select seller from sale intersect select buyer from sale")
same("sold", "SELECT ?a ?n { ?a :sold/:policyNumber ?n }", "select seller, policy_number from sale join policy on policy_identifier = policy")
same("bought", "SELECT ?a ?n { ?a :bought/:policyNumber ?n }", "select buyer, policy_number from sale join policy on policy_identifier = policy")
same("sold a policy to", "SELECT ?a ?b { ?a :soldPolicyTo ?b }", "select distinct seller, buyer from sale")
same("stands behind", "SELECT ?a ?b { ?a :standsBehind ?b }",
     """select * from (with recursive line(a, b) as (select seller, buyer from sale union select a, buyer from line join sale on seller = b)
        select a, b from line)""")
same("directly connected to", "SELECT ?a ?b { ?a :directlyConnectedTo ?b }",
     "select seller, buyer from sale union select buyer, seller from sale")
same("connected to person 1018, over any number of steps", "SELECT ?b { :Person-1018 :directlyConnectedTo+ ?b }",
     """select * from (with recursive
        pair(a, b) as (select seller, buyer from sale union select buyer, seller from sale),
        near(p) as (select ':Person-1018' union select b from near join pair on a = p) select p from near)""")
same("coverage years of a policy", "SELECT ?p ?y { ?p :hasCoverageYear ?y }",
     "select ':Policy-' || policy, ':CoverageYear-' || id from cover")
same("claims of a coverage year", "SELECT ?y ?c { ?y :hasClaim ?c }",
     "select ':CoverageYear-' || policy_coverage_detail_identifier, ':Claim-' || claim_identifier from claim_coverage")
same("what a policy insures", "SELECT ?p ?o { ?p :insures ?o }",
     "select distinct ':Policy-' || policy, ':InsuredObject-' || object from cover")
same("claims about a storm", "SELECT ?c { ?c :hasCatastrophe/a :Storm }",
     "select ':Claim-' || claim_identifier from claimed where catastrophe in ('Hurricane', 'Tornado')")
same("claims about weather", "SELECT ?c { ?c :hasCatastrophe/a :Weather }",
     "select ':Claim-' || claim_identifier from claimed where catastrophe in ('Hurricane', 'Tornado', 'Flood')")
same("claims about a fire", "SELECT ?c { ?c :hasCatastrophe/a :Fire }",
     "select ':Claim-' || claim_identifier from claimed where catastrophe = 'Fire'")
same("claim amounts, all kinds", "SELECT ?c ?a ?x { ?c :hasClaimAmount ?a . ?a :claimAmount ?x }",
     "select ':Claim-' || claim_identifier, ':ClaimAmount-' || claim_amount_identifier, claim_amount from claim_amount")
same("reserves", "SELECT (SUM(?x) AS ?n) { ?a a :Reserve ; :claimAmount ?x }",
     "select sum(claim_amount) from claim_amount where claim_amount_identifier in (from loss_reserve union from expense_reserve)")
same("expenses", "SELECT (SUM(?x) AS ?n) { ?a a :Expense ; :claimAmount ?x }",
     "select sum(claim_amount) from claim_amount where claim_amount_identifier in (from expense_payment union from expense_reserve)")
same("state of an insured object", "SELECT ?o ?s { ?o a :InsuredObject ; :locatedIn/:stateCode ?s }",
     "select distinct ':InsuredObject-' || object, state from cover")
same("state of an event", "SELECT ?e ?s { ?e a :Event ; :locatedIn/:stateCode ?s }",
     "select ':Event-' || occurrence_identifier, state_code from occurrence join geographic_location using (geographic_location_identifier)")

print("\nConclusions by our own rules")
same("calendar year", "SELECT ?y ?n { ?y :calendarYear ?n }", "select ':CoverageYear-' || id, year from cover")
same("own policies", "SELECT ?p { ?p a :OwnPolicy }", "select ':Policy-' || policy from sale where seller = buyer")
same("policies without claims", "SELECT ?p { ?p a :PolicyWithoutClaims }",
     "select ':Policy-' || policy from cover group by policy having sum(claims) = 0")

print("\nRules for a claim")
for rule, condition in (("EventInsideCoverageYear", "happened < first_day or happened > last_day"),
                        ("ObjectOfThePolicy", "insurable_object_identifier <> insured"),
                        ("DaysInOrder", "happened > claim_open_date or claim_open_date > claim_close_date")):
    same(rule, f"SELECT ?c {{ ?c :breaksRule :{rule} }}", f"select ':Claim-' || claim_identifier from claimed where {condition}")
same("to check", "SELECT ?x { ?x a :ToCheck }",
     """select ':Policy-' || policy from sale where seller = buyer union select ':Claim-' || claim_identifier from claimed
        where happened < first_day or happened > last_day or insurable_object_identifier <> insured
           or happened > claim_open_date or claim_open_date > claim_close_date""")

print("\nDo the rules catch a claim that is wrong? (one good claim, spoiled in three ways)")
import build  # noqa: E402

THING = "https://example.org/insurance/"


def spoiled(changes):
    values = {"eventDate": "2020-03-01", "claimOpenDate": "2020-03-01", "claimCloseDate": "2020-03-01", "names": "InsuredObject-1", **changes}
    text = f"""@prefix : <{THING}> . @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
        :Claim-1 a :Claim ; :hasEvent :Event-1 ; :against :CoverageYear-1 ; :involvesInsuredObject :{values['names']} ;
            :claimOpenDate "{values['claimOpenDate']}"^^xsd:date ; :claimCloseDate "{values['claimCloseDate']}"^^xsd:date .
        :Event-1 :eventDate "{values['eventDate']}"^^xsd:date .
        :CoverageYear-1 :hasPolicy :Policy-1 ; :coverageFirstDay "2020-03-01"^^xsd:date ; :coverageLastDay "2021-02-28"^^xsd:date .
        :Policy-1 :insures :InsuredObject-1 ."""
    facts = {(q.subject, q.predicate, q.object) for q in build.ox.parse(text.encode(), format=build.ox.RdfFormat.TURTLE)}
    return {rule.value.removeprefix(THING) for _, _, rule in build.check_claims(facts)[0]}


check("everything on the first day of cover: fine", spoiled({}) == set())
check("everything on the last day of cover: fine",
      spoiled({"eventDate": "2021-02-28", "claimOpenDate": "2021-02-28", "claimCloseDate": "2021-02-28"}) == set())
check("event on the day before", spoiled({"eventDate": "2020-02-29"}) == {"EventInsideCoverageYear"})
check("another object", spoiled({"names": "InsuredObject-2"}) == {"ObjectOfThePolicy"})
check("opened before it happened", spoiled({"eventDate": "2020-03-02", "claimCloseDate": "2020-03-05"}) == {"DaysInOrder"})
check("closed before it was opened", spoiled({"claimOpenDate": "2020-04-01"}) == {"DaysInOrder"})

print("\nWhy 'same person' is a rule of our own: the two reasoners on the people who share a full name")
import owlrl  # noqa: E402
import reasonable  # noqa: E402

namesakes = database.execute("""select person_identifier, first_name, last_name, birth_date from person
    where (first_name, last_name) in (select (first_name, last_name) from person group by first_name, last_name having count(*) > 1)""").fetchall()
people = rdflib.Graph().parse(HERE / "insurance.ttl")
for number, first, last, born in namesakes:
    person = rdflib.URIRef(f"{THING}Person-{number}")
    people.add((person, RDF.type, rdflib.URIRef(THING + "Person")))
    for word, value in (("firstName", first), ("lastName", last), ("birthDate", born.date())):
        people.add((person, rdflib.URIRef(THING + word), rdflib.Literal(value)))


def merged(triples):
    return {frozenset((s, o)) for s, p, o in triples if p == OWL.sameAs and s != o and "Person-" in s and "Person-" in o}


right = {frozenset(rdflib.URIRef(THING + word.strip(":")) for word in row) for row in full.run("SELECT ?p ?q { ?p owl:sameAs ?q }")["rows"]}
fast = reasonable.PyReasoner()
fast.from_graph(people)
by_reasonable = merged(fast.reason())
owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(people)
by_owlrl = merged(people)
born = {rdflib.URIRef(f"{THING}Person-{row[0]}"): row[3] for row in namesakes}
wrong = [pair for pair in by_owlrl if len({born[p] for p in pair}) > 1]
print(f"      pairs that are one person: {len(right)}. reasonable finds {len(by_reasonable)}. "
      f"owlrl finds {len(by_owlrl)}, of which {len(wrong)} have different birth dates.")
check("our rule merges only equal birth dates", all(len({born[p] for p in pair}) == 1 for pair in right))

print("\nThe plain version")
same("premium, loss, claims by year", money("?y", "?year :policyCoverageEffectiveDate ?d . BIND(YEAR(?d) AS ?y)", PLAIN_AMOUNT),
     "select year, sum(premium), sum(loss), sum(claims) from cover group by 1", plain)
same("premium, loss, claims by agent record", money("?a", "?year :hasPolicy/:soldByAgent/:agentId ?a", PLAIN_AMOUNT),
     """select party_identifier, sum(premium), sum(loss), sum(claims) from cover join agreement_party_role on agreement_identifier = policy
        where party_role_code = 'AG' group by 1""", plain)
same("premium, loss, claims by state", money("?s", "?year :hasInsurableObject/:hasLocation/:state ?s", PLAIN_AMOUNT),
     "select state, sum(premium), sum(loss), sum(claims) from cover group by 1", plain)
same("policy holders with name and birth date", "SELECT ?i ?f ?l ?b { ?p a :PolicyHolder ; :policyHolderId ?i ; :firstName ?f ; :lastName ?l OPTIONAL { ?p :birthDate ?b } }",
     """select person_identifier, first_name, last_name, birth_date from person
        where person_identifier in (select party_identifier from agreement_party_role where party_role_code = 'PH')""", plain)
same("cover limits", "SELECT (COUNT(*) AS ?n) (SUM(?x) AS ?s) { ?d :hasPolicyAmount/:policyAmount ?x }",
     "select count(*), sum(policy_amount) from policy_amount where policy_amount_identifier not in (from premium)", plain)
same("events", "SELECT ?c ?d { ?x :claimNumber ?c ; :hasOccurrence/:occurrenceDate ?d }",
     "select company_claim_number, happened from claimed", plain)
check("no thing is agent and policy holder", plain.run("ASK { ?x a :Agent , :PolicyHolder }")["rows"] == [[False]])
check("no sentences in it", plain.run("ASK { ?x rdfs:comment ?y }")["rows"] == [[False]])

print("\nWhat the AI reads")
for file, graph, text in (("ontology", full, describe.ontology_page()), ("plain", plain, describe.plain_page())):
    page = (describe.CONTEXT / f"{file}.md").read_text(encoding="utf-8")
    check(f"{file}.md is up to date", page == text, f"{len(page):,} characters")
    check(f"{file}.md is short enough", len(page) < 20_000)
    for number, example in enumerate(re.findall(r"```sparql\n(.*?)```", page, re.S), 1):
        answer = graph.run(example)
        check(f"{file}.md, example {number} works", len(answer["rows"]) > 0, f"{len(answer['rows'])} rows, first: {answer['rows'][0]}")
ontology = rdflib.Graph().parse(HERE / "insurance.ttl")
page = (describe.CONTEXT / "ontology.md").read_text(encoding="utf-8")
words = {str(s).split("/")[-1] for s in ontology.subjects(RDF.type) if str(s).startswith(THING) and str(s) != THING}
check("every word of the ontology is on the page", all(f"- `:{word}`" in page for word in words), f"{len(words)} words")
check("every sentence too", all(str(c) in page for c in ontology.objects(None, RDFS.comment)))
kinds = {OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty}
used = {row[0][1:] for row in full.run("SELECT DISTINCT ?p { ?s ?p ?o }")["rows"] if row[0].startswith(":")} | {
        row[0][1:] for row in full.run("SELECT DISTINCT ?c { ?s a ?c }")["rows"] if row[0].startswith(":")}
declared = {str(s).split("/")[-1] for kind in kinds for s in ontology.subjects(RDF.type, kind)}
check("the graph uses only words of the ontology", used <= declared, str(used - declared or ""))
check("every word is used in the graph", declared <= used, str(declared - used or ""))
dashes = re.compile("[\u2013\u2014]")
check("no long dashes in any file", not [f.name for f in [*HERE.glob("*.*"), *describe.CONTEXT.glob("*.md")]
                                       if f.is_file() and dashes.search(f.read_text(encoding="utf-8"))])

print("\nThe engine")


def refused(sparql, words="", graph=full):
    try:
        graph.run(sparql)
        return False
    except QueryError as error:
        return words in str(error)


calls = []


class Listener(BaseHTTPRequestHandler):
    def do_GET(self):
        calls.append(self.path)
        self.send_response(500)
        self.end_headers()
    do_POST = do_GET
    log_message = lambda *_: None  # noqa: E731


server = HTTPServer(("127.0.0.1", 0), Listener)
threading.Thread(target=server.serve_forever, daemon=True).start()
web = f"<http://127.0.0.1:{server.server_port}/>"


def files():
    return {(f.name, f.stat().st_size, f.stat().st_mtime_ns) for f in (HERE / "graph").rglob("*") if f.is_file()}


before = files()
for text in (f"SELECT * {{ SERVICE {web} {{ ?s ?p ?o }} }}", f"SELECT * {{ service silent {web} {{ ?s ?p ?o }} }}",
             f"SELECT * {{ \\u0053ERVICE {web} {{ ?s ?p ?o }} }}", f"SELECT * {{ ?a a :Claim . #>\n SERVICE{web}{{ ?s ?p ?o }} }}",
             f"SELECT * {{ BIND('\\'' AS ?x) SERVICE {web} {{ ?s ?p ?o }} BIND('' AS ?y) }}",
             f"SELECT * {{ BIND(\"#\" AS ?x) SERVICE {web} {{ ?s ?p ?o }} }}",
             f"SELECT * {{ BIND(<http://x/#> AS ?x) SERVICE {web} {{ ?s ?p ?o }} }}",
             f"SELECT * {{ BIND(1 AS ?x) FILTER(?x<3) SERVICE {web} {{ ?s ?p ?o }} FILTER(?x>0) }}",
             f"SELECT * {{ ?a :personId 1SERVICE {web} {{ ?s ?p ?o }} }}", f"SELECT * {{ VALUES ?u {{ {web} }} SERVICE?u{{ ?s ?p ?o }} }}",
             "SELECT * { SERVICE:x { ?s ?p ?o } }", f"SELECT * {{ ?a a :Claim.SERVICE{web}{{ ?s ?p ?o }} }}",
             f"SELECT * {{ OPTIONAL {{ ?x rdfs:a\\'b ?y }} SERVICE {web} {{ ?s ?p ?o }} BIND('' AS ?z) }}",
             f"SELECT * FROM {web} {{ ?s ?p ?o }}", "SELECT * FROM <file:///C:/Windows/win.ini> { ?s ?p ?o }",
             f"LOAD {web}", "LOAD <file:///C:/Windows/win.ini>", "INSERT DATA { :Claim-1 :claimNumber \"1\" }",
             "DELETE WHERE { ?s ?p ?o }", "CLEAR ALL", "DROP ALL", "CONSTRUCT WHERE { ?s ?p ?o }", "DESCRIBE :Claim-1",
             "SELECT ?s { ?s ?p ?o } ; DELETE WHERE { ?s ?p ?o }", "", "hello"):
    check("refused: " + " ".join(text.replace(web, "<web>").split())[:75], refused(text))
check("nothing reached the web", not calls, str(calls or ""))
check("the files of the graph are unchanged", files() == before)
check("a word in a text or a comment is no reason to refuse",
      full.run('SELECT ("SERVICE FROM" AS ?x) { } # INSERT')["rows"] == [["SERVICE FROM"]])
check("an unknown name is an error with a hint", refused("SELECT * { ?p :premium ?x }", ":premiumAmount"))
check("so is an unknown thing", refused("SELECT * { :Policy-999999 ?p ?o }", "There is no :Policy-999999"))
check("a wrong prefix", refused("PREFIX : <http://other/> SELECT * { ?p a :Policy }", "leave out"))
check("a path with | that would lose equal amounts",
      all(refused(text, "UNION", plain) for text in (
          "SELECT (SUM(?x) AS ?n) { ?a :lossPaymentAmount|:lossReserveAmount ?x }",
          "SELECT ?x { ?c (:hasLossPayment/:lossPaymentAmount)|(:hasLossReserve/:lossReserveAmount) ?x }")))
check("a path with | that is fine",
      plain.run("SELECT (COUNT(*) AS ?n) { :Agent-1018 (^:soldByAgent/:hasPolicyHolder|^:hasPolicyHolder/:soldByAgent)+ ?b }")["rows"][0][0] > 1
      and plain.run("ASK { ?p :soldByAgent|:hasPolicyHolder ?x FILTER(1 = 1 || 1 = 2) }")["rows"] == [[True]])
check("too many rows", refused("SELECT * { ?s ?p ?o }", "200,000"))
check("too much memory", refused("SELECT ?a ?b { ?a a :Claim . ?b a :Claim . ?c a :City } ORDER BY ?b ?a", "too much memory"))
row = full.run("""SELECT ?person ?name ?born ?number ?money (AVG(?money) AS ?average) (?money > 1 AS ?yes) (:daysBetween(?a, ?b) AS ?days) ?nothing
    { ?person :personId 1018 ; :firstName ?name ; :birthDate ?born ; :personId ?number ; :sold/:hasCoverageYear ?y .
      ?y :hasPremiumAmount/:premiumAmount ?money ; :coverageFirstDay ?a ; :coverageLastDay ?b . FILTER (DATATYPE(?born) = xsd:date) }
    GROUP BY ?person ?name ?born ?number ?money ?a ?b ?nothing LIMIT 1""")["rows"][0]
check("plain Python values", [type(v) for v in row] == [str, str, str, int, int, int, bool, int, type(None)], str(row))

SLOW = "SELECT (COUNT(*) AS ?n) { ?a a :Claim . ?b a :Claim . ?c a :Claim . ?a :claimOpenDate ?x . ?b :claimOpenDate ?y FILTER (?x < ?y) }"
results, times = [], []


def slow():
    start = time.time()
    results.append(refused(SLOW, "30 seconds"))
    times.append(time.time() - start)


def quick(number):
    for _ in range(25):
        year = 2015 + number
        got = full.run(f"SELECT (SUM(?x) AS ?n) {{ ?y :calendarYear {year} ; :hasPremiumAmount/:premiumAmount ?x }}")["rows"][0][0]
        results.append(got == expected[year])


expected = {y: float(p) for y, p in database.execute(WHO + "select year, sum(premium) from cover group by 1").fetchall()}
start = time.time()
threads = [threading.Thread(target=slow) for _ in range(3)] + [threading.Thread(target=quick, args=(n,)) for n in range(9)]
for thread in threads:
    thread.start()
for thread in threads[3:]:
    thread.join()
quick_time = time.time() - start
for thread in threads:
    thread.join()
check("12 threads at once, 3 of them stuck: all others right", len(results) == 228 and all(results), f"225 quick questions in {quick_time:.1f} s")
check("the stuck ones stopped after 30 seconds", all(29 < t < 33 for t in times), ", ".join(f"{t:.1f}" for t in times))
check("and the graph still answers", full.run("ASK { ?x a :Policy }")["rows"] == [[True]])

print(f"\n{'Everything is right.' if not failed else f'{failed} checks are WRONG.'}")
full.close()
plain.close()
sys.exit(bool(failed))
