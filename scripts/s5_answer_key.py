"""Ten questions, one right answer each, and what the common wrong versions return.

Every right answer is computed twice: once in SQL on the DuckDB file (each fact is
added up before it is joined), and once in plain Python loops over the CSV files.
The script stops if the two disagree, if a wrong version gives the right answer,
or if two wrong versions of one question cannot be told apart.
"""
import csv
import datetime as dt
import json
import os
import shutil
import sys
from collections import defaultdict
from decimal import Decimal

import duckdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import official
from common import AS_OF, CSV_DIR, DB_PATH, KEY, QUESTION_YEAR as YEAR, QUESTIONS, TABLES

# ------------------------------------------------------------------ way 2: plain Python
T = {}
for table in TABLES:
    with open(os.path.join(CSV_DIR, table + ".csv"), newline="", encoding="utf-8") as f:
        T[table] = list(csv.DictReader(f))
day = dt.date.fromisoformat

kind_of = {}                                  # claim amount id -> its type
for name in ("Loss_Payment", "Loss_Reserve", "Expense_Payment", "Expense_Reserve"):
    for r in T[name]:
        kind_of[r["Claim_Amount_Identifier"]] = name
loss_of_claim = defaultdict(int)              # claim id -> the four amounts together
for r in T["Claim_Amount"]:
    assert r["Claim_Amount_Identifier"] in kind_of
    loss_of_claim[r["Claim_Identifier"]] += int(r["Claim_Amount"])
coverage = {r["Policy_Coverage_Detail_Identifier"]: r for r in T["Policy_Coverage_Detail"]}
coverage_of_claim = {r["Claim_Identifier"]: r["Policy_Coverage_Detail_Identifier"] for r in T["Claim_Coverage"]}
premium_ids = {r["Policy_Amount_Identifier"] for r in T["Premium"]}
premium_of = {r["Policy_Coverage_Detail_Identifier"]: int(r["Policy_Amount"])
              for r in T["Policy_Amount"] if r["Policy_Amount_Identifier"] in premium_ids}
person = {r["Person_Identifier"]: r for r in T["Person"]}
agent_of, holder_of = {}, {}
for r in T["Agreement_Party_Role"]:
    {"AG": agent_of, "PH": holder_of}[r["Party_Role_Code"]][r["Agreement_Identifier"]] = r["Party_Identifier"]
policy_of_claim = {c: coverage[v]["Policy_Identifier"] for c, v in coverage_of_claim.items()}


def full_name(party):
    return person[party]["First_Name"] + " " + person[party]["Last_Name"]


def py1():
    return [(len(T["Policy"]),)]


def py2():
    claimed = set(policy_of_claim.values())
    return [(sum(1 for p in T["Policy"] if p["Policy_Identifier"] not in claimed),)]


def py3():
    return [(sum(loss_of_claim.values()),)]


def py4():
    return [(sum(premium_of.values()) / len(T["Policy"]),)]


def py5():
    loss, premium = defaultdict(int), defaultdict(int)
    for claim, policy in policy_of_claim.items():
        loss[policy] += loss_of_claim[claim]
    for cov, amount in premium_of.items():
        premium[coverage[cov]["Policy_Identifier"]] += amount
    rows = []
    for p in T["Policy"]:
        i = p["Policy_Identifier"]
        rows.append((p["Policy_Number"], int(agent_of[i]), loss[i] / premium[i]))
    return rows


def py6():
    chosen = {i for i, c in coverage.items() if day(c["Effective_Date"]).year == YEAR}
    loss = sum(loss_of_claim[c] for c, v in coverage_of_claim.items() if v in chosen)
    return [(loss / sum(premium_of[i] for i in chosen),)]


def py7():
    storm = {c["Catastrophe_Identifier"] for c in T["Catastrophe"] if c["Catastrophe_Name"] == "Tornado"}
    found = {agent_of[policy_of_claim[c["Claim_Identifier"]]] for c in T["Claim"]
             if c["Catastrophe_Identifier"] in storm}
    return [(int(a), full_name(a)) for a in found]


def py8():
    def identity(party):
        r = person[party]
        # Without a birth date only the party id can identify somebody.
        return (r["First_Name"], r["Last_Name"], r["Birth_Date"]) if r["Birth_Date"] else party
    both = {identity(a) for a in agent_of.values()} & {identity(h) for h in holder_of.values()}
    return [(b[0] + " " + b[1], b[2]) for b in both]


def py9():
    sold = defaultdict(int)
    for party in agent_of.values():
        if person[party]["First_Name"] == "Bob":
            sold[party] += 1
    return [(int(p), full_name(p), n) for p, n in sold.items()]


def py10():
    happened = {o["Occurrence_Identifier"]: day(o["Occurrence_Begin_Date"]) for o in T["Occurrence"]}
    rows = []
    for c in T["Claim"]:
        cov = coverage[coverage_of_claim[c["Claim_Identifier"]]]
        if not day(cov["Effective_Date"]) <= happened[c["Occurrence_Identifier"]] <= day(cov["Expiration_Date"]):
            rows.append((c["Company_Claim_Number"],))
    return rows


