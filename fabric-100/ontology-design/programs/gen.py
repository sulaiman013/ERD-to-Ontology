"""Builds model.yml and pages-to-ontology.csv from the 40 pages and the decisions below. Nothing of a page is typed here: texts come from pages.json."""
import csv, json, re, sys
from pathlib import Path
import yaml
sys.dont_write_bytecode = True
P = Path(__file__).resolve().parents[3]
OUT = P / "fabric-100/ontology-design"
sys.path.insert(0, str(P / "databricks-100/ontology"))
import plain as plain_module
from plain import END, plain, words
from relations import FORMULAS, RELATIONS
PAGES = json.loads((P / "databricks-100/ontology/pages.json").read_text(encoding="utf-8"))
PAGE = {n: p for n, p in enumerate(PAGES, 1)}
TITLE = {p["title"]: n for n, p in PAGE.items()}

# ---------------------------------------------------------------- statements that live elsewhere than the rest of their page
MOVED = {
    (11, "`policy_year_number` is 1 for the first year, 2 for the first renewal and so on."): "Coverage Year.PolicyYearNumber",
    (11, "`number_of_coverage_years` shows how long a policy has lasted in all."): "Policy.NumberOfCoverageYears",
    (21, "The day it happened, was opened or was closed does not move a claim to another coverage year."): "is recorded against",
    (21, "For a count by one of those days there are separate numbers."): "is recorded against",
    (33, "A city can exist in two states, so give the state with it."): "Place.City",
    (33, "Street address and postal code are known for only a few policies."): "Place.StreetAddress",
    (39, "Age can be worked out from the birth date: name the day you count from."): "Person.BirthDate",
    (40, "An empty `closed_date` means that the claim is open."): "Claim.ClosedDate",
}
def cut(line):
    mark = re.match(r"(- |\d\. )?", line)[0]
    return mark, END.split(line[len(mark):]) if line[len(mark):] else []
def full(n):
    return f"{PAGE[n]['description']}\n\n{PAGE[n]['content']}"
def home_text(n):
    """The page without the statements that moved."""
    used, lines = set(), []
    for line in full(n).split("\n"):
        mark, parts = cut(line)
        kept = [s for s in parts if (n, s) not in MOVED]
        used |= {(n, s) for s in parts if (n, s) in MOVED}
        if parts and not kept:
            continue
        lines.append(mark + " ".join(kept))
    assert used == {k for k in MOVED if k[0] == n}, (n, used)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
def moved_to(place):
    return " ".join(s for (n, s), where in MOVED.items() if where == place)

# ---------------------------------------------------------------- the decisions
MONEY = "money, the source names no currency"
def P_(name, type_, column, new=None, page=None, unit=None):
    return dict(name=name, type=type_, column=column, new=new, page=page, unit=unit)