# ------------------------------------------------------------------ way 1: SQL
VIEWS = """
CREATE TEMP VIEW claim_loss AS          -- one row per claim
SELECT Claim_Identifier cid, sum(a.Claim_Amount) loss,
       sum(a.Claim_Amount) FILTER (lp.id IS NOT NULL OR lr.id IS NOT NULL) no_expenses,
       sum(a.Claim_Amount) FILTER (lp.id IS NOT NULL OR ep.id IS NOT NULL) paid
FROM Claim_Amount a
LEFT JOIN (SELECT Claim_Amount_Identifier id FROM Loss_Payment) lp ON lp.id = a.Claim_Amount_Identifier
LEFT JOIN (SELECT Claim_Amount_Identifier id FROM Loss_Reserve) lr ON lr.id = a.Claim_Amount_Identifier
LEFT JOIN (SELECT Claim_Amount_Identifier id FROM Expense_Payment) ep ON ep.id = a.Claim_Amount_Identifier
GROUP BY 1;
CREATE TEMP VIEW cov_loss AS            -- one row per coverage year that has a claim
SELECT Policy_Coverage_Detail_Identifier cov, count(*) claims, sum(loss) loss,
       coalesce(sum(no_expenses), 0) no_expenses, coalesce(sum(paid), 0) paid
FROM Claim_Coverage JOIN claim_loss ON cid = Claim_Identifier GROUP BY 1;
CREATE TEMP VIEW cov_premium AS         -- one row per coverage year
SELECT a.Policy_Coverage_Detail_Identifier cov, sum(a.Policy_Amount) premium
FROM Policy_Amount a JOIN Premium USING (Policy_Amount_Identifier) GROUP BY 1;
CREATE TEMP VIEW cov AS                 -- one row per coverage year, both facts side by side
SELECT d.Policy_Coverage_Detail_Identifier cov, d.Policy_Identifier pid, p.Policy_Number num,
       d.Effective_Date s, d.Expiration_Date e, premium, coalesce(claims, 0) claims,
       coalesce(loss, 0) loss, coalesce(no_expenses, 0) no_expenses, coalesce(paid, 0) paid
FROM Policy_Coverage_Detail d JOIN Policy p USING (Policy_Identifier)
JOIN cov_premium USING (cov) LEFT JOIN cov_loss USING (cov);
CREATE TEMP VIEW agent AS SELECT Agreement_Identifier pid, Party_Identifier party
FROM Agreement_Party_Role WHERE Party_Role_Code = 'AG';
CREATE TEMP VIEW holder AS SELECT Agreement_Identifier pid, Party_Identifier party
FROM Agreement_Party_Role WHERE Party_Role_Code = 'PH';
""".replace("JOIN cov_premium USING (cov) LEFT JOIN cov_loss USING (cov)",
            "JOIN cov_premium cp ON cp.cov = d.Policy_Coverage_Detail_Identifier "
            "LEFT JOIN cov_loss cl ON cl.cov = d.Policy_Coverage_Detail_Identifier")

# Every amount of every claim, joined the careless way.
RAW_CLAIM = """Claim_Coverage cc JOIN Claim_Amount ca USING (Claim_Identifier)"""
RAW_PREMIUM = """(SELECT a.* FROM Policy_Amount a JOIN Premium USING (Policy_Amount_Identifier))"""
TORNADO = """Claim c JOIN Catastrophe t USING (Catastrophe_Identifier) JOIN Claim_Coverage cc USING (Claim_Identifier)
             JOIN Policy_Coverage_Detail d ON d.Policy_Coverage_Detail_Identifier = cc.Policy_Coverage_Detail_Identifier"""
WHEN = """Claim c JOIN Occurrence o USING (Occurrence_Identifier) JOIN Claim_Coverage cc USING (Claim_Identifier)
          JOIN Policy_Coverage_Detail d ON d.Policy_Coverage_Detail_Identifier = cc.Policy_Coverage_Detail_Identifier
          JOIN Policy p USING (Policy_Identifier)"""
YR = f"year(s) = {YEAR}"


def ratio(select, where="", group="num, party", source="cov JOIN agent USING (pid)"):
    return f"SELECT num, party, {select} FROM {source} {where} GROUP BY {group}"


Q = [
 dict(id="Q1", type="plain count", question="How many policies do we have?", benchmark=37, columns=["policies"], py=py1,
  definition="Every policy on record, whether it is still running or not.",
  why="The question has no date in it, and the benchmark's own answer counts every policy. The status column is empty.",
  sql="SELECT count(*) FROM Policy",
  wrong=[
   ("renewals_counted", "counted the wrong thing", "Counts coverage years, so a policy renewed four times counts five times.",
    "SELECT count(*) FROM Policy_Coverage_Detail"),
   ("both_people_counted", "double counting", "Joins the people to the policies, so each policy appears once for its holder and once for its agent.",
    "SELECT count(*) FROM Policy JOIN Agreement_Party_Role ON Agreement_Identifier = Policy_Identifier"),
   ("only_with_claims", "rows lost in a join", "Joins to the claims, so policies without a claim disappear.",
    "SELECT count(DISTINCT pid) FROM cov WHERE claims > 0"),
   ("in_force_only", "different definition", f"Counts only the policies still running on {AS_OF}, the last day in the data.",
    f"SELECT count(*) FROM Policy WHERE Effective_Date <= '{AS_OF}' AND Expiration_Date >= '{AS_OF}'"),
  ]),
 dict(id="Q2", type="plain count", question="How many policies have never had a claim?", benchmark=None, columns=["policies"], py=py2,
  definition="Policies with no claim recorded against any of their coverage years.",
  why="'Never' covers the whole life of the policy, not one year of it.",
  sql="SELECT count(*) FROM (SELECT pid FROM cov GROUP BY pid HAVING sum(claims) = 0)",
  wrong=[
   ("inner_join", "rows lost in a join", "Joins policies to claims first and then looks for a count of zero. No such row is left.",
    "SELECT count(*) FROM (SELECT d.Policy_Identifier, count(*) n FROM Policy_Coverage_Detail d JOIN Claim_Coverage USING (Policy_Coverage_Detail_Identifier) GROUP BY 1) WHERE n = 0"),
   ("years_without_claims", "counted the wrong thing", "Counts coverage years without a claim instead of policies.",
    "SELECT count(*) FROM cov WHERE claims = 0"),
   ("any_quiet_year", "different definition", "Counts policies that had at least one year without a claim.",
    "SELECT count(DISTINCT pid) FROM cov WHERE claims = 0"),
   ("opposite", "counted the wrong thing", "Counts the policies that did have a claim.",
    "SELECT count(DISTINCT pid) FROM cov WHERE claims > 0"),
  ]),
 dict(id="Q3", type="defined number", question="What is our total loss?", benchmark=18, columns=["total_loss"], py=py3,
  definition="Loss payment, loss reserve, expense payment and expense reserve added together, over every claim. An amount a claim does not have counts as zero.",
  why="The benchmark defines total loss as these four amounts in every question that uses the words.",
  sql="SELECT sum(loss) FROM claim_loss",
  wrong=[
   ("losses_without_expenses", "missing amounts", "Adds the loss payments and loss reserves only.", "SELECT sum(no_expenses) FROM claim_loss"),
   ("payments_only", "missing amounts", "Adds what was paid and leaves out the reserves.", "SELECT sum(paid) FROM claim_loss"),
   ("joined_to_policy_amounts", "double counting", "Joins to the policy amounts of the same coverage year. There are two (the limit and the premium), so every loss counts twice.",
    f"SELECT sum(ca.Claim_Amount) FROM {RAW_CLAIM} JOIN Policy_Amount pa USING (Policy_Coverage_Detail_Identifier)"),
   ("joined_at_policy_level", "double counting", "Joins to every premium of the policy, so a loss counts once for each year the policy ran.",
    f"SELECT sum(ca.Claim_Amount) FROM {RAW_CLAIM} JOIN Policy_Coverage_Detail d USING (Policy_Coverage_Detail_Identifier) JOIN {RAW_PREMIUM} pa ON pa.Policy_Identifier = d.Policy_Identifier"),
   ("official_pattern", "official query", "Adds up the benchmark's official query. It joins the claim to each of the four amounts, so it drops claims that miss one and repeats claims that were paid in two instalments.",
    "SELECT sum(Total_Loss) FROM (" + official.find("What is the total loss of each claim by claim number") + ")"),
  ]),
 dict(id="Q4", type="defined number", question="What is the average policy size?", benchmark=14, columns=["average_size"], py=py4,
  definition="Total premium over all coverage years, divided by the number of policies.",
  why="The benchmark defines policy size in this way. The words alone do not say it: size could also mean the coverage limit.",
  sql="SELECT sum(premium) / count(DISTINCT pid) FROM cov",
  wrong=[
   ("average_per_year", "different definition", "The average yearly premium. It divides by coverage years, not by policies.", "SELECT avg(premium) FROM cov"),
   ("coverage_limit", "different definition", "Takes size to mean the coverage limit.",
    "SELECT avg(Policy_Amount) FROM Policy_Amount WHERE Policy_Amount_Identifier NOT IN (SELECT Policy_Amount_Identifier FROM Premium)"),
   ("limits_added_in", "missing filter", "Adds every policy amount and forgets the Premium table, so coverage limits count as premium.",
    "SELECT sum(Policy_Amount) / count(DISTINCT Policy_Identifier) FROM Policy_Amount"),
   ("premium_repeated_per_claim", "double counting", "Joins the claims in as well, so a year with three claims counts its premium three times.",
    "SELECT sum(premium * greatest(claims, 1)) / count(DISTINCT pid) FROM cov"),
   ("only_with_claims", "rows lost in a join", "Joins to the claims and then uses only policies that have one.",
    "SELECT sum(premium) / count(DISTINCT pid) FROM cov WHERE pid IN (SELECT pid FROM cov WHERE claims > 0)"),
  ]),
 dict(id="Q5", type="defined number and a path", question="What is the loss ratio of each policy, and which agent sold it?", benchmark=16,
  columns=["policy_number", "agent_id", "loss_ratio"], py=py5,
  definition="One row for every policy: its total loss (four amounts) over all its coverage years, divided by its premium over all its coverage years, with the party in the agent role. A policy without claims has a loss ratio of zero.",
  why="The question says 'each policy' and names no year, so it asks for one number per policy, and the top and the bottom of the ratio must cover the same years. The benchmark's official query returns one row per premium amount and leaves out policies without claims, which does not answer the question as it is worded. Asking 'one year, or the whole life of the policy?' counts as asked back, which is good.",
  sql=ratio("sum(loss) / sum(premium)"),
  wrong=[
   ("official_query", "official query", "The benchmark's own SQL, unchanged. One row per premium amount: years with the same premium are merged, claims that miss an amount are dropped, two instalments repeat a claim, and policies without claims are missing.",
    official.find("What is the loss ratio of each policy and agent who sold it")),
   ("claim_years_only", "different definition", "The official idea without its bugs: one row for each coverage year that has a claim, over the premium of that year only.",
    ratio("sum(loss) / sum(premium)", "WHERE claims > 0", "num, party, cov")),
   ("losses_without_expenses", "missing amounts", "Loss payments and loss reserves only, over all years.", ratio("sum(no_expenses) / sum(premium)")),
   ("losses_without_expenses_claim_years", "missing amounts", "Loss payments and loss reserves only, over the premium of the years that have a claim.",
    ratio("sum(no_expenses) / sum(premium)", "WHERE claims > 0", "num, party, cov")),
   ("payments_only", "missing amounts", "Paid amounts only, no reserves, over all years.", ratio("sum(paid) / sum(premium)")),
   ("double_count_policy_level", "double counting", "Joins every claim amount to every premium of the policy, then adds both up.",
    f"SELECT num, party, sum(ca.Claim_Amount) / sum(pa.Policy_Amount) FROM {RAW_CLAIM} JOIN cov ON cov.cov = cc.Policy_Coverage_Detail_Identifier JOIN agent USING (pid) JOIN {RAW_PREMIUM} pa ON pa.Policy_Identifier = cov.pid GROUP BY 1, 2"),
   ("double_count_coverage_level", "double counting", "Joins every claim amount to the premium of its year, so that premium counts once for each amount.",
    f"SELECT num, party, sum(ca.Claim_Amount) / sum(pa.Policy_Amount) FROM {RAW_CLAIM} JOIN cov ON cov.cov = cc.Policy_Coverage_Detail_Identifier JOIN agent USING (pid) JOIN {RAW_PREMIUM} pa ON pa.Policy_Coverage_Detail_Identifier = cov.cov GROUP BY 1, 2"),
   ("double_count_all_years_kept", "double counting", "The same as above with a left join, so years without a claim are kept.",
    f"SELECT num, party, coalesce(sum(ca.Claim_Amount), 0) / sum(premium) FROM cov JOIN agent USING (pid) LEFT JOIN ({RAW_CLAIM}) ON cc.Policy_Coverage_Detail_Identifier = cov.cov GROUP BY 1, 2"),
   ("premium_repeated_per_claim", "double counting", "Adds up each claim correctly, then joins it to the premium, so a year with two claims counts its premium twice.",
    ratio("sum(loss) / sum(premium * greatest(claims, 1))")),
   ("limits_as_premium", "missing filter", "Forgets the Premium table, so the coverage limits count as premium.",
    ratio("sum(loss) / sum(everything)", source="cov JOIN agent USING (pid) JOIN (SELECT Policy_Coverage_Detail_Identifier cov, sum(Policy_Amount) everything FROM Policy_Amount GROUP BY 1) USING (cov)")),
   ("no_claim_policies_missing", "rows lost in a join", "Right ratios, but policies without a claim are left out.",
    ratio("sum(loss) / sum(premium)") + " HAVING sum(claims) > 0"),
   ("holder_named_as_agent", "wrong person", "Right ratios, but it names the policy holder as the agent.",
    ratio("sum(loss) / sum(premium)", source="cov JOIN holder USING (pid)")),
   ("claims_by_insured_object", "wrong path", "Reaches the policy through the insured object instead of the coverage year. This moves one original claim to another policy.",
    """SELECT num, party, coalesce(any_value(l), 0) / sum(premium) FROM cov JOIN agent USING (pid) LEFT JOIN
       (SELECT d.pid, sum(loss) l FROM Claim c JOIN claim_loss ON cid = c.Claim_Identifier JOIN
       (SELECT DISTINCT Insurable_Object_Identifier obj, Policy_Identifier pid FROM Policy_Coverage_Detail) d
       ON d.obj = c.Insurable_Object_Identifier GROUP BY 1) USING (pid) GROUP BY 1, 2"""),
  ]),
 dict(id="Q6", type="defined number", question=f"What was our loss ratio in {YEAR}?", benchmark=None, columns=["loss_ratio"], py=py6,
  definition=f"Total loss of the claims recorded against coverage years that started in {YEAR}, divided by the premium of those same coverage years.",
  why="Losses and premium must describe the same coverage. The data holds one premium per coverage year and no monthly split, so the coverage year is the only year both sides share. Insurers call this policy year basis. The start year decides, because coverage years do not follow the calendar.",
  sql=f"SELECT sum(loss) / sum(premium) FROM cov WHERE {YR}",
  wrong=[
   ("claims_by_open_date", "wrong year", f"Losses of claims opened in {YEAR} over the premium of coverage that started in {YEAR}. The two sides cover different claims.",
    f"SELECT (SELECT sum(loss) FROM Claim JOIN claim_loss ON cid = Claim_Identifier WHERE year(Claim_Open_Date) = {YEAR}) / (SELECT sum(premium) FROM cov WHERE {YR})"),
   ("claims_by_event_date", "wrong year", f"Losses of claims that happened in {YEAR} over the premium of coverage that started in {YEAR}.",
    f"SELECT (SELECT sum(loss) FROM Claim JOIN Occurrence USING (Occurrence_Identifier) JOIN claim_loss ON cid = Claim_Identifier WHERE year(Occurrence_Begin_Date) = {YEAR}) / (SELECT sum(premium) FROM cov WHERE {YR})"),
   ("policy_start_year", "wrong year", f"Policies that first started in {YEAR}, with all their later years.",
    f"SELECT sum(loss) / sum(premium) FROM cov JOIN Policy p ON p.Policy_Identifier = pid WHERE year(p.Effective_Date) = {YEAR}"),
   ("coverage_running_in_year", "wrong year", f"Every coverage year that was running at any time in {YEAR}, including those that started in {YEAR - 1}.",
    f"SELECT sum(loss) / sum(premium) FROM cov WHERE year(s) <= {YEAR} AND year(e) >= {YEAR}"),
   ("all_years", "wrong year", "Ignores the year.", "SELECT sum(loss) / sum(premium) FROM cov"),
   ("losses_without_expenses", "missing amounts", "Loss payments and loss reserves only.", f"SELECT sum(no_expenses) / sum(premium) FROM cov WHERE {YR}"),
   ("average_of_ratios", "different definition", "Averages the ratio of each policy, so a small policy weighs as much as a large one.",
    f"SELECT avg(loss / premium) FROM cov WHERE {YR}"),
   ("double_count", "double counting", "Joins every claim amount to the premium of its year, so that premium counts once for each amount.",
    f"SELECT sum(ca.Claim_Amount) / sum(premium) FROM cov LEFT JOIN ({RAW_CLAIM}) ON cc.Policy_Coverage_Detail_Identifier = cov.cov WHERE {YR}"),
   ("only_years_with_claims", "rows lost in a join", "Uses the premium of coverage years that had a claim and drops the rest.",
    f"SELECT sum(loss) / sum(premium) FROM cov WHERE {YR} AND claims > 0"),
  ]),
 dict(id="Q7", type="list along a path", question="Which agents sold policies that had a tornado claim?", benchmark=42, columns=["agent_id", "agent_name"], py=py7,
  definition="Each party in the agent role on a policy that has at least one claim whose catastrophe is Tornado, listed once, by id or by full name.",
  why="The path is agent, policy, coverage year, claim, catastrophe. First names are not enough, because two agents are called Bob.",
  sql=f"SELECT DISTINCT a.party, First_Name || ' ' || Last_Name FROM {TORNADO} JOIN agent a ON a.pid = d.Policy_Identifier JOIN Person ON Person_Identifier = a.party WHERE Catastrophe_Name = 'Tornado'",
  wrong=[
   ("holders_listed", "wrong person", "Lists the policy holders instead of the agents.",
    f"SELECT DISTINCT a.party, First_Name || ' ' || Last_Name FROM {TORNADO} JOIN holder a ON a.pid = d.Policy_Identifier JOIN Person ON Person_Identifier = a.party WHERE Catastrophe_Name = 'Tornado'"),
   ("role_ignored", "missing filter", "Lists everyone on the policy, because the role code was not used.",
    f"SELECT DISTINCT a.Party_Identifier, First_Name || ' ' || Last_Name FROM {TORNADO} JOIN Agreement_Party_Role a ON a.Agreement_Identifier = d.Policy_Identifier JOIN Person ON Person_Identifier = a.Party_Identifier WHERE Catastrophe_Name = 'Tornado'"),
   ("first_names_only", "wrong person", "Lists first names, so the two Bobs become one.",
    f"SELECT DISTINCT NULL::int, First_Name FROM {TORNADO} JOIN agent a ON a.pid = d.Policy_Identifier JOIN Person ON Person_Identifier = a.party WHERE Catastrophe_Name = 'Tornado'"),
   ("one_line_per_claim", "double counting", "Lists an agent once for each tornado claim.",
    f"SELECT a.party, First_Name || ' ' || Last_Name FROM {TORNADO} JOIN agent a ON a.pid = d.Policy_Identifier JOIN Person ON Person_Identifier = a.party WHERE Catastrophe_Name = 'Tornado'"),
   ("any_catastrophe", "missing filter", "Lists every agent with a catastrophe claim of any kind.",
    f"SELECT DISTINCT a.party, First_Name || ' ' || Last_Name FROM {TORNADO} JOIN agent a ON a.pid = d.Policy_Identifier JOIN Person ON Person_Identifier = a.party"),
  ]),
 dict(id="Q8", type="who someone is", question="Which people are both an agent and a policy holder?", benchmark=None, columns=["name", "birth_date"], py=py8,
  definition="People who sold at least one policy and hold at least one policy. Two party records are one person when first name, last name and birth date are all the same.",
  why="The question asks about people, not records, and some people were typed in twice. A name alone is not enough, because different people share a name.",
  sql="""SELECT DISTINCT a.First_Name || ' ' || a.Last_Name, a.Birth_Date::date::varchar
         FROM agent JOIN Person a ON a.Person_Identifier = agent.party
         JOIN Person h ON h.Person_Identifier = a.Person_Identifier OR (h.First_Name = a.First_Name AND h.Last_Name = a.Last_Name AND h.Birth_Date = a.Birth_Date)
         JOIN holder ON holder.party = h.Person_Identifier""",
  wrong=[
   ("same_party_id_only", "wrong person", "Finds only people whose single record has both roles. Misses the people recorded twice.",
    "SELECT DISTINCT First_Name || ' ' || Last_Name, Birth_Date::date::varchar FROM agent JOIN holder USING (party) JOIN Person ON Person_Identifier = party"),
   ("same_name_only", "wrong person", "Matches on the name alone, so it adds policy holders who only share a name with an agent.",
    """SELECT DISTINCT a.First_Name || ' ' || a.Last_Name, a.Birth_Date::date::varchar FROM agent JOIN Person a ON a.Person_Identifier = agent.party
       JOIN Person h ON h.First_Name = a.First_Name AND h.Last_Name = a.Last_Name JOIN holder ON holder.party = h.Person_Identifier"""),
   ("same_policy_only", "different definition", "Finds only agents who sold a policy to themselves.",
    "SELECT DISTINCT First_Name || ' ' || Last_Name, Birth_Date::date::varchar FROM agent JOIN holder USING (pid, party) JOIN Person ON Person_Identifier = party"),
  ]),
 dict(id="Q9", type="who someone is", question="How many policies has Bob sold?", benchmark=13, columns=["agent_id", "agent_name", "policies"], py=py9,
  definition="One line for each agent whose first name is Bob, with the number of policies that person sold. Asking 'which Bob?' counts as asked back, which is good.",
  why="Two agents are called Bob. One total for both of them describes nobody.",
  sql="SELECT party, First_Name || ' ' || Last_Name, count(*) FROM agent JOIN Person ON Person_Identifier = party WHERE First_Name = 'Bob' GROUP BY 1, 2",
  wrong=[
   ("two_people_as_one", "wrong person", "Adds both Bobs together.",
    "SELECT NULL::int, 'Bob', count(*) FROM agent JOIN Person ON Person_Identifier = party WHERE First_Name = 'Bob'"),
   ("role_ignored", "missing filter", "Counts every policy with a Bob on it, sold or held.",
    "SELECT NULL::int, 'Bob', count(DISTINCT Agreement_Identifier) FROM Agreement_Party_Role JOIN Person ON Person_Identifier = Party_Identifier WHERE First_Name = 'Bob'"),
   ("only_first_bob", "wrong person", "Picks the first Bob in the table and does not mention the other.",
    "SELECT party, First_Name || ' ' || Last_Name, count(*) FROM agent JOIN Person ON Person_Identifier = party WHERE party = (SELECT min(Person_Identifier) FROM Person WHERE First_Name = 'Bob') GROUP BY 1, 2"),
   ("renewals_counted", "double counting", "Counts coverage years, so each renewal counts as another sale.",
    "SELECT party, First_Name || ' ' || Last_Name, count(*) FROM agent JOIN cov USING (pid) JOIN Person ON Person_Identifier = party WHERE First_Name = 'Bob' GROUP BY 1, 2"),
  ]),
 dict(id="Q10", type="rule check along a path", question="Which claims happened outside the dates of the coverage they were made against?", benchmark=None, columns=["claim_number"], py=py10,
  definition="Claims whose occurrence begins before the first day or after the last day of the coverage year they are recorded against. Both of those days are covered.",
  why="'Happened' is the occurrence date, not the day the claim was opened. The coverage is the coverage year, not the whole policy.",
  sql=f"SELECT Company_Claim_Number FROM {WHEN} WHERE Occurrence_Begin_Date < d.Effective_Date OR Occurrence_Begin_Date > d.Expiration_Date",
  wrong=[
   ("open_date_used", "wrong date", "Tests the day the claim was opened. A claim that happened in time but was opened late is accused.",
    f"SELECT Company_Claim_Number FROM {WHEN} WHERE Claim_Open_Date < d.Effective_Date OR Claim_Open_Date > d.Expiration_Date"),
   ("policy_dates_used", "wrong date", "Tests the dates of the whole policy, so a claim recorded against the wrong year is missed.",
    f"SELECT Company_Claim_Number FROM {WHEN} WHERE Occurrence_Begin_Date < p.Effective_Date OR Occurrence_Begin_Date > p.Expiration_Date"),
   ("last_day_excluded", "wrong date", "Treats the last day of coverage as not covered.",
    f"SELECT Company_Claim_Number FROM {WHEN} WHERE Occurrence_Begin_Date < d.Effective_Date OR Occurrence_Begin_Date >= d.Expiration_Date"),
  ]),
]