TYPES = [
 dict(name="Person", table="acme_things.person", key="PersonNumber", new="Somebody who bought a policy from us, sold one, or both. Policy holder and agent are roles that a person has in a policy.",
      one_is="one real person, however often they were entered", properties=[
   P_("PersonNumber", "integer", "person_number", page=4),
   P_("FullName", "string", "full_name", "First and last name."),
   P_("FirstName", "string", "first_name", "Given name."),
   P_("LastName", "string", "last_name", "Family name."),
   P_("BirthDate", "datetime", "birth_date", "The day the person was born. Empty when it is not known.")]),
 dict(name="Policy", table="acme_things.policy", key="PolicyNumber", page=8, one_is="one contract with its own number, all its renewals included", properties=[
   P_("PolicyNumber", "string", "policy_number", "The number on the contract. It stays the same when the policy is renewed."),
   P_("PolicyStartDate", "datetime", "policy_start_date", "First day of the first coverage year of the policy."),
   P_("PolicyEndDate", "datetime", "policy_end_date", "Last day of the last coverage year of the policy, renewals included. This day is still covered."),
   P_("NumberOfCoverageYears", "integer", "number_of_coverage_years", "How many coverage years the policy has in its whole life. 1 means never renewed.")]),
 dict(name="Coverage Year", table="acme_things.coverage_year", key="CoverageYearNumber", page=12, one_is="one year of cover within one policy", properties=[
   P_("CoverageYearNumber", "integer", "coverage_year_number", "A number that only tells one coverage year from another."),
   P_("StartYear", "integer", "start_year", "The calendar year the coverage year starts in, and the year it is named after."),
   P_("CoverageStartDate", "datetime", "coverage_start_date", "First day of the coverage year. This day is covered."),
   P_("CoverageEndDate", "datetime", "coverage_end_date", "Last day of the coverage year. This day is still covered. It often falls in the next calendar year."),
   P_("PolicyYearNumber", "integer", "policy_year_number", "Which year of its policy this is. It is not a calendar year."),
   P_("Premium", "double", "premium", page=17, unit=MONEY),
   P_("CoverLimit", "double", "cover_limit", page=20, unit=MONEY)]),
 dict(name="Place", table="acme_star.dim_location", key="PlaceNumber", page=33, one_is="one city, or one street address in a city", properties=[
   P_("PlaceNumber", "integer", "location_key", "A number that only tells one place from another. A city can have several: the city as a whole and single addresses in it."),
   P_("City", "string", "city", "Name of the city."),
   P_("State", "string", "state", "Full name of the US state, for example Texas."),
   P_("StateCode", "string", "state_code", "Two letter code of the same state, for example TX."),
   P_("StreetAddress", "string", "street_address", "Street and house number. Empty when only the city is known."),
   P_("PostalCode", "string", "postal_code", "Postal code of the street address, as text. Empty when there is no street address.")]),
 dict(name="Claim", table="acme_things.claim", key="ClaimNumber", page=21, one_is="one request for us to pay, with its own number", properties=[
   P_("ClaimNumber", "string", "claim_number", "The number of the claim that people use."),
   P_("EventDate", "datetime", "event_date", "The day it happened."),
   P_("ReportedDate", "datetime", "reported_date", "The day the claim was reported to us. It was never recorded and is empty for every claim. The day a claim was opened is not the day it was reported."),
   P_("OpenedDate", "datetime", "opened_date", "The day the claim was opened. This is on or after the day it happened."),
   P_("ClosedDate", "datetime", "closed_date", "The day the claim was closed."),
   P_("ClaimStatus", "string", "claim_status", page=22),
   P_("DaysToClose", "integer", "days_to_close", page=23, unit="days"),
   P_("OutsideCoverageDates", "boolean", "outside_coverage_dates", page=34)]),
 dict(name="Catastrophe", table="acme_star.dim_catastrophe", key="CatastropheKind", page=31, one_is="one kind of disaster, not a single storm or fire", properties=[
   P_("CatastropheKind", "string", "catastrophe", "Hurricane, Tornado, Flood, Fire or No catastrophe. No catastrophe means that the claim is not linked to one.")]),
]
for name, what, rest, grain in (
        ("Loss Payment", "paid", "for the damage of one claim. Not the cost of handling it", "one amount that was paid"),
        ("Loss Reserve", "set aside", "for the damage of one claim. We expect to pay it and have not paid it", "one amount that is set aside"),
        ("Expense Payment", "paid", "for the handling of one claim. Not for the damage itself", "one amount that was paid"),
        ("Expense Reserve", "set aside", "for the handling of one claim. We expect to pay it and have not paid it", "one amount that is set aside")):
    snake = name.lower().replace(" ", "_")
    paid = what == "paid"
    TYPES.append(dict(name=name, table=f"acme_things.{snake}", key=name.replace(" ", "") + "Number", new=f"Money {what} {rest}.", one_is=grain, properties=[
        P_(name.replace(" ", "") + "Number", "integer", f"{snake}_number", "A number that only tells one amount from another."),
        P_("PaidAmount", "double", "paid_amount", "The amount of money that has gone out.", unit=MONEY) if paid else P_("ReservedAmount", "double", "reserved_amount", "The amount of money that is set aside.", unit=MONEY)]))
T = {t["name"]: t for t in TYPES}