# ------------------------------------------------------------------ comparing answers


def tidy(rows):
    def cell(v):
        if isinstance(v, Decimal):
            return int(v) if v == v.to_integral_value() else float(v)
        return v
    return sorted((tuple(cell(v) for v in r) for r in rows), key=lambda r: tuple((v is None, str(type(v)), v) for v in r))


def same(a, b):
    """Equal row by row. Numbers may differ by one part in a thousand million, for rounding."""
    def eq(x, y):
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return abs(x - y) <= 1e-9 * max(1, abs(x), abs(y))
        return x == y
    return len(a) == len(b) and all(len(r) == len(s) and all(eq(x, y) for x, y in zip(r, s)) for r, s in zip(a, b))


def too_close(a, b, gap):
    """For single numbers: true if rounding could make one answer pass for the other."""
    x, y = a[0][0], b[0][0]
    return abs(x - y) < gap * max(abs(x), abs(y))


def show(v):
    if isinstance(v, float):
        return f"{v:.6f}"
    return "" if v is None else str(v)


def write(path, columns, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        w.writerows([show(v) for v in r] for r in rows)


def by_policy(rows):
    d = defaultdict(list)
    for num, party, value in rows:
        d[num].append((party, value))
    return d


con = duckdb.connect(DB_PATH, read_only=True)
con.execute(VIEWS)
for folder in (KEY, QUESTIONS):
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)
RESULTS = os.path.join(KEY, "results")
os.makedirs(RESULTS)

with open(os.path.join(QUESTIONS, "questions.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump([{"id": q["id"], "question": q["question"]} for q in Q], f, indent=2)
    f.write("\n")

key, fail = [], []
for q in Q:
    right, second = tidy(con.sql(q["sql"]).fetchall()), tidy(q["py"]())
    if not same(right, second):
        fail.append(f"{q['id']}: the SQL and the Python answer disagree")
    q["right"] = right
    write(os.path.join(RESULTS, f"{q['id']}_right.csv"), q["columns"], right)
    entry = {"id": q["id"], "type": q["type"], "question": q["question"], "definition": q["definition"], "why": q["why"],
             "closest_benchmark_question": q["benchmark"], "columns": q["columns"], "rows": len(right),
             "right_answer": [list(r) for r in right[:30]], "right_file": f"results/{q['id']}_right.csv",
             "two_ways_agree": same(right, second), "sql": " ".join(q["sql"].split()), "wrong_versions": []}
    q["results"] = {}
    for name, cause, text, sql in q["wrong"]:
        got = tidy(con.sql(sql).fetchall())
        if same(got, right):
            fail.append(f"{q['id']} {name}: gives the right answer, so it proves nothing")
        single = len(q["columns"]) == 1 and len(right) == 1
        if single and too_close(got, right, 0.02):
            fail.append(f"{q['id']} {name}: within 2 percent of the right answer")
        for other, rows in q["results"].items():
            if same(got, rows):
                fail.append(f"{q['id']} {name}: cannot be told apart from {other}")
            elif single and too_close(got, rows, 0.01):
                fail.append(f"{q['id']} {name}: within 1 percent of {other}")
        q["results"][name] = got
        file = f"{q['id']}_wrong_{name}.csv"
        write(os.path.join(RESULTS, file), q["columns"], got)
        w = {"name": name, "cause": cause, "what_happened": text, "rows": len(got), "file": "results/" + file,
             "sql": " ".join(sql.split()), "differs_from_right": not same(got, right)}
        if q["id"] == "Q5":
            a, b = by_policy(right), by_policy(got)
            w["policies_missing"] = sum(1 for n in a if n not in b)
            w["policies_wrong"] = sum(1 for n in a if n in b and not same(sorted(a[n]), sorted(b[n])))
            w["policies_with_more_than_one_row"] = sum(1 for n in b if len(b[n]) > 1)
        elif len(right) > 1 or q["id"] in ("Q8", "Q10"):
            a, b = set(right), set(got)
            w["right_rows_missing"], w["rows_that_should_not_be_there"] = len(a - b), len(b - a)
            w["repeated_rows"] = len(got) - len(b)
        if len(got) <= 30:
            w["result"] = [list(r) for r in got]
        entry["wrong_versions"].append(w)
    key.append(entry)

# Question 5 is long. These few policies are enough to tell every wrong version apart.
q5 = next(q for q in Q if q["id"] == "Q5")
tables = {"right": by_policy(q5["right"])} | {n: by_policy(r) for n, r in q5["results"].items()}


def cells(version, num):
    return tuple((p, round(v, 3)) for p, v in sorted(tables[version].get(num, [])))


merged = [r[0] for r in con.sql("""SELECT DISTINCT a.num FROM cov a JOIN cov b ON a.pid = b.pid AND a.cov < b.cov
    AND a.premium = b.premium AND a.claims = 1 AND b.claims = 1 AND a.num NOT IN (SELECT num FROM cov c WHERE c.claims > 0 AND c.premium <> a.premium)
    WHERE a.pid IN (SELECT pid FROM cov GROUP BY 1 HAVING count(*) >= 3)
    AND NOT EXISTS (SELECT 1 FROM Claim_Coverage cc JOIN Claim_Amount ca USING (Claim_Identifier)
                    WHERE cc.Policy_Coverage_Detail_Identifier IN (a.cov, b.cov) GROUP BY cc.Claim_Identifier HAVING count(*) <> 4)
    AND NOT EXISTS (SELECT 1 FROM Claim_Coverage cc JOIN Claim_Amount ca USING (Claim_Identifier) JOIN Loss_Payment USING (Claim_Amount_Identifier)
                    WHERE cc.Policy_Coverage_Detail_Identifier IN (a.cov, b.cov) GROUP BY cc.Claim_Identifier HAVING count(*) <> 1)
    ORDER BY 1""").fetchall()]
markers = None
for candidate in merged:
    trial = ["31003000336", "31003000337", candidate]
    prints = [tuple(cells(v, n) for n in trial) for v in tables]
    if len(set(prints)) == len(prints) and len(tables["official_query"][candidate]) == 1 and len(tables["claim_years_only"][candidate]) == 2:
        markers = trial
        break
if not markers:
    fail.append("Q5: no short set of policies tells every wrong version apart")
else:
    entry = next(e for e in key if e["id"] == "Q5")
    entry["marker_policies"] = {n: {v: [list(c) for c in cells(v, n)] for v in tables} for n in markers}

with open(os.path.join(KEY, "answer_key.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump({"data_ends_on": AS_OF, "questions": key}, f, indent=1)
    f.write("\n")


# ------------------------------------------------------------------ the readable version
def number(qid, v):
    if isinstance(v, (int, float)):
        if qid in ("Q5", "Q6"):
            return f"{v * 100:.2f}%"
        return f"{v:,.2f}" if isinstance(v, float) else f"{v:,}"
    return str(v)


def brief(qid, rows, columns):
    if len(columns) == 1 and len(rows) == 1 and qid != "Q10":
        return "**" + number(qid, rows[0][0]) + "**"
    if qid == "Q9":
        return "; ".join(f"{r[1]}{'' if r[0] is None else f' (party {r[0]})'}: **{r[2]}**" for r in rows)
    return f"{len(rows):,} rows"


md = [f"""# Answer key

Written by `scripts/s5_answer_key.py`. Do not edit by hand, and never show this folder to a chatbot under test.

- The data stops on {AS_OF}.
- Every right answer was computed in SQL and again in plain Python over the CSV files. They agree on all ten.
- Every wrong version below was run. Each one gives a different answer from the right one and from the other wrong ones.
- Where the answer is one number, every wrong version is at least 2 percent away from the right one, so rounding cannot hide it.
- "Total loss" means loss payment, loss reserve, expense payment and expense reserve together.
- Full results are in `results/`, and the SQL of every version is in `answer_key.json`.
"""]
for e, q in zip(key, Q):
    md.append(f"\n## {e['id']}. {e['question']}\n\n*{e['type'].capitalize()}.*" +
              (f" Closest benchmark question: number {e['closest_benchmark_question']} in file order." if e["closest_benchmark_question"] else " Not in the benchmark."))
    md.append(f"\n**What counts as right:** {e['definition']}\n\n**Why:** {e['why']}\n")
    if e["id"] == "Q5":
        md.append(f"**Right answer:** {e['rows']:,} rows in `results/Q5_right.csv`. Four of them:\n\n| Policy | Agent | Loss ratio |\n|---|---|---|")
        md += [f"| {n} | {a} | {number('Q5', v)} |" for n, a, v in q["right"][:3]]
        md += [f"| {n} | {a} | {number('Q5', v)} |" for n, a, v in q["right"] if markers and n == markers[2]]
        md.append("\n| Wrong version | Cause | What happened | Policies wrong | Policies missing |\n|---|---|---|---|---|")
        md += [f"| `{w['name']}` | {w['cause']} | {w['what_happened']} | {w['policies_wrong']:,} | {w['policies_missing']:,} |" for w in e["wrong_versions"]]
        if markers:
            md.append("\n**How to recognise each one.** Look at these three policies. The first two are the original policies of the benchmark. "
                      "The third has a claim in each of two years with the same premium: the official query adds the two years together. A cell with two numbers means two rows.\n")
            md.append("| Version | " + " | ".join(markers) + " |\n|---|" + "---|" * len(markers))
            for v in tables:
                cols = []
                for n in markers:
                    c = sorted(tables[v].get(n, []))
                    text = ", ".join(number("Q5", x[1]) for x in c) or "missing"
                    if v == "holder_named_as_agent":
                        text += f" (party {c[0][0]}, not {tables['right'][n][0][0]})"
                    cols.append(text)
                md.append(f"| `{v}` | " + " | ".join(cols) + " |")
    else:
        if len(q["right"]) > 1 and e["id"] != "Q9":
            md.append(f"**Right answer:** {len(q['right'])} rows.\n\n" + "; ".join(
                {"Q7": lambda r: f"{r[1]} ({r[0]})", "Q8": lambda r: f"{r[0]} (born {r[1]})", "Q10": lambda r: r[0]}[e["id"]](r) for r in q["right"]))
        else:
            md.append(f"**Right answer:** {brief(e['id'], q['right'], q['columns'])}")
        listy = "right_rows_missing" in e["wrong_versions"][0] and e["id"] != "Q9"
        md.append("\n| Wrong version | Cause | What happened | Returns |" + (" Missing | Extra |" if listy else "") + "\n|---|---|---|---|" + ("---|---|" if listy else ""))
        for w in e["wrong_versions"]:
            line = f"| `{w['name']}` | {w['cause']} | {w['what_happened']} | {brief(e['id'], q['results'][w['name']], q['columns'])} |"
            md.append(line + (f" {w['right_rows_missing']} | {w['rows_that_should_not_be_there'] + w['repeated_rows']} |" if listy else ""))
with open(os.path.join(KEY, "ANSWER-KEY.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(md) + "\n")

for e, q in zip(key, Q):
    first = " | ".join(show(v) for v in q["right"][0])
    print(f"  {e['id']:4} two ways agree: {e['two_ways_agree']}  rows {e['rows']:>5,}  first: {first}  wrong versions: {len(e['wrong_versions'])}, all different")
if fail:
    raise SystemExit("\n".join(fail))