RELS = [
 dict(name="belongs to policy", a="Coverage Year", b="Policy", back="has coverage year", join=("policy_number", "policy_number"), new="The policy that this year of cover is a part of.",
      how_many="Every coverage year belongs to one policy. A policy has one or more coverage years."),
 dict(name="has policy holder", a="Policy", b="Person", back="is policy holder of", join=("policy_holder_number", "person_number"), page=1, how_many="Every policy has one policy holder. A person can have bought none, one or several policies."),
 dict(name="was sold by agent", a="Policy", b="Person", back="is agent of", join=("agent_number", "person_number"), page=2, how_many="Every policy has one agent. A person can have sold none, one or several policies."),
 dict(name="insures property in", a="Policy", b="Place", back="has insured property of", join=("place_number", "location_key"), new="The place where the property insured by this policy stands.",
      how_many="Every policy has one place. A place can have none, one or several policies."),
 dict(name="is recorded against", a="Claim", b="Coverage Year", back="has claim", join=("coverage_year_number", "coverage_year_number"), new="The coverage year that the claim counts for.",
      how_many="Every claim is recorded against one coverage year. A coverage year can have none, one or several claims."),
 dict(name="is linked to catastrophe", a="Claim", b="Catastrophe", back="is behind claim", join=("catastrophe", "catastrophe"), new="The kind of disaster behind the claim.",
      how_many="A claim has one kind at most. Without one it is No catastrophe. A kind can be behind many claims."),
 dict(name="pays for damage of", a="Loss Payment", b="Claim", back="has loss payment", join=("claim_number", "claim_number"), new="The claim whose damage this money was paid for.", how_many="Every loss payment belongs to one claim. A claim can have none, one or several."),
 dict(name="is set aside for damage of", a="Loss Reserve", b="Claim", back="has loss reserve", join=("claim_number", "claim_number"), new="The claim whose damage this money is set aside for.", how_many="Every loss reserve belongs to one claim. A claim has one."),
 dict(name="pays for handling of", a="Expense Payment", b="Claim", back="has expense payment", join=("claim_number", "claim_number"), new="The claim whose handling this money was paid for.", how_many="Every expense payment belongs to one claim. A claim can have none or one."),
 dict(name="is set aside for handling of", a="Expense Reserve", b="Claim", back="has expense reserve", join=("claim_number", "claim_number"), new="The claim whose handling this money is set aside for.", how_many="Every expense reserve belongs to one claim. A claim has one."),
]
FOUR = {"Loss Payment": ["PaidAmount"], "Loss Reserve": ["ReservedAmount"], "Expense Payment": ["PaidAmount"], "Expense Reserve": ["ReservedAmount"]}
BOTH = ["has policy holder", "was sold by agent"]
DAYS = ["EventDate", "OpenedDate", "ClosedDate"]
COVER = ["CoverageStartDate", "CoverageEndDate"]
RULES = {
 3: ("Person with two roles", {"Person": ["PersonNumber"]}, BOTH),
 5: ("Finding a person by name", {"Person": ["FullName", "FirstName", "LastName", "BirthDate", "PersonNumber"]}, []),
 6: ("Own policy", {"Policy": [], "Person": ["PersonNumber"]}, BOTH),
 7: ("Who sold to whom", {"Person": [], "Policy": []}, BOTH),
 9: ("Active policy", {"Policy": [], "Coverage Year": COVER}, ["belongs to policy"]),
 10: ("New business", {"Policy": ["PolicyStartDate"], "Coverage Year": ["StartYear", "PolicyYearNumber", "Premium"]}, []),
 11: ("Renewal retention and lapse", {"Policy": ["PolicyEndDate", "NumberOfCoverageYears"], "Coverage Year": ["PolicyYearNumber"]}, ["belongs to policy"]),
 13: ("Which year is meant", {"Coverage Year": ["StartYear"], "Claim": DAYS}, ["is recorded against"]),
 14: ("Last year this year lately", {"Coverage Year": COVER, "Claim": DAYS}, []),
 15: ("Where our data begins and ends", {"Policy": [], "Coverage Year": COVER, "Claim": DAYS}, []),
 16: ("The year 2024 is not final", {"Coverage Year": ["StartYear"], "Claim": [], **{t: [] for t in FOUR}}, []),
 18: ("Average premium", {"Coverage Year": ["Premium"], "Policy": []}, []),
 19: ("Size big and small", {"Policy": [], "Coverage Year": ["Premium"], "Person": [], "Claim": [], "Place": []}, []),
 24: ("Total loss", {"Claim": [], **FOUR}, [r["name"] for r in RELS[6:]]),
 25: ("Paid out", {k: v for k, v in FOUR.items() if "Payment" in k}, []),
 26: ("Reserves", {**{k: v for k, v in FOUR.items() if "Reserve" in k}, "Claim": ["ClaimStatus"]}, []),
 27: ("Claim expenses", {k: v for k, v in FOUR.items() if "Expense" in k}, []),
 28: ("Severity and frequency", {"Claim": [], "Coverage Year": [], **{t: [] for t in FOUR}}, ["is recorded against"]),
 29: ("Loss ratio", {"Coverage Year": ["Premium"], **FOUR, "Catastrophe": []}, []),
 30: ("Policies without claims", {"Policy": [], "Claim": []}, ["is recorded against"]),
 32: ("Storm and weather", {"Catastrophe": ["CatastropheKind"], "Claim": ["EventDate"]}, ["is linked to catastrophe"]),
 35: ("Claims to check", {"Claim": ["OutsideCoverageDates", *DAYS], "Policy": []}, ["is recorded against"]),
 36: ("Best and worst", {"Person": [], "Coverage Year": ["Premium"], "Place": []}, ["was sold by agent"]),
 37: ("Profit and running costs", {"Coverage Year": ["Premium"], "Person": []}, []),
 38: ("What we do not know about a claim", {"Claim": ["ReportedDate", *DAYS], "Loss Payment": [], "Expense Payment": []}, []),
 39: ("What we do not know about people and policies", {"Person": [], "Policy": [], "Place": []}, []),
 40: ("Zero none and not known", {"Policy": [], "Claim": ["ClosedDate"], "Catastrophe": []}, []),
}
SQL = {
 "person": """SELECT person_number, full_name, first_name, last_name, birth_date FROM acme_star.dim_policy_holder
UNION
SELECT person_number, full_name, first_name, last_name, birth_date FROM acme_star.dim_agent""",
 "policy": """SELECT policy.policy_number, policy.policy_start_date, policy.policy_end_date, policy.number_of_coverage_years,
       link.policy_holder_key AS policy_holder_number, link.agent_key AS agent_number, link.location_key AS place_number
FROM acme_star.dim_policy AS policy
JOIN (SELECT DISTINCT policy_key, policy_holder_key, agent_key, location_key FROM acme_star.fact_coverage_year) AS link
  ON link.policy_key = policy.policy_key""",
 "coverage_year": """SELECT cover.coverage_year_key AS coverage_year_number, policy.policy_number, YEAR(cover.coverage_start_date) AS start_year,
       cover.coverage_start_date, cover.coverage_end_date, cover.policy_year_number,
       CAST(cover.premium AS DOUBLE) AS premium, CAST(cover.coverage_limit AS DOUBLE) AS cover_limit
FROM acme_star.fact_coverage_year AS cover
JOIN acme_star.dim_policy AS policy ON policy.policy_key = cover.policy_key""",
 "claim": """SELECT claim.claim_number, cover.coverage_year_key AS coverage_year_number, kind.catastrophe, claim.event_date, claim.reported_date,
       claim.opened_date, claim.closed_date, claim.claim_status, claim.days_to_close,
       claim.is_outside_coverage_dates AS outside_coverage_dates
FROM acme_star.fact_claim AS claim
JOIN acme_star.fact_coverage_year AS cover
  ON cover.policy_key = claim.policy_key AND cover.coverage_start_date = claim.coverage_start_date
JOIN acme_star.dim_catastrophe AS kind ON kind.catastrophe_key = claim.catastrophe_key""",
}
for name in FOUR:
    snake = name.lower().replace(" ", "_")
    SQL[snake] = f"""SELECT money.claim_amount_key AS {snake}_number, claim.claim_number, CAST(money.amount AS DOUBLE) AS {'paid' if 'Payment' in name else 'reserved'}_amount
FROM acme_star.fact_claim_amount AS money
JOIN acme_star.fact_claim AS claim ON claim.claim_key = money.claim_key
JOIN acme_star.dim_amount_type AS kind ON kind.amount_type_key = money.amount_type_key
WHERE kind.amount_type = '{name.capitalize()}'"""

# ---------------------------------------------------------------- the model as plain data
def element(name, page=None, new=None, place=None, **more):
    out = {"name": name}
    if page and PAGE[page]["title"].lower() != name.lower():
        out["title"] = PAGE[page]["title"]
    for k in ("table", "from", "to", "join", "key", "type", "column"):
        if more.get(k) is not None:
            out[k] = more[k]
    if page:
        out["synonyms"] = list(PAGE[page]["synonyms"])
    if new:
        out["new"] = new
    text = home_text(page) if page else moved_to(place or name)
    if text:
        out["text"] = text
    for k in ("one_is", "how_many", "reads_back", "unit"):
        if more.get(k):
            out[k] = more[k]
    if page and PAGE[page]["title"] in FORMULAS:
        out["worked_out"] = FORMULAS[PAGE[page]["title"]]
    if "links" in more:
        out["links"] = more["links"]
    if "relationships" in more and more["relationships"]:
        out["link_relationships"] = more["relationships"]
    if "properties" in more:
        out["properties"] = more["properties"]
    return out
def model():
    types = [element(t["name"], t.get("page"), t.get("new"), table=t["table"], key=t["key"], one_is=t["one_is"],
                     properties=[element(p["name"], p["page"], p["new"], f"{t['name']}.{p['name']}", type=p["type"], column=p["column"], unit=p["unit"]) for p in t["properties"]]) for t in TYPES]
    rels = [element(r["name"], r.get("page"), r.get("new"), **{"from": r["a"], "to": r["b"]}, join=f"{T[r['a']]['table'].split('.')[1]}.{r['join'][0]} = {T[r['b']]['table'].split('.')[1]}.{r['join'][1]}",
                    how_many=r["how_many"], reads_back=r["back"]) for r in RELS]
    rules = [element(name, n, links={k: v for k, v in links.items()}, relationships=near) for n, (name, links, near) in RULES.items()]
    return {"ontology": {"name": "acme_insurance_ontology", "description": "What the words, the rules and the gaps of ACME, a made-up property insurer, mean, and where its data is."},
            "helper_tables": [{"name": f"acme_things.{k}", "sql": v} for k, v in SQL.items()], "types": types, "relationships": rels, "rules": rules}
